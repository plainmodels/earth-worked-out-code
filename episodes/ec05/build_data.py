"""ec05 data.json from experiments/ec05-tornado (results.json) plus simplified Natural Earth outlines for the map."""
import json, math, pathlib, sys
H = pathlib.Path(__file__).resolve().parent; X = H.parent / "experiments" / "ec05-tornado"; sys.path.insert(0, str(X))
import ne
R = json.loads((X / "results.json").read_text())
BB = (-125.0, -65.0, 18.0, 56.0)
def simplify(pts, tol=0.12):           # Douglas-Peucker in degrees
    if len(pts) < 3: return pts
    a, b = pts[0], pts[-1]; dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1e-9
    d = [abs(dy * (p[0] - a[0]) - dx * (p[1] - a[1])) / L for p in pts[1:-1]]; i = max(range(len(d)), key=d.__getitem__) if d else 0
    if d and d[i] > tol: return simplify(pts[:i + 2], tol)[:-1] + simplify(pts[i + 1:], tol)
    return [a, b]
def rings(shapes, keep=None, recs=None, minpts=8):
    out = []
    for j, s in enumerate(shapes):
        if keep and recs[j]["ADM0_A3"] not in keep: continue
        for r in s[1]:
            if not any(BB[0] - 3 <= x <= BB[1] + 3 and BB[2] - 3 <= y <= BB[3] + 3 for x, y in r): continue
            pts = [(round(x, 2), round(y, 2)) for x, y in r]; far = max(range(len(pts)), key=lambda i: (pts[i][0] - pts[0][0]) ** 2 + (pts[i][1] - pts[0][1]) ** 2)
            sr = simplify(pts[:far + 1]) [:-1] + simplify(pts[far:])        # closed ring: split at the point farthest from the start
            if len(sr) >= minpts or len(r) > 200: out.append([[x, y] for x, y in sr])
    return out
land, _ = ne.layer("ne_50m_land"); cs, cr = ne.layer("ne_50m_admin_0_countries")
def gc(a, b):
    (lo1, la1), (lo2, la2) = [(math.radians(x), math.radians(y)) for x, y in (a, b)]
    return 6371 * 2 * math.asin(math.sqrt(math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2))
C = R["cities"]; dist = {f"Houston-{k}": round(gc((-95.348, 29.741), (C[k]["lon"], C[k]["lat"]))) for k in ["Oklahoma City", "Wichita", "Des Moines"]}
data = {"lons": R["lons"], "lats": R["lats"], "front": R["front"], "params": R["params"], "layers": R["layers"], "runs": R["runs"], "sens": R["sensitivity"],
        "cities": C, "country_share": R["country_share"], "layer_peaks": R["layer_peaks"], "land": rings(land), "countries": rings(cs, {"USA", "CAN", "MEX"}, cr), "dist_km": dist}
(H / "data.json").write_text(json.dumps(data, separators=(",", ":")))
print("land rings", len(data["land"]), sum(len(r) for r in data["land"]), "country rings", len(data["countries"]), sum(len(r) for r in data["countries"]), dist)
