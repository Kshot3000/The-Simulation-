"""Round two: the claim corrected after round one failed. Rules committed before the first run.

Corrections, derived by hand after round one:
  mistakes: ((M-1)/4) e^{-S_2}, not (M/4): a moment is never confused with itself.
  long history: A -> e^{S_1/2} needs every single weight p_a to be small, and a history
  that is not exponentially long in 1/max p. If the history is longer than that, every
  direction gets visited and A creeps up towards d, the number of possible records.

P1 PASS if for the even, linear and thermal (scale 12 d/64) records at M = 16 d the excess
   |A / e^{S_1/2} - 1| is below 3% at d = 512, and for linear and thermal it falls at every
   doubling d = 64, 128, 256, 512 (5 draws each).
P2 PASS if the corrected formula for mistakes is within 10% for all four records at d = 512,
   M = 8 (400 draws each).
P3 PASS if for the thermal record with d = 4 (scale d/5) and M = 20,000 A exceeds 0.9 d,
   while e^{S_1/2} is below 0.65 d (4 draws).
"""
import json, pathlib
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from tests import KINDS, best, half


def record(kind, d):
    a = np.arange(1, d + 1); s = d / 5 if d < 64 else 12 * d / 64
    p = dict(even=np.ones(d), linear=a * 1., thermal=np.exp(-a / s), power=1 / a)[kind]; return p / p.sum()


def draw(job):
    kind, d, M, seed = job; rng = np.random.default_rng([99, KINDS.index(kind), d, M, seed])
    lo, hi = best(np.sqrt(record(kind, d))[:, None] * rng.normal(size=(d, M)), tol=1e-6 if M <= 20 else 4e-3, steps=600 if M > 5000 else 4000); return kind, d, M, lo, hi


def main():
    ds = (64, 128, 256, 512); jobs = [(k, d, 16 * d, s) for d in ds[::-1] for k in KINDS for s in range(5)] + [("thermal", 4, 20000, s) for s in range(4)] + [(k, 512, 8, s) for k in KINDS for s in range(400)]
    with ProcessPoolExecutor(4) as ex: rows = list(ex.map(draw, jobs))
    get = lambda k, d, M: np.array([r[3:] for r in rows if r[:3] == (k, d, M)])
    ex_ = {k: [float(get(k, d, 16 * d).mean() / half(record(k, d)) - 1) for d in ds] for k in KINDS}
    gap = max(float((get(k, d, 16 * d)[:, 1] / get(k, d, 16 * d)[:, 0]).max() - 1) for k in KINDS for d in ds)
    err = {k: [float(1 - get(k, 512, 8).mean() / 8), float(7 / 4 * (record(k, 512) ** 2).sum())] for k in KINDS}
    t = get("thermal", 4, 20000); tiny = dict(low=float(t[:, 0].mean()), high=float(t[:, 1].mean()), half=float(half(record("thermal", 4))))
    out = dict(P1=all(abs(ex_[k][-1]) < .03 for k in KINDS[:3]) and all(a > b for k in ("linear", "thermal") for a, b in zip(ex_[k], ex_[k][1:])), P2=all(abs(a / b - 1) <= .1 for a, b in err.values()), P3=tiny["low"] > 3.6 and tiny["half"] < 2.6)
    pathlib.Path(__file__).with_name("round_two.json").write_text(json.dumps(dict(passed={k: bool(v) for k, v in out.items()}, sizes=ds, excess=ex_, bracket=gap, mistakes=err, tiny=tiny)))
    print({k: bool(v) for k, v in out.items()}, "bracket", gap); print(ex_); print(err, {k: round(a / b, 3) for k, (a, b) in err.items()}); print(tiny)


if __name__ == "__main__":
    main()
