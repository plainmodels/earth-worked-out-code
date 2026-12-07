"""ec04 data.json from experiments/ec04-storms/results.json (parcel model: four cases + dewpoint sweep)."""
import json, math, pathlib
H = pathlib.Path(__file__).resolve().parent; X = H.parent / "experiments" / "ec04-storms"
R = json.loads((X / "results.json").read_text())
cases = []
for c in R["cases"]:
    u, e = c["undiluted"], c["entrain_0p1"]
    cases.append({"name": c["name"], "T0": c["T0"], "Td0": c["Td0"], "U6": c["U6"], "cape": u["cape"], "base": u["lcl_m"],
                  "top_u": u["top_m"], "top_e": e["top_m"], "el": u["el_m"], "w_u": u["wmax"], "w_e": e["wmax"], "w_th": u["w_theory"],
                  "brn": c["brn"], "dv": c["shear_dv"], "tilt": c["tilt_m"], "tilt_path": c["tilt_path"], "prof_u": u["profile"], "prof_e": e["profile"]})
sweep = [{"Td0": s["Td0"], "cape": s["cape"], "w_th": round(math.sqrt(2 * s["cape"]), 1)} for s in R["td_sweep"]]
ratio = sum(c["dv"] / c["U6"] for c in cases if c["U6"]) / len(cases)        # (Vbar0-6 - Vbar0-0.5) / U6 for the linear profile
for c in cases: c["base_rule"] = round((c["T0"] - c["Td0"]) * 1.8 / 4.4 * 304.8)     # FAA: spread in F / 4.4 x 1,000 ft
capcases = [{"name": f"supercell afternoon, {c['dT']} °C cap, push {c['w0']:.0f} m/s", "T0": 32, "Td0": 20, "U6": 28, "cape": c["cape"], "base": c["lcl_m"],
             "top_u": c["top_m"], "top_e": c["top_m"], "el": c["el_m"], "w_u": c["wmax"], "w0": c["w0"], "prof_u": c["profile"], "prof_e": c["profile"]} for c in R["cap_cases"]]
data = {"capcases": capcases, "cap": R["cap_sweep"], "cases": cases, "sweep": sweep, "dv_ratio": round(ratio, 4), "kt40_ms": round(40 * 0.5144, 1)}
(H / "data.json").write_text(json.dumps(data, separators=(",", ":")))
for c in cases: print(c["name"], c["cape"], c["base"], c["top_u"], c["top_e"], c["w_u"], c["w_e"], c["U6"], c["brn"], c["tilt"])
print(sweep, data["dv_ratio"])
