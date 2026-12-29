"""How many moments can an observer in a closed universe tell apart?
Pass rules, committed before the first run.

Model (Harlow, Usatyuk and Zhao, arXiv 2501.02359): a closed universe alone has one
state. With an observer whose record a = 1..d has weights p_a and is copied into the
surroundings, a state |m> of the rest of the universe becomes
    x_m = sum_a sqrt(p_a) w_am |a>,   w_am real, independent, mean 0, variance 1
(rows of a large random orthogonal matrix, scaled). Let |1>..|M> be perfectly distinct
moments of the rest. The observer is given one of them, all equally likely, and guesses which.
  A = M x (best chance of being right).
  S_n = Renyi entropy of the record, e^{S_1/2} = (sum sqrt p)^2, e^{-S_2} = sum p^2.
  e^{S_1/2} is also 2^(log negativity) between the observer and the copy of its record.

Derived by hand beforehand, for large records:
  long history (M much larger than the record): A -> e^{S_1/2};
  short history: chance of a mistake = (M/4) e^{-S_2}.
Four records with d = 64: even; linear p ~ a; thermal p ~ exp(-a/12); power p ~ 1/a.

O1 PASS if A / e^{S_1/2} is within 5% of 1 for all four, at M = 16 d, averaged over 5 draws.
O2 PASS if the chance of a mistake is within 20% of the formula for all four, with M set
   so that M e^{-S_2} is nearest 0.1 (at least 2 moments), averaged over 400 draws.
Not derived, so really open:
O3 PASS if for the even record and M = d = 64 the best guess gives A within 3% of
   (8/3pi)^2 d = 0.7205 d, the value of the "pretty good" measurement (Montanaro 2007).
O4 PASS if the long-history law still holds within 10% for tiny records, d = 8 (all four
   shapes, thermal scale d/5), M = 16 d, averaged over 40 draws.
"""
import json, pathlib
from concurrent.futures import ProcessPoolExecutor
import numpy as np


def record(kind, d):
    a = np.arange(1, d + 1)
    p = dict(even=np.ones(d), linear=a * 1., thermal=np.exp(-a / (12 if d == 64 else d / 5)), power=1 / a)[kind]
    return p / p.sum()


half = lambda p: np.sqrt(p).sum() ** 2
KINDS = ("even", "linear", "thermal", "power")


def best(x, tol=2e-3, steps=4000):
    """Best chance (times M) of naming the column of x, bracketed by a valid measurement and a valid ceiling."""
    x = x / np.linalg.norm(x, axis=0); g = np.ones(x.shape[1]); lo, hi = 0, np.inf
    for i in range(steps):
        w, v = np.linalg.eigh((x * g) @ x.T); keep = w > 1e-12 * w[-1]; k = np.sqrt(w[keep]); y = v[:, keep].T @ x
        h = (y ** 2 / k[:, None]).sum(0); lo = max(lo, (g * h ** 2).sum()); hi = min(hi, k.sum() * h.max())
        if hi - lo < tol * lo: break
        g = g * h ** 2
    return lo, hi


def draw(job):
    kind, d, M, seed = job; rng = np.random.default_rng([KINDS.index(kind), d, M, seed])
    lo, hi = best(np.sqrt(record(kind, d))[:, None] * rng.normal(size=(d, M)), tol=2e-3 if M > 20 else 1e-6); return kind, d, M, lo, hi


def main():
    short = {k: max(2, round(.1 / (record(k, 64) ** 2).sum())) for k in KINDS}
    jobs = [(k, 64, 1024, s) for k in KINDS for s in range(5)] + [(k, 64, short[k], s) for k in KINDS for s in range(400)] + [("even", 64, 64, s) for s in range(20)] + [(k, 8, 128, s) for k in KINDS for s in range(40)]
    with ProcessPoolExecutor(4) as ex: rows = list(ex.map(draw, jobs, chunksize=4))
    get = lambda k, d, M: np.array([r[3:] for r in rows if r[:3] == (k, d, M)])
    T = {}
    for k in KINDS:
        p = record(k, 64); g = get(k, 64, 1024); s = get(k, 64, short[k]); q = get(k, 8, 128)
        T[k] = dict(half=half(p), shannon=float(np.exp(-(p * np.log(p)).sum())), two=float(1 / (p ** 2).sum()), A=float(g.mean()), bracket=float((g[:, 1] / g[:, 0]).max() - 1), long=float(g.mean() / half(p)), M_short=short[k],
                    mistake=float(1 - s.mean() / short[k]), formula=float(short[k] / 4 * (p ** 2).sum()), tiny=float(q.mean() / half(record(k, 8))))
    even = get("even", 64, 64); o3 = float(even.mean() / 64)
    out = dict(O1=all(abs(t["long"] - 1) <= .05 for t in T.values()), O2=all(abs(t["mistake"] / t["formula"] - 1) <= .2 for t in T.values()), O3=abs(o3 / (8 / 3 / np.pi) ** 2 - 1) <= .03, O4=all(abs(t["tiny"] - 1) <= .1 for t in T.values()))
    pathlib.Path(__file__).with_name("results.json").write_text(json.dumps(dict(passed={k: bool(v) for k, v in out.items()}, even_square=o3, table=T)))
    print({k: bool(v) for k, v in out.items()}, "square", o3, "bracket", float((even[:, 1] / even[:, 0]).max() - 1))
    for k, t in T.items(): print(k, {a: round(b, 4) for a, b in t.items()})


if __name__ == "__main__":
    main()
