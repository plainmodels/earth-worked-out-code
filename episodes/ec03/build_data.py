"""ec03 data.json from experiments/ec03-hail (results.json: 1D column + fall speeds; storm2d.json: 2D storm runs)."""
import json, pathlib
H = pathlib.Path(__file__).resolve().parent; X = H.parent / "experiments" / "ec03-hail"
R = json.loads((X / "results.json").read_text()); S = json.loads((X / "storm2d.json").read_text()); ML = json.loads((X / "melt.json").read_text())
runs = []
for r in S["runs"]:
    g = [a for a in r["all"] if a["out"] == "ground" and a["mm"] > 0]
    runs.append({"W": r["W"], "best_mm": r["best"]["mm"], "best_x0": r["best"]["x0"], "best_z0": r["best"]["z0"], "best_min": round(r["best"]["t"] / 60),
                 "path": r["best_path"], "n": r["n"], "melted": r["counts"]["melted"], "ground": len(g), "big": r["big"],
                 "grid": [[a["x0"], a["z0"], a["out"][0], a["mm"]] for a in r["all"]]})
data = {"vt": R["vt_table"], "freezing_m": R["freezing_level_m"], "m40_m": R["minus40_level_m"], "runs": runs,
        "rx_km": 5, "melt": ML, "sizes": [["pea", 6.35], ["quarter", 25.4], ["golf ball", 44.45], ["baseball", 69.85], ["softball", 101.6], ["Vivian, 2010", 203.2]]}
(H / "data.json").write_text(json.dumps(data, separators=(",", ":")))
print([(r["W"], r["best_mm"], r["best_min"], r["melted"], r["ground"]) for r in runs]); print([(v["D_mm"], v["vt_ground_kmh"], v["vt_6km_kmh"], v["mass_g"]) for v in R["vt_table"]])
