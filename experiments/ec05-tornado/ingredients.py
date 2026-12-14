"""ec05: where do the ingredients for tornado-producing storms overlap over North America? A deliberately simple map model.

Grid: 0.5 deg, 125W-65W, 18N-56N. Land and sea from Natural Earth 1:50m land polygons.
Three ingredients, each 0..1, multiplied together on land (east of the mountain front only):
  1. Warm moist low-level air: from each point, follow the low-level wind back to the sea, averaging three directions (air
     arriving from the south, south-southeast and southeast: the usual spring pattern ahead of storms). (A first version used
     due south only; it left the western Plains dry, because a straight-south path from there runs into Mexico's high ground.) Moisture = warmth(sea latitude) * exp(-km over land / LM). Air that
     has to come over the high western terrain carries none. warmth = 1 south of 30N, falling to 0 at 40N (cool seas carry less).
  2. Dry air aloft off the high ground to the west (the 'lid' that lets heat build under it): exp(-km east of the front / LD).
  3. Strong winds aloft (jet stream) that turn storms into rotating supercells: a band centred on latitude PHI_J (sigma 6 deg).
Mountain front: a straight-segment line through Monterrey (25.7N 100.3W), Denver (39.7N 105.0W, at the east front of the
Rockies per USGS) and Calgary (51.1N 114.1W); west of it counts as high ground. Anchors are my simplification.
Counterfactual runs change one piece of geography at a time: no warm Gulf of Mexico; an east-west wall along the Gulf coast;
no dry air off the high ground (that ingredient made flat). (A first try at removing the mountains entirely moved the peak to
California, because the warmth rule treats the cool Pacific off Mexico as warm; that test was dropped as unfair.) Run: python ingredients.py -> results.json
"""
import json, math
import numpy as np
import ne

LON0, LON1, LAT0, LAT1, STEP = -125.0, -65.0, 18.0, 56.0, 0.5
LM, LD, SIG_J = 900.0, 1200.0, 6.0
TRAJ = [0.0, 0.5, 1.0]    # degrees of longitude east per degree of latitude south: air arriving from S, SSE, SE
lons = np.arange(LON0, LON1 + 1e-9, STEP); lats = np.arange(LAT0, LAT1 + 1e-9, STEP)
FRONT = [(18.0, -98.0), (25.67, -100.33), (39.74, -104.99), (51.08, -114.08), (56.0, -118.0)]

def front_lon(lat):
    for (a, la), (b, lb) in zip(FRONT, FRONT[1:]):
        if a <= lat <= b: return la + (lb - la) * (lat - a) / (b - a)
    return FRONT[0][1] if lat < FRONT[0][0] else FRONT[-1][1]

def land_mask():
    shapes, _ = ne.layer("ne_50m_land"); LO, LA = np.meshgrid(lons, lats); inside = np.zeros(LO.shape, bool)
    for s in shapes:
        for ring in s[1]:
            r = np.array(ring); x0, x1, y0, y1 = r[:, 0].min(), r[:, 0].max(), r[:, 1].min(), r[:, 1].max()
            if x1 < LON0 - 1 or x0 > LON1 + 1 or y1 < LAT0 - 1 or y0 > LAT1 + 1: continue
            sel = (LO >= x0) & (LO <= x1) & (LA >= y0) & (LA <= y1)
            if not sel.any(): continue
            px, py = LO[sel], LA[sel]; c = np.zeros(px.shape, bool); xs, ys = r[:, 0], r[:, 1]; j = len(r) - 1
            for i in range(len(r)):
                cond = ((ys[i] > py) != (ys[j] > py)) & (px < (xs[j] - xs[i]) * (py - ys[i]) / (ys[j] - ys[i] + 1e-12) + xs[i]); c ^= cond; j = i
            inside[sel] ^= c
    return inside

KM_LAT = 111.2
def km_lon(lat): return 111.2 * math.cos(math.radians(lat))

def run(LAND, phi_j=38.0, gulf=True, wall=False, lid=True):
    H, Wd = LAND.shape; M = np.zeros(LAND.shape); D = np.zeros(LAND.shape); J = np.zeros(LAND.shape)
    for i, la in enumerate(lats):
        fl = front_lon(la); J[i, :] = math.exp(-0.5 * ((la - phi_j) / SIG_J) ** 2)
        for k, lo in enumerate(lons):
            if not LAND[i, k]: continue
            east = (lo - fl) * km_lon(la)
            D[i, k] = (math.exp(-east / LD) if east > 0 else 0.0) if lid else (0.35 if east > 0 else 0.0)   # no lid: dry-air ingredient flat
            if east <= 0: continue                                # high ground itself
            # back-trajectories: from the south, south-southeast and southeast (averaged), until the air reaches the sea
            ms = []
            for slope in TRAJ:
                ii, d, x, m = i, 0.0, lo, 0.0
                while ii > 0:
                    ii -= 1; x += slope * STEP; d += math.hypot(KM_LAT * STEP, slope * STEP * km_lon(lats[ii]))
                    kk = int(round((x - LON0) / STEP))
                    if kk < 0 or kk >= Wd: break
                    if wall and lats[ii] <= 31.0 <= lats[ii] + STEP and -100.0 <= x <= -82.0: m = 0.0; break      # east-west wall along the coast
                    if x < front_lon(lats[ii]): m = 0.0; break                                                    # crossed high ground
                    if not LAND[ii, kk]:
                        sl = lats[ii]; warm = min(1.0, max(0.0, (40.0 - sl) / 10.0))
                        if not gulf and -98.5 <= x <= -80.5 and sl < 31.0: warm = 0.0                            # no Gulf of Mexico
                        m = warm * math.exp(-max(0.0, d - KM_LAT * STEP) / LM); break
                ms.append(m)
            M[i, k] = sum(ms) / len(ms)
    I = M * D * J * LAND
    return M, D, J, I

def summary(I, LAND, ref=None):
    area = np.array([[km_lon(la) * STEP * KM_LAT * STEP for _ in lons] for la in lats])
    mx = ref if ref else I.max(); hot = (I >= 0.5 * mx) & LAND
    i, k = np.unravel_index(np.argmax(I), I.shape)
    return {"max": float(I.max()), "peak_lat": float(lats[i]), "peak_lon": float(lons[k]), "hot_km2": float((area * hot).sum())}

if __name__ == "__main__":
    LAND = land_mask(); out = {"lons": [float(x) for x in lons], "lats": [float(x) for x in lats], "land": LAND.astype(int).tolist(),
                               "front": FRONT, "params": {"LM_km": LM, "LD_km": LD, "sigma_jet_deg": SIG_J}, "layers": {}, "runs": {}}
    M, Dl, J, I = run(LAND); base = I.max()
    q = lambda A: np.round(A, 3).tolist()
    out["layers"] = {"moist": q(M), "dry": q(Dl * LAND), "jet": q(J), "index": q(I / base)}
    out["runs"]["base_may"] = summary(I, LAND, base)
    for name, kw in {"no_gulf": {"gulf": False}, "wall": {"wall": True}, "no_lid": {"lid": False}}.items():
        _, _, _, Ic = run(LAND, **kw); out["runs"][name] = summary(Ic, LAND, base); out["layers"]["index_" + name] = q(Ic / base)
    for pj in [32.0, 35.0, 38.0, 42.0, 46.0]:                 # the jet's latitude (it moves north into summer; the values are mine)
        _, _, _, Im = run(LAND, phi_j=pj); out["runs"][f"jet_{pj:.0f}"] = dict(summary(Im, LAND, base), phi_j=pj); out["layers"][f"index_jet{pj:.0f}"] = q(Im / Im.max())
    sens = []
    for lm in [600.0, 900.0, 1200.0]:
        for ld in [800.0, 1200.0, 1600.0]:
            LM, LD = lm, ld; _, _, _, Is = run(LAND); sm = summary(Is, LAND); sens.append(dict(sm, LM=lm, LD=ld))
    LM, LD = 900.0, 1200.0; out["sensitivity"] = sens
    print("sensitivity peaks:", [(x["LM"], x["LD"], x["peak_lat"], x["peak_lon"]) for x in sens])
    season = np.array(out["layers"]["index"])
    _, pl = ne.layer("ne_10m_populated_places_simple"); shp, _ = ne.layer("ne_10m_populated_places_simple")
    cities = {}
    for nm, st in [("Houston", "Texas"), ("Wichita", "Kansas"), ("Oklahoma City", "Oklahoma"), ("Dallas", "Texas"), ("Des Moines", "Iowa"), ("Chicago", "Illinois"), ("Atlanta", "Georgia"),
                   ("Denver", "Colorado"), ("Los Angeles", "California"), ("Boston", "Massachusetts"), ("Winnipeg", "Manitoba"), ("Miami", "Florida")]:
        k = next(j for j, r in enumerate(pl) if r["name"] == nm and r["adm1name"] == st); lo, la = shp[k][1]
        ii, kk = int(round((la - LAT0) / STEP)), int(round((lo - LON0) / STEP))
        cities[nm] = {"lon": lo, "lat": la, "state": st, "index": float(season[ii, kk])}
    out["cities"] = cities; print({c: round(v["index"], 2) for c, v in cities.items()})
    # which country holds the overlap? area-weighted sum of the score inside each country's Natural Earth polygons
    cs, cr = ne.layer("ne_50m_admin_0_countries"); LO, LA = np.meshgrid(lons, lats)
    def poly_mask(code):
        m = np.zeros(LO.shape, bool)
        for sh, rec in zip(cs, cr):
            if rec["ADM0_A3"] != code: continue
            for ring in sh[1]:
                r = np.array(ring); sel = (LO >= r[:, 0].min()) & (LO <= r[:, 0].max()) & (LA >= r[:, 1].min()) & (LA <= r[:, 1].max())
                if not sel.any(): continue
                px, py = LO[sel], LA[sel]; c = np.zeros(px.shape, bool); xs, ys = r[:, 0], r[:, 1]; j = len(r) - 1
                for i in range(len(r)):
                    c ^= ((ys[i] > py) != (ys[j] > py)) & (px < (xs[j] - xs[i]) * (py - ys[i]) / (ys[j] - ys[i] + 1e-12) + xs[i]); j = i
                m[sel] ^= c
        return m
    area = np.cos(np.radians(LA)) * (KM_LAT * STEP) ** 2; Iarr = np.array(out["layers"]["index"]); tot = (Iarr * area).sum()
    out["country_share"] = {c: float((Iarr * area * poly_mask(c)).sum() / tot) for c in ["USA", "CAN", "MEX"]}
    print("country share of overlap:", {k3: round(v3, 3) for k3, v3 in out["country_share"].items()})
    # where does each ingredient peak on its own (land east of the mountain front)?
    east = np.array([[1.0 if (LAND[i2, k3] and lons[k3] > front_lon(la)) else 0.0 for k3 in range(len(lons))] for i2, la in enumerate(lats)])
    out["layer_peaks"] = {}
    for nm in ["moist", "dry", "jet", "index"]:
        A = np.array(out["layers"][nm]) * east; i2, k3 = np.unravel_index(np.argmax(A), A.shape)
        out["layer_peaks"][nm] = {"lat": float(lats[i2]), "lon": float(lons[k3])}
    print("single-ingredient peaks:", out["layer_peaks"])
    for nm, c in out["cities"].items():
        ii, kk = int(round((c["lat"] - LAT0) / STEP)), int(round((c["lon"] - LON0) / STEP))
        c["moist"] = float(out["layers"]["moist"][ii][kk]); c["dry"] = float(out["layers"]["dry"][ii][kk])
    print({nm: (round(c["moist"], 2), round(c["dry"], 2)) for nm, c in out["cities"].items()})
    for k2, v in out["runs"].items(): print(k2, {a: (round(b, 2) if isinstance(b, float) else b) for a, b in v.items()})
    json.dump(out, open("results.json", "w"))
