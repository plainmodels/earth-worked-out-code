"""ec03 extension: the melting race. A stone leaves the freezing level (0 C, ~4.6 km) falling at its own terminal speed through
still air that warms 6.5 K per km to 30 C at the ground; melting as in hail.py. What size reaches the ground, and how long does
the fall take? Same constants as hail.py. -> melt.json"""
import json, math
from hail import vt, temp_c, Z_FRZ, RHO_H, KA, LF, NU, PR
rows = []
for D0_mm in [2, 5, 8, 10, 13, 15, 20, 25, 30, 44.5, 70, 100]:
    z, D, t = Z_FRZ, D0_mm / 1000, 0.0
    while z > 0 and D > 1e-4:
        v = vt(D, z); T = temp_c(z); Re = v * D / NU; M = RHO_H * math.pi * D ** 3 / 6
        M = max(0.0, M - math.pi * D * KA * T * (2 + 0.6 * Re ** 0.5 * PR ** (1 / 3)) / LF * 0.5); D = (6 * M / (math.pi * RHO_H)) ** (1 / 3); z -= v * 0.5; t += 0.5
    g = D * 1000 if z <= 0 else 0.0
    rows.append({"start_mm": D0_mm, "ground_mm": round(g, 1), "lost_pct": round(100 * (1 - (g / D0_mm) ** 3), 1), "fall_s": round(t)})
    print(rows[-1])
json.dump({"freezing_m": round(Z_FRZ), "ground_c": 30, "rows": rows}, open("melt.json", "w"), indent=1)
