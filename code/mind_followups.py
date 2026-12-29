"""Follow-ups to mind_tests.py, written AFTER seeing its results. They change no
verdict; they ask why M1 and M2(b) failed.
F1 Does M1's negative link survive holding the strength of internal wiring fixed?
F2 Tune 24 networks to render better, step by step. Does integration rise?
   Repeated with internal wiring removed, to see whether loops help at all.
F3 Does the single-part mark in M2 keep fading as the chain gets longer?"""
import json, os
os.environ.setdefault("OMP_NUM_THREADS", "1")
from multiprocessing import Pool
import numpy as np
from scipy.stats import rankdata
from mind_tests import OUT, m2, measure, network


def f1():
    rng = np.random.default_rng(1); a = []                 # same networks as M1
    for _ in range(300):
        n = network(rng); a.append((*measure(n), np.abs(n[0]).sum()))
    r, i, j = (rankdata(c) for c in np.array(a).T); c = np.corrcoef([r, i, j])
    return dict(rendering_vs_wiring=c[0, 2], integration_vs_wiring=c[1, 2],
                partial=(c[0, 1] - c[0, 2] * c[1, 2]) / np.sqrt((1 - c[0, 2] ** 2) * (1 - c[1, 2] ** 2)))


def climb(job):
    seed, loops = job; rng = np.random.default_rng(1000 + seed); net = network(rng)
    if not loops: net = (net[0] * 0, *net[1:])
    first = best = measure(net)
    for _ in range(400):
        new = tuple(np.clip(w + rng.normal(size=w.shape) * .3 * (loops or k > 0), -3, 3) for k, w in enumerate(net))
        m = measure(new)
        if m[0] > best[0]: net, best = new, m
    return first, best


def f3(n):
    d, _ = m2(n, 20, n // 2 - 1); return n, d["best_single_part_late"], d["mean_single_part_late"], d["by_piece_size"]


if __name__ == "__main__":
    with Pool(4) as p:
        big = p.map_async(f3, [14, 12, 10, 8], chunksize=1)
        lp = np.array(p.map(climb, [(s, True) for s in range(24)], chunksize=1))
        no = np.array(p.map(climb, [(s, False) for s in range(24)], chunksize=1)); sizes = sorted(big.get())
    res = dict(F1={k: float(v) for k, v in f1().items()},
        F2=dict(columns=["rendering", "integration"], before=lp[:, 0].mean(0).tolist(), after=lp[:, 1].mean(0).tolist(),
                share_integration_rose=float((lp[:, 1, 1] > lp[:, 0, 1]).mean()), no_loops_after=no[:, 1].mean(0).tolist(),
                best_with_loops=lp[:, 1, 0].max(), best_without_loops=no[:, 1, 0].max()),
        F3=[dict(parts=a, best_part=b, average_part=c, by_piece_size=d) for a, b, c, d in sizes])
    print(json.dumps(res, indent=1)); (OUT / "mind_followups.json").write_text(json.dumps(res, indent=1))
