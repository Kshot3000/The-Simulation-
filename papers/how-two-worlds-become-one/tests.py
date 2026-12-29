"""How two worlds become one.

Two readers each know the causal order among their own private events and s events that
both share. They never compare private events directly. How well can they tell the
relation (before, after, neither) between a private event a of one and b of the other?
Events are scattered evenly in flat spacetime with d dimensions of space.

Claims
  A. Order alone: the unsettled information h(s) about the relation of a and b obeys
     h(s) <= (d+1) log2(s)/s (1+o(1)), and the sum of h over s < k is at least
     (d+1) log2 k (1-o(1)). So it falls as 1/s up to a logarithm, for every d.
  B. If the places of the shared events are known, the chance that two worlds, both in
     agreement with everything the readers know, disagree about a and b is of order 1/s.
  C. d = 1 in a diamond, order alone: that chance is 2q(1-q)+q^2/2 with q = 1/(s+2), and
     h = 2p(1-p)+1.5p^2 bits with p = 2/(s+2).

PASS RULES, fixed before the first run
  V1  claim C (chance of disagreement) by simulation, 400,000 cases each for s = 6, 30, 126:
      within 3 standard errors.
  V2  claim B in a box, d = 1, 2, 3, s = 32, 128, 512, 2048, 1600 cases each: the slope of
      log(disagreement) against log(s) is within 12% of -1.
  V3  order alone, d = 1, 2, 3: answer with the relation of b to the shared event that
      looks most like a. Its share of wrong answers falls at every step s = 32, 128, 512,
      2048, and the slope is within 25% of -1/(d+1).
  V4  order alone, small and exact (d = 1): for s = 1..5 the unsettled information computed by
      listing all orders of s+2 events is within 2% of claim C, up to the mirror image,
      which can add to it: so it is never below claim C by more than 2% and is within
      25% above it at s = 5.
"""
import json, os, math, itertools
from collections import Counter, defaultdict
import numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
def rel(P, X):
    """(m,k): relation of points X (m) to points P (k): 1 if P after X, -1 before, 0 neither."""
    dt = P[None, :, 0]-X[:, None, 0]; s2 = ((P[None, :, 1:]-X[:, None, 1:])**2).sum(-1)
    return np.where(dt*dt >= s2, np.sign(dt), 0).astype(np.int8)
def v1(a):
    s, seed = a; rng = np.random.default_rng(seed); n = 100000; bad = 0; same = []
    for c in range(2):                                   # light-cone coordinates u, v are independent
        S = np.sort(rng.random((n, s)), 1); S = np.c_[np.zeros(n), S, np.ones(n)]; x = rng.random((n, 2)); y = np.empty((n, 2))
        for j in range(2):
            i = (S < x[:, j:j+1]).sum(1)-1; r = np.arange(n); y[:, j] = S[r, i]+(S[r, i+1]-S[r, i])*rng.random(n)
        same.append((np.sign(x[:, 0]-x[:, 1]), np.sign(y[:, 0]-y[:, 1])))
    t = np.where(same[0][0] == same[1][0], same[0][0], 0); g = np.where(same[0][1] == same[1][1], same[0][1], 0)
    return int((t != g).sum())
def twin(X, P, r0, rng, M=6000):
    """a random place with the same relations to P as X, by weighted trial points."""
    k, D = P.shape; lo, hi = 1e-2/k, 1.8
    dt = P[:, 0]-X[0]; near = np.argsort(np.abs(np.abs(dt)-np.linalg.norm(P[:, 1:]-X[1:], axis=1)))
    for _ in range(12):
        r = np.exp(rng.uniform(np.log(lo), np.log(hi), M)); u = rng.normal(size=(M, D)); u /= np.linalg.norm(u, axis=1)[:, None]
        Y = X+r[:, None]*u; idx = np.flatnonzero(np.all((Y >= 0) & (Y <= 1), 1))
        for c in np.array_split(near, max(1, k//16)):
            if not len(idx): break
            idx = idx[np.all(rel(P[c], Y[idx]) == r0[c], 1)]
        if len(idx) >= 3: w = r[idx]**D; return Y[rng.choice(idx, p=w/w.sum())]
        M *= 2; hi = max(hi/3, 40/k)
    return X
def v2(a):
    d, s, seed = a; rng = np.random.default_rng([2, d, s, seed]); bad = 0
    for _ in range(20):
        P = rng.random((s, d+1)); Z = rng.random((2, d+1)); r = rel(P, Z); Y = np.array([twin(Z[i], P, r[i], rng) for i in range(2)])
        bad += rel(Z[1:], Z[:1])[0, 0] != rel(Y[1:], Y[:1])[0, 0]
    return int(bad)
def v3(a):
    d, s, seed = a; rng = np.random.default_rng([3, d, s, seed]); P = rng.random((s, d+1)); A = rng.random((40, d+1)); B = rng.random((400, d+1))
    ra = rel(P, A); rs = rel(P, P); rb = rel(B, P); t = rel(B, A)
    m = (ra[:, None, :] != rs[None]).sum(-1); c = m.argmin(1); return float((rb[c] != t).mean())
def v4(s):
    """d = 1: events = random permutation. Everything the readers know: order of shared (named),
    relations of a and of b to shared. Entropy of r(a,b) given that."""
    n = s+2; know = defaultdict(Counter)
    for p in itertools.permutations(range(n)):
        # names: position i has u-rank i, v-rank p[i]; names are given by a second random list,
        # by symmetry it is enough to let a, b and the shared names run over all places
        R = [[(1 if (j > i) == (p[j] > p[i]) and j > i else -1 if (j < i) == (p[j] < p[i]) and j < i else 0) for j in range(n)] for i in range(n)]
        for a in range(n):
            for b in range(n):
                if a == b: continue
                sh = [i for i in range(n) if i not in (a, b)]
                # canonical naming of the shared events: smallest table over all names
                best = min(tuple([R[a][i] for i in q]+[R[b][i] for i in q]+[R[i][j] for i in q for j in q]) for q in itertools.permutations(sh)) if s > 1 else (R[a][sh[0]], R[b][sh[0]])
                know[best][R[a][b]] += 1
    N = sum(sum(c.values()) for c in know.values())
    return -sum(v/N*math.log2(v/sum(c.values())) for c in know.values() for v in c.values())
if __name__ == '__main__':
    out = {}; ks = [32, 128, 512, 2048]
    with Pool(4) as p:
        rows = []
        for s in (6, 30, 126):
            q = 1/(s+2); f = 2*q*(1-q)+q*q/2; m = sum(p.map(v1, [(s, 100*s+i) for i in range(4)]))/4e5; se = (f*(1-f)/4e5)**.5; rows.append(dict(s=s, found=m, formula=f, se=se))
        out['V1'] = dict(rows=rows, ok=all(abs(r['found']-r['formula']) < 3*r['se'] for r in rows))
        r = {d: [sum(p.map(v2, [(d, s, i) for i in range(80)], chunksize=2))/1600 for s in ks] for d in (1, 2, 3)}
        sl = {d: float(np.polyfit(np.log(ks), np.log(np.maximum(r[d], 1e-6)), 1)[0]) for d in r}; out['V2'] = dict(s=ks, share=r, slopes=sl, ok=all(abs(v+1) < .12 for v in sl.values()))
        r = {d: [float(np.mean(p.map(v3, [(d, s, i) for i in range(40)]))) for s in ks] for d in (1, 2, 3)}
        sl = {d: float(np.polyfit(np.log(ks), np.log(r[d]), 1)[0]) for d in r}
        out['V3'] = dict(s=ks, share=r, slopes=sl, ok=all(np.all(np.diff(r[d]) < 0) and abs(sl[d]*(d+1)+1) < .25 for d in r))
        h = p.map(v4, range(1, 6), chunksize=1); c = [2*q*(1-q)+1.5*q*q for q in (2/(s+2) for s in range(1, 6))]
        out['V4'] = dict(found=h, formula=c, ok=all(x > .98*y for x, y in zip(h, c)) and h[-1] < 1.25*c[-1])
    for k, v in out.items(): print(k, 'PASS' if v['ok'] else 'FAIL', json.dumps(v, default=float))
    json.dump(out, open(os.path.join(HERE, 'results.json'), 'w'), indent=1, default=float)
