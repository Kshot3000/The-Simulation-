"""Second look at Q1, which failed: its counts came out 6 to 10 percent above N(d, D).
Rules committed before the first run. If this is the same small-size effect as in round one of
this paper, the excess must shrink as the record and the universe grow together.
Q5 PASS if for d = D = 64, 128, 256, 512 (M = 16 d) the excess of the low value over N(d, D)
   falls at every step and is below 3% at 512, and the same for d = 2 D with D = 32, 64, 128, 256.
"""
import json, pathlib
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from tests import best
from rules import N, block


def job(a):
    d, D = a; rng = np.random.default_rng([8, d, D]); n = N(d, D, rng); r = 4 if D < 200 else 2
    v = np.mean([best(block(rng, D, d, 4 * d).T @ block(rng, D, 16 * d, 32 * d), tol=4e-3) for _ in range(r)], 0); return d, D, float(v[0] / n - 1), float(v[1] / n - 1)


def main():
    jobs = [(512, 512), (512, 256), (256, 256), (256, 128), (128, 128), (128, 64), (64, 64), (64, 32)]
    with ProcessPoolExecutor(4) as ex: R = {r[:2]: r[2:] for r in ex.map(job, jobs)}
    s = [[R[d, d // k] for d in (64, 128, 256, 512)] for k in (1, 2)]
    ok = all(all(a[0] > b[0] for a, b in zip(t, t[1:])) and abs(t[-1][0]) < .03 for t in s)
    pathlib.Path(__file__).with_name("rules_two.json").write_text(json.dumps(dict(passed=dict(Q5=bool(ok)), equal=s[0], double=s[1]))); print(ok, s)


if __name__ == "__main__":
    main()
