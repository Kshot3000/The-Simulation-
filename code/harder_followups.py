"""What the harder tests taught, turned into new predictions and tested on fresh
cases. The rules below were committed to the public repository before the first
run. They were written after exploring the results of harder_tests.py, so they
use settings that had not been tried.

What the exploration suggested:
 * In a world with chance the mark of one choice fades about as fast in a wide
   world as in a narrow one. Of the 88 laws, the four that kept it longest
   (232, 23, 77, 178) are the four in which each cell follows, or defies, a
   majority vote. Voting repairs mistakes.
 * A heavy field fooled the reader into a second time direction because the
   reader assumed a weightless one.
 * Noise is beaten by more events.

 N1 WHAT MAKES A CHOICE LAST? 9 cells, 0.5% accidents, row 200, 20 random first
    rows, every single change, all 88 laws. PASS if the four voting laws are the
    four with the largest mark.
 N2 WHY? Repairing should turn one accident per loss into two at once. Follow two
    opposite pages (all 0, all 1; 10 cells) with 0.3%, 1% and 3% accidents and
    measure the long-run share of the mark lost per row. PASS if that loss
    grows as (accident rate)^p with p >= 1.5 under voting (232) and p <= 1.2 under
    plain copying (204). Expected to pass: this is how error correction works.
 N3 DOES A BIGGER WORLD REMEMBER LONGER? Rule 110, 0.5% accidents. PASS (it does
    not) if the row at which the mark drops below half differs by less than 25%
    between 8 and 16 cells.
 N4 WEIGHING THE FIELD. The reader now tries masses 0 to 0.3 as well and keeps the
    one that leaves the smallest leftover share. 10 fields with random mass
    between 0 and 0.12, 4 runs each, 10% noise. PASS if it reads 3+1 in at
    least 90% of runs AND its median error in the mass is at most 0.025.
    Exploration showed that it breaks down by mass 0.15.
 N5 MORE EVENTS AGAINST NOISE. 50% noise, where 60 events never gave the right
    answer, now with 500 events. PASS if at least 90% of 40 runs read 3+1.
"""
import json, sys
import numpy as np
from scipy.special import kv
import fourth_dimension as F
import harder_tests as H

VOTING = (232, 23, 77, 178)


def n1():
    m = {r: H.forget(9, .005, 199, np.random.default_rng(91), pages=20, rule=r)[-1] for r in H.classes()}
    top = sorted(m, key=m.get, reverse=True)
    return dict(top=[[r, round(m[r], 4)] for r in top[:10]], single_untouched_cell=float(.99 ** 199), rule_110=m[110]), set(top[:4]) == set(VOTING)


def opposite(rule, eps, rows, w=10):
    N = 1 << w; s = np.arange(N); b = ((s[:, None] >> np.arange(w)) & 1).astype(np.uint8); nxt = (H.step(b, rule).astype(np.int64) << np.arange(w)).sum(1)
    d = np.zeros(N); d[0], d[-1] = 1, -1; out = [1.]
    for _ in range(rows):
        d = np.bincount(nxt, d, N)
        for j in range(w): e = d.reshape(-1, 2, 1 << j); d = ((1 - eps) * e + eps * e[:, ::-1]).ravel()
        out.append(float(np.abs(d).sum() / 2))
    return out


def n2():
    out = {}
    for name, r in (("voting", 232), ("copying", 204)):
        loss = []
        for e in (.003, .01, .03):
            m = opposite(r, e, 1200); k = max(i for i, x in enumerate(m) if x > 1e-9); a = k * 3 // 4
            loss.append(1 - (m[k] / m[a]) ** (1 / (k - a)))
        out[name] = dict(loss_per_row=loss, power=float(np.polyfit(np.log([.003, .01, .03]), np.log(loss), 1)[0]), curve_1pct=[round(x, 4) for x in opposite(r, .01, 400)[::10]])
    return out, out["voting"]["power"] >= 1.5 and out["copying"]["power"] <= 1.2


def n3():
    half = {}
    for w in (8, 10, 12, 14, 16):
        m = H.forget(w, .005, 80, np.random.default_rng(93), pages={8: 40, 10: 30, 12: 15, 14: 6, 16: 3}[w])
        i = next(i for i, x in enumerate(m) if x < .5); half[w] = float(i - 1 + (m[i - 1] - .5) / (m[i - 1] - m[i]))
    return dict(half_life=half), abs(half[16] / half[8] - 1) < .25


def undo(w, m):
    """Squared separation from W = m K1(m s)/(4 pi^2 s), by repeated correction."""
    s2 = 1 / (4 * np.pi ** 2 * w); z = s2
    if m:
        for _ in range(60): s = np.sqrt(z); z = .5 * z + .5 * m * s * kv(1, m * s) * s2
    return z


def weigh(w):
    best = None
    for m in (0, .025, .05, .075, .1, .125, .15, .175, .2, .25, .3):
        S = np.real(undo(w, m)); np.fill_diagonal(S, 0)
        if not np.isfinite(S).all(): continue
        e = np.abs(F.gram(S)[0]); c = (e[e < e.max() / 4].sum() / e.sum(), m, F.read(S)); best = c if best is None else min(best, c)
    return best[1:]


def n4():
    rng = np.random.default_rng(94); keep = np.where(np.isfinite(F.OM), F.OM, 0); rows = []
    for M in np.sort(rng.uniform(0, .12, 10)):
        F.OM = np.sqrt(keep ** 2 + M * M); W = F.correlations()
        for _ in range(4):
            X = np.unique(rng.integers(0, F.BOX + 1, (60, 4)), axis=0); d = np.abs(X[:, None] - X[None]); w = W[tuple(np.moveaxis(d, -1, 0))] * np.exp(.1 * F.sym(rng, len(X)))
            m, r = weigh(w); S = np.real(1 / w); np.fill_diagonal(S, 0); rows.append([round(float(M), 4), m, r == (3, 1), F.read(S) == (3, 1)])
    a = np.array(rows, float); err = float(np.median(np.abs(a[:, 1] - a[:, 0])))
    return dict(right=float(a[:, 2].mean()), old_reader_right=float(a[:, 3].mean()), median_mass_error=err, columns=["mass", "mass_read", "right", "old_reader_right"], rows=rows), bool(a[:, 2].mean() >= .9 and err <= .025)


def n5(n=40):
    W = F.correlations(); F.EVENTS = 500; rng = np.random.default_rng(95); o = H.tally([F.read(F.events(rng, W, noise=.5)[1]) for _ in range(n)], n, (3, 1)); return o, o["right"] >= .9


if __name__ == "__main__":
    for k in sys.argv[1:] or ("n1", "n2", "n3", "n4", "n5"):
        d, ok = globals()[k](); d = dict(verdict="PASS" if ok else "FAIL", **d); print(k.upper(), json.dumps(d), flush=True)
        p = H.OUT / "harder.json"; o = json.loads(p.read_text()); o.setdefault("followups", {})[k.upper()] = d; p.write_text(json.dumps(o, indent=1))
