"""Test 3: the same model, ten times as long. Run: python3 papers/arguments-for-a-creator/longer.py (four processes, a few minutes)"""
import json, pathlib
from multiprocessing import Pool
import tests as T
def part(a):
    T.RUNS, T.GENS = 50, 200000
    return T.report("", T.CREDIT if a[0] == "steps_help" else T.ONLY, a[1])[0]
if __name__ == "__main__":
    out = {}
    with Pool(4) as p:
        for name, s in (("steps_help", 100), ("no_steps", 200)):
            r = p.map(part, [(name, s + i) for i in range(4)])
            out[name] = dict(reached=sum(x["reached"] for x in r), of=200, irreducible=sum(x["irreducible"] for x in r))
            a = out["steps_help"]; out["test3"] = "time is the obstacle" if a["reached"] >= 50 and a["irreducible"] >= a["reached"] / 2 else "explanation fails"
            pathlib.Path(__file__).with_name("longer.json").write_text(json.dumps(out, indent=1)); print(out, flush=True)
