"""ec03: how big can hail grow? A hailstone in a thunderstorm updraft, integrated second by second.

Column model (1D, height z): updraft w(z) is a smooth hump peaking at W (m/s) near 7 km; temperature falls 6.5 K/km from
30 C at the ground (freezing level near 4.6 km); supercooled cloud water (LWC) sits between the freezing level and -40 C,
peaking at LWC0. A 5 mm ice embryo starts at height z0. Each step:
  terminal speed  v_t = sqrt( 8 g rho_h r / (3 C_d rho_air) )     (sphere, quadratic drag, C_d = 0.6, rho_h = 900 kg/m3)
  height          dz/dt = w(z) - v_t
  growth (accretion of cloud droplets swept up)   dD/dt = E v_t LWC / (2 rho_h),   E = 0.8, only where T < 0 C
  melting below the freezing level  dM/dt = - pi D k_a (T - 0C) (2 + 0.6 Re^0.5 Pr^(1/3)) / L_f
Stops when the stone reaches the ground or melts away. Run: python hail.py -> results.json
"""
import json, math
G, RHO_H, CD, E = 9.81, 900.0, 0.6, 0.8
KA, LF, NU, PR = 0.025, 3.34e5, 1.5e-5, 0.71
T0, LAPSE, ZTOP = 30.0, 6.5e-3, 14000.0

def rho_air(z): return 1.2 * math.exp(-z / 8500.0)
def temp_c(z): return T0 - LAPSE * z
Z_FRZ = T0 / LAPSE; Z_M40 = (T0 + 40) / LAPSE
def lwc(z, L0):          # kg/m3, a hump between freezing level and -40 C
    if z <= Z_FRZ or z >= Z_M40: return 0.0
    s = (z - Z_FRZ) / (Z_M40 - Z_FRZ); return L0 * math.sin(math.pi * s) ** 1.5
def updraft(z, W):       # m/s, hump from 1 km to 13 km peaking near 7 km
    if z <= 1000 or z >= 13000: return 0.0
    s = (z - 1000) / 12000; return W * math.sin(math.pi * s) ** 1.2
def vt(D, z): return math.sqrt(8 * G * RHO_H * (D / 2) / (3 * CD * rho_air(z)))

def run(W, L0=3.0e-3, z0=5000.0, D0=0.005, dt=1.0, keep=True):
    z, D, t, path, zmax, Dmax = z0, D0, 0.0, [], z0, D0
    while t < 7200:
        v = vt(D, z); w = updraft(z, W)
        z += (w - v) * dt
        T = temp_c(z)
        if T < 0: D += E * v * lwc(z, L0) / (2 * RHO_H) * dt
        else:
            Re = v * D / NU; M = RHO_H * math.pi * D ** 3 / 6
            dM = -math.pi * D * KA * T * (2 + 0.6 * Re ** 0.5 * PR ** (1 / 3)) / LF * dt
            M = max(0.0, M + dM); D = (6 * M / (math.pi * RHO_H)) ** (1 / 3)
        zmax, Dmax = max(zmax, z), max(Dmax, D); t += dt
        if keep and int(t) % 10 == 0: path.append([round(t), round(z), round(D * 1000, 2)])
        if D < 1e-4: return {"W": W, "lwc_g_m3": L0 * 1000, "ground_mm": 0.0, "max_mm": round(Dmax * 1000, 1), "t_s": t, "zmax_m": round(zmax), "path": path, "melted": True}
        if z <= 0: break
        if z > Z_M40 + 1000 and w > v:        # carried above the growth zone, still rising: thrown out into the anvil
            return {"W": W, "lwc_g_m3": L0 * 1000, "ground_mm": None, "max_mm": round(Dmax * 1000, 1), "t_s": t, "zmax_m": round(zmax), "path": path, "anvil": True}
    return {"W": W, "lwc_g_m3": L0 * 1000, "ground_mm": round(D * 1000, 1), "max_mm": round(Dmax * 1000, 1), "t_s": t,
            "zmax_m": round(zmax), "fall_kmh": round(vt(D, 0) * 3.6), "path": path, "melted": False}

if __name__ == "__main__":
    out = {"model": __doc__.strip().splitlines()[0], "freezing_level_m": round(Z_FRZ), "minus40_level_m": round(Z_M40), "runs": [], "vt_table": [], "embryo_sweep": []}
    for D_mm in [5, 10, 25, 44.5, 70, 100, 150, 203]:           # pea .. golf ball (1.75 in) .. baseball (2.75 in) .. record (8 in)
        D = D_mm / 1000; out["vt_table"].append({"D_mm": D_mm, "vt_ground_kmh": round(vt(D, 0) * 3.6), "vt_6km_kmh": round(vt(D, 6000) * 3.6),
                                                  "mass_g": round(RHO_H * math.pi * D ** 3 / 6 * 1000, 1)})
    for W in [10, 20, 30, 40, 50, 60]:
        r = run(W); out["runs"].append(r)
        print(f"updraft {W:>2} m/s: ground {r['ground_mm']} mm (max {r['max_mm']:6.1f}), aloft {r['t_s']/60:5.1f} min, top {r['zmax_m']} m", flush=True)
    for z0 in [3000, 4000, 5000, 6000, 7000, 8000, 9000]:
        r = run(40, z0=z0, keep=False); out["embryo_sweep"].append({"z0": z0, "ground_mm": r["ground_mm"], "t_s": r["t_s"]})
    for L0 in [1e-3, 2e-3, 3e-3, 4e-3]:
        r = run(40, L0=L0, keep=False); out.setdefault("lwc_sweep", []).append({"lwc_g_m3": L0 * 1000, "ground_mm": r["ground_mm"]})
    print("vt:", [(x["D_mm"], x["vt_ground_kmh"]) for x in out["vt_table"]]); print("embryo:", out["embryo_sweep"]); print("lwc:", out["lwc_sweep"])
    json.dump(out, open("results.json", "w"))
