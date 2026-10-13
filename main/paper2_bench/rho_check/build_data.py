"""Pack the with/without-rho benchmark runs into data.js for index.html."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, "..", "paper_bench", "data", "runs")
SETS = [("original", "Original"), ("seed-7000", "+7000"), ("seed-8000", "+8000"), ("seed-9000", "+9000")]
r3 = lambda v: None if v is None else round(v, 3)

def mean(v):
    return round(sum(v) / len(v), 4) if v else None

out = {}
for sid, label in SETS:
    cases = []
    runs = {m: json.load(open(os.path.join(RUNS, sid, m + ".json")))["cases"] for m in ("ref-gate", "reference")}
    for cw, cn in zip(runs["ref-gate"], runs["reference"]):
        item = {"id": cw["id"], "band": cw["band"], "history": cw["history"], "adaptive": cw["adaptive"],
                "t": cw["tc"][::2], "d": [r3(x) for x in cw["delta"][::2]]}
        for key, c in (("w", cw), ("n", cn)):
            item[key] = {"b": [r3(x) for x in c["b_est"][::2]], "bt": [r3(x) for x in c["b_true"][::2]],
                         "l": [r3(x) for x in c["lambda"][::2]]}
            rows = [(a - b, d) for a, b, t, d in zip(c["b_est"], c["b_true"], c["tc"], c["delta"])
                    if a is not None and b is not None and t >= 5]
            item[key]["before"] = mean([e for e, d in rows if d < 0.05])
            item[key]["after"] = mean([e for e, d in rows if d >= 0.95])
            item[key]["minLam"] = r3(min(x for x in c["lambda"] if x is not None))
        cases.append(item)
    out[sid] = {"label": label, "cases": cases}

with open(os.path.join(HERE, "data.js"), "w") as f:
    f.write("window.RHO = " + json.dumps(out, separators=(",", ":")) + ";\n")
print("data.js", os.path.getsize(os.path.join(HERE, "data.js")) // 1024, "kB")
