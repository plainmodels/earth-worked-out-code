"""ec04: every kind of storm from one physics: lift a parcel of air through a sounding.

Environment: an afternoon mixed layer to 1.5 km (temperature falls at the dry rate, 9.8 K/km, constant mixing ratio set by the
surface dewpoint), then 6.5 K/km to an 11 km tropopause, isothermal above; an optional capping inversion; relative humidity
70% above the mixed layer falling to 30% at 10 km.
Parcel: lifted from the surface, dry adiabatic to its condensation level, then saturated; it conserves moist static energy
h = cp T + g z + L q, except that it mixes with the environment at a rate eps per metre (entrainment, eps = 0 is the classic
undiluted parcel). Buoyancy B = g (Tv_parcel - Tv_env) / Tv_env. CAPE = integral of B from the level of free convection to
the equilibrium level; CIN = integral of negative B below the LFC. Vertical speed of a thermal leaving the ground at 2 m/s from
d(w^2/2)/dz = B - eps w^2; the cloud top is where w falls to zero (with eps = 0 the peak is close to sqrt(2 CAPE)). Wind: one direction, speed rising linearly
from 0 at the ground to U6 at 6 km, constant above. Bulk Richardson number BRN = CAPE / (0.5 (Vbar_0-6km - Vbar_0-0.5km)^2),
density-weighted means (Weisman and Klemp 1982). Run: python parcel.py -> results.json
"""
import json, math
G, CP, RD, RV, LV, EPS_W = 9.81, 1005.0, 287.0, 461.5, 2.5e6, 0.622
DZ, ZTOP, ML = 20.0, 16000.0, 1500.0

def es(Tk):  # saturation vapour pressure over water, Pa (Bolton 1980)
    Tc = Tk - 273.15; return 611.2 * math.exp(17.67 * Tc / (Tc + 243.5))
def qs(Tk, p): e = es(Tk); return EPS_W * e / (p - (1 - EPS_W) * e)
def tv(Tk, q): return Tk * (1 + 0.61 * q)
def q_from_td(Td_c, p): e = es(Td_c + 273.15); return EPS_W * e / (p - (1 - EPS_W) * e)

def sounding(T0c, Td0c, inv_z=None, inv_dT=0.0, rh_top=0.3):
    zs, T, p, q = [], [], [], []
    Tk, pk = T0c + 273.15, 100000.0; qml = q_from_td(Td0c, pk)
    for i in range(int(ZTOP / DZ) + 1):
        z = i * DZ; zs.append(z)
        lapse = 9.8e-3 if z < ML else (6.5e-3 if z < 11000 else 0.0)
        if inv_z is not None and inv_z <= z < inv_z + 300: lapse = -inv_dT / 300.0
        if i: Tk -= lapse * DZ
        if z < ML: qq = min(qml, qs(Tk, pk))
        else: rh = 0.7 - (0.7 - rh_top) * min(1, (z - ML) / 9000); qq = rh * qs(Tk, pk)
        T.append(Tk); p.append(pk); q.append(qq)
        pk *= math.exp(-G * DZ / (RD * tv(Tk, qq)))
    return zs, T, p, q

def T_from_h(h, z, p, guess):   # saturated parcel temperature with moist static energy h at (z, p)
    Tk = guess
    for _ in range(30):
        f = CP * Tk + G * z + LV * qs(Tk, p) - h; dq = (qs(Tk + 0.01, p) - qs(Tk - 0.01, p)) / 0.02
        Tk -= f / (CP + LV * dq)
    return Tk

def lift(snd, eps_km=0.0, w0=2.0):
    zs, T, p, q = snd; eps = eps_km / 1000.0
    Tp, qp = T[0], q[0]; h = CP * Tp + LV * qp; sat = False; lcl = None
    w2, wmax, cape, cin, lfc, el, prof, top, negacc, ws, Bs = w0 * w0, 0.0, 0.0, 0.0, None, None, [], None, 0.0, [], []
    for i, z in enumerate(zs):
        he = CP * T[i] + G * z + LV * q[i]
        if i:
            h += -eps * (h - he) * DZ; qp += -eps * (qp - q[i]) * DZ if not sat else 0.0
            if not sat:
                Tp = (h - G * z - LV * qp) / CP
                if qp >= qs(Tp, p[i]): sat, lcl = True, z
            if sat: Tp = T_from_h(h, z, p[i], Tp); qp = qs(Tp, p[i])
        B = G * (tv(Tp, qp) - tv(T[i], q[i])) / tv(T[i], q[i])
        if i:
            if sat and B > 0:
                if lfc is None: lfc, cin = z, negacc
                cape += B * DZ; el = z
            elif lfc is None and B < 0: negacc += -B * DZ
            if w2 > 0:
                w2 = max(0.0, w2 + 2 * (B - eps * w2) * DZ); wmax = max(wmax, math.sqrt(w2))
                if w2 == 0: top = z
        if i % 25 == 0: prof.append([round(z), round(T[i] - 273.15, 2), round(Tp - 273.15, 2), round(math.sqrt(w2), 2), round(B, 4)])
        ws.append(math.sqrt(w2)); Bs.append((z, B, sat))
    # standard definitions from the whole buoyancy profile: EL = top of the deepest positive layer, LFC = its base,
    # CAPE = positive area LFC..EL, CIN = negative area from the ground to the LFC
    pos = [i for i, (z, b, st) in enumerate(Bs) if b > 0 and st]
    if pos:
        j = max(pos); i0 = j
        while i0 - 1 >= 0 and Bs[i0 - 1][1] > 0 and Bs[i0 - 1][2]: i0 -= 1
        el, lfc = Bs[j][0], Bs[i0][0]; cape = sum(b for z, b, st in Bs[i0:j + 1]) * DZ; cin = -sum(min(0.0, b) for z, b, st in Bs[1:i0]) * DZ
    return {"cape": round(cape), "cin": round(cin) if lfc is not None else None, "lcl_m": lcl, "lfc_m": lfc, "el_m": el, "top_m": top, "wmax": round(wmax, 1),
            "w_theory": round(math.sqrt(2 * cape), 1), "profile": prof, "_ws": ws}

def tilt(res, U6, zs):   # horizontal drift of rising air from cloud base to cloud top: dx/dz = u(z) / w(z)  (ground-relative)
    if not res["lcl_m"] or not res["top_m"] or res["top_m"] <= res["lcl_m"]: return None, []
    x, path = 0.0, []
    for i, z in enumerate(zs):
        if z < res["lcl_m"] or z > res["top_m"]: continue
        w = max(res["_ws"][i], 1.0); x += (U6 * min(z, 6000) / 6000) / w * DZ
        if i % 25 == 0: path.append([round(x), round(z)])
    return round(x), path

def brn(cape, U6, snd):
    zs, T, p, q = snd; rho = [p[i] / (RD * tv(T[i], q[i])) for i in range(len(zs))]
    u = lambda z: U6 * min(z, 6000) / 6000
    def mean(z1): n = [rho[i] * u(z) for i, z in enumerate(zs) if z <= z1]; d = [rho[i] for i, z in enumerate(zs) if z <= z1]; return sum(n) / sum(d)
    dv = mean(6000) - mean(500); return (cape / (0.5 * dv * dv)) if dv > 0 else float("inf"), dv

# cap sweep (added for the cap chapter) is at the end of __main__
CASES = [
    {"name": "fair-weather cumulus", "T0": 26, "Td0": 15, "inv_z": 2200, "inv_dT": 4.0, "U6": 5},
    {"name": "ordinary thunderstorm", "T0": 30, "Td0": 17, "inv_z": None, "inv_dT": 0, "U6": 4},
    {"name": "multicell", "T0": 30, "Td0": 17, "inv_z": None, "inv_dT": 0, "U6": 11},
    {"name": "supercell", "T0": 32, "Td0": 20, "inv_z": None, "inv_dT": 0, "U6": 28},
]
if __name__ == "__main__":
    out = {"cases": [], "td_sweep": [], "eps_sweep": []}
    for c in CASES:
        snd = sounding(c["T0"], c["Td0"], c["inv_z"], c["inv_dT"]); r0 = lift(snd, 0.0); r1 = lift(snd, 0.1); b, dv = brn(r0["cape"], c["U6"], snd)
        tx, tpath = tilt(r1, c["U6"], snd[0])
        for r in (r0, r1): r.pop("_ws")
        out["cases"].append({**c, "undiluted": r0, "entrain_0p1": r1, "brn": round(b, 1) if b != float("inf") else None, "shear_dv": round(dv, 1), "shear_0_6": c["U6"], "tilt_m": tx, "tilt_path": tpath})
        print(f"{c['name']:<22} CAPE {r0['cape']:>5}  CIN {r0['cin']}  base {r0['lcl_m']}  EL {r0['el_m']} top {r0['top_m']}  w {r0['wmax']} (sqrt2CAPE {r0['w_theory']})  w_ent0.1 {r1['wmax']}  top_ent {r1['top_m']}  shear {c['U6']} BRN {b:.0f}  tilt {tx} m", flush=True)
    for Td in range(12, 25, 1):
        snd = sounding(31, Td); r = lift(snd, 0.0); re = lift(snd, 0.1); re2 = lift(snd, 0.2)
        for x in (r, re, re2): x.pop("_ws")
        out["td_sweep"].append({"Td0": Td, "cape": r["cape"], "w0": r["wmax"], "w01": re["wmax"], "w02": re2["wmax"], "lcl": r["lcl_m"], "el": r["el_m"]})
    print("Td sweep (T0 31C):", [(x["Td0"], x["cape"], x["w0"], x["w01"], x["w02"]) for x in out["td_sweep"]])
    # the cap: the supercell afternoon with a warm layer 1.6-1.9 km of growing strength. CIN = energy needed to break through;
    # sqrt(2 CIN) = the upward speed a push (a front, a sea breeze, a hill) must give the air at the bottom of the cap.
    for dT in [0, 1, 2, 3, 4, 5]:
        snd = sounding(32, 20, 1600 if dT else None, float(dT)); r = lift(snd, 0.0, 2.0)
        cin = r["cin"] if r["cin"] is not None else None; need = round(math.sqrt(2 * cin), 1) if cin else 0.0
        fired = {w0: (lift(snd, 0.0, w0)["top_m"] or 0) > 9000 for w0 in [2, 5, 10, 15, 20]}
        r.pop("_ws"); out.setdefault("cap_sweep", []).append({"dT": dT, "cape": r["cape"], "cin": cin, "w_needed": need, "lfc": r["lfc_m"], "fires": fired})
        if dT == 2:
            for w0 in (2.0, 15.0):
                rr = lift(snd, 0.0, w0); rr.pop("_ws"); out.setdefault("cap_cases", []).append({"dT": dT, "w0": w0, **rr})
    print("cap:", [(c["dT"], c["cape"], c["cin"], c["w_needed"], c["lfc"], c["fires"]) for c in out["cap_sweep"]])
    json.dump(out, open("results.json", "w"))
