"""Round two, after M3 failed: its ceilings came out 8 to 18 percent above the formula.
Rules committed before the first run.

The proof says the ceiling closes in on 2^E(G) x max q as G grows, because it rests on the largest
of many small fluctuations. So the miss should be one of size, not of the law.
N1 PASS if for all four pairs of M3 the ceiling's excess over the formula falls at each step
   d_G = 128, 512, 2048 (thermal scale 12 d/64, d_R = 8, M = 8192) and is below 10% at 2048.
N2 PASS if, for all four pairs, the measurement stays at least 97% of the formula at d_G = 128 and 512.
"""
import json, pathlib
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from tests import alone, draw, rec


def sample(rng, p, q):
    if len(p) < 600: return draw(rng, 8192, p, q)
    x = rng.standard_normal((8192, len(p), len(q)), dtype=np.float32); x *= (np.sqrt(p)[:, None] * np.sqrt(q)).astype(np.float32)   # single precision to fit in memory
    for y in x: y /= np.sqrt((y ** 2).sum())
    return x


def job(a):
    d, g, r = a; rng = np.random.default_rng([2, d, len(g), len(r)]); p, q = rec(g, d, 12 * d / 64), rec(r, 8, 1.6)
    return d, g, r, *(np.array(alone(sample(rng, p, q), p)) / (np.sqrt(p).sum() ** 2 * q.max()))


def main():
    ks = ("linear", "thermal"); ds = (128, 512, 2048); jobs = [(d, g, r) for d in ds[::-1] for g in ks for r in ks]
    rows = {j: job(j)[3:] for j in jobs[:4]}
    with ProcessPoolExecutor(3) as ex: rows |= {k[:3]: k[3:] for k in ex.map(job, jobs[4:])}
    T = {f"{g}, {r}": [[float(v) for v in rows[d, g, r]] for d in ds] for g in ks for r in ks}
    hi = {k: [x[1] - 1 for x in t] for k, t in T.items()}
    out = dict(N1=all(h[0] > h[1] > h[2] and h[2] < .1 for h in hi.values()), N2=all(x[0] >= .97 for t in T.values() for x in t[:2]))
    pathlib.Path(__file__).with_name("round_two.json").write_text(json.dumps(dict(passed=out, sizes=ds, low_high=T)))
    print(out)
    for k, t in T.items(): print(k, [[round(v, 3) for v in x] for x in t])


if __name__ == "__main__":
    main()
