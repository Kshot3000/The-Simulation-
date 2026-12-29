"""Third look, after Q5 failed: the excess fell at every step but only to 5.8 and 4.5 percent.
Rules committed before the first run. Cause found by hand: rules_two.py cut its d x D block out of an
orthogonal matrix only 4 d wide. The model wants a very wide one. A block that large has flatter
singular values than normal numbers have, by the same share at every size, so part of the
excess could never go away.
Q6 PASS if, with the block cut from a matrix 128 d wide, the test of Q5 passes unchanged.
Q7 PASS if the block 4 d wide has a value (sum of singular values)^2 / (its total weight) that is
   above N(d, D) by between 2 and 6 percent at d = D = 512, which would confirm the cause.
"""
import json, pathlib
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from tests import best
from rules import N, block


def job(a):
    d, D = a; rng = np.random.default_rng([9, d, D]); n = N(d, D, rng); r = 4 if D < 200 else 2
    v = np.mean([best(block(rng, D, d, 128 * d).T @ block(rng, D, 16 * d, 32 * d), tol=4e-3) for _ in range(r)], 0); return d, D, float(v[0] / n - 1), float(v[1] / n - 1)


def main():
    jobs = [(512, 512), (512, 256), (256, 256), (256, 128), (128, 128), (128, 64), (64, 64), (64, 32)]
    with ProcessPoolExecutor(4) as ex: R = {r[:2]: r[2:] for r in ex.map(job, jobs)}
    s = [[R[d, d // k] for d in (64, 128, 256, 512)] for k in (1, 2)]
    ok = all(all(a[0] > b[0] for a, b in zip(t, t[1:])) and abs(t[-1][0]) < .03 for t in s)
    rng = np.random.default_rng(3); u = np.linalg.svd(block(rng, 512, 512, 2048), compute_uv=False); f = float(u.sum() ** 2 / (u ** 2).sum() / N(512, 512, rng) - 1)
    pathlib.Path(__file__).with_name("rules_three.json").write_text(json.dumps(dict(passed=dict(Q6=bool(ok), Q7=bool(.02 < f < .06)), equal=s[0], double=s[1], flat=f))); print(ok, f, s)


if __name__ == "__main__":
    main()
