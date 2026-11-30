"""ec03: hailstones in a 2D kinematic thunderstorm (vertical slice through the updraft).

Air motion is prescribed (not solved): updraft w(x,z) = W * hump(z) * exp(-(x/RX)^2), RX = 5 km; storm-relative horizontal
wind u(z) = -3 m/s at the ground rising linearly to +8 m/s at 14 km (supercell-like: the updraft moves with the storm,
so the wind across it is gentle; a first try with -8 to +20 m/s and a 4 km updraft swept every stone out early). Stones move
sideways with the air and vertically at w - v_t. Growth, melting, terminal speed exactly as hail.py (same constants).
For each peak updraft W, embryos (5 mm) start on a grid of positions x0 in [-12, 12] km and heights z0 in {4,5,6,7} km.
Outcome per embryo: size at the ground (mm), melted, or thrown out the top into the anvil (above 13 km). -> storm2d.json
"""
import json, math
from hail import vt, temp_c, lwc, RHO_H, E, KA, LF, NU, PR
RX = float(__import__("os").environ.get("RX", 5000))
def hump(z): return 0.0 if (z <= 1000 or z >= 13000) else math.sin(math.pi * (z - 1000) / 12000) ** 1.2
U0, U1 = float(__import__("os").environ.get("U0", -3)), float(__import__("os").environ.get("U1", 8))
def u_air(z): return U0 + (U1 - U0) * min(max(z, 0), 14000) / 14000
def w_air(x, z, W): return W * hump(z) * math.exp(-(x / RX) ** 2)

def fly(W, x0, z0, D0=0.005, L0=3e-3, dt=1.0, keep=False):
    x, z, D, t, path = x0, z0, D0, 0, []
    while t < 10800:
        v = vt(D, z); x += u_air(z) * dt; z += (w_air(x, z, W) - v) * dt; T = temp_c(z)
        if T < 0: D += E * v * lwc(z, L0) / (2 * RHO_H) * dt
        else:
            Re = v * D / NU; M = RHO_H * math.pi * D ** 3 / 6
            M = max(0.0, M - math.pi * D * KA * T * (2 + 0.6 * Re ** 0.5 * PR ** (1 / 3)) / LF * dt); D = (6 * M / (math.pi * RHO_H)) ** (1 / 3)
        t += dt
        if keep and t % 10 == 0: path.append([round(x), round(z), round(D * 1000, 1)])
        if D < 1e-4: return "melted", 0.0, t, path
        if z >= 13000: return "anvil", D * 1000, t, path
        if z <= 0: return "ground", D * 1000, t, path
    return "timeout", D * 1000, t, path

if __name__ == "__main__":
    xs = [i * 500.0 for i in range(-24, 25)]; zs = [4000.0, 5000.0, 6000.0, 7000.0]
    out = {"RX_km": RX / 1000, "runs": []}
    for W in [20, 30, 40, 50, 60, 70]:
        res = []
        for z0 in zs:
            for x0 in xs:
                k, d, t, _ = fly(W, x0, z0); res.append({"x0": x0, "z0": z0, "out": k, "mm": round(d, 1), "t": t})
        g = [r for r in res if r["out"] == "ground" and r["mm"] > 0]; best = max(g, key=lambda r: r["mm"]) if g else None
        cnt = {k: sum(1 for r in res if r["out"] == k) for k in ["ground", "melted", "anvil", "timeout"]}
        big = {f">={s}": sum(1 for r in g if r["mm"] >= s) for s in [25, 44.5, 70, 100]}
        _, _, _, path = fly(W, best["x0"], best["z0"], keep=True) if best else (None, None, None, [])
        out["runs"].append({"W": W, "n": len(res), "counts": cnt, "big": big, "best": best, "best_path": path, "all": res})
        print(f"W {W}: {cnt}  largest {best['mm'] if best else 0} mm from x0={best['x0'] if best else '-'} z0={best['z0'] if best else '-'} in {best['t']/60 if best else 0:.0f} min  {big}", flush=True)
    json.dump(out, open("storm2d.json", "w"))
