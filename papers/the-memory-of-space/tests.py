"""The memory of space: how many bits does the order of events hold?

n events are scattered evenly at random in a region of flat spacetime with d
dimensions of space and one of time (D = d+1). Their ORDER says for each pair
which one can have caused the other, or neither.

Claim: the order of unnamed events holds d n log2(n) bits, up to o(n log n).
With names it is (d+1) n log2(n). Route: a new event among k old ones falls into a
class of places with the same relations to all of them; the classes have a typical
volume k^-(d+1), so each new event adds (d+1) log2 k bits, one log2 k of which is
only its name (its place in the time order).

PASS RULES, fixed before the first run
  S1  mean of -log2(volume of the class) against log2 k, k = 64 ... 4096, 80 events per
      point, inner part of a unit box: slope within 6% of d+1 for d = 1, 2, 3.
  S2  the same slope from log2 of the MEAN volume (the quantity in the proof) is
      within 12% of d+1.
  S3  d = 1, exact: the entropy of the unnamed order of n events in a diamond is
      log2(n!) minus a gap that lies between 1.2 and 2.2 bits at n = 8 and
      changes by less than 0.25 from n = 7 to n = 8.
  S4  coordinates rounded to 2 log2(n) + 4 bits give the whole order without one mistake
      in at least 80% of 200 scatterings of n = 200 events, for d = 1, 2, 3.
"""
import json, os, itertools, math
from collections import Counter
import numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))

def rel(P, X):
    """relation of points X (m,D) to points P (k,D): 1 if P after X, -1 if before, 0 neither."""
    dt = P[None, :, 0]-X[:, None, 0]; s2 = ((P[None, :, 1:]-X[:, None, 1:])**2).sum(-1)
    return np.where(dt*dt >= s2, np.sign(dt), 0).astype(np.int8)
def classvol(a):
    d, k, seed = a; rng = np.random.default_rng([d, k, seed]); D = d+1
    P = rng.random((k, D)); X = .2+.6*rng.random(D); r0 = rel(P, X[None])[0]
    M = 60000; lo, hi = 1e-3/k, 40/k**1.0; hi = min(max(hi, .05), 1.8)
    lr = rng.uniform(np.log(lo), np.log(hi), M); r = np.exp(lr); u = rng.normal(size=(M, D)); u /= np.linalg.norm(u, axis=1)[:, None]
    Y = X+r[:, None]*u; ok = np.all((Y >= 0) & (Y <= 1), 1)
    S = 2*np.pi**(D/2)/math.gamma(D/2); w = S*r**D*np.log(hi/lo)          # dV / density of samples
    # the points whose light cones pass nearest to X come first: most samples fail there
    dt = P[:, 0]-X[0]; near = np.argsort(np.abs(np.abs(dt)-np.linalg.norm(P[:, 1:]-X[1:], axis=1)))
    idx = np.flatnonzero(ok)
    for c in np.array_split(near, max(1, k//32)):
        if not len(idx): break
        idx = idx[np.all(rel(P[c], Y[idx]) == r0[c], 1)]
    return float(w[idx].sum()/M+S*lo**D/D)

def exact(n):
    """entropy of the isomorphism class of the order of a random permutation (d = 1 diamond)."""
    c = Counter()
    for p in itertools.permutations(range(n)):
        # canonical form by repeated refinement, then a full search inside tied groups
        up = [[i < j and p[i] < p[j] for j in range(n)] for i in range(n)]
        col = [0]*n
        for _ in range(4):
            key = [(col[i], tuple(sorted(col[j] for j in range(n) if up[i][j])), tuple(sorted(col[j] for j in range(n) if up[j][i]))) for i in range(n)]
            rk = {v: q for q, v in enumerate(sorted(set(key)))}; col = [rk[v] for v in key]
        groups = [[i for i in range(n) if col[i] == g] for g in range(max(col)+1)]
        # twins (same relations) can be swapped freely: order inside a group matters only for non-twins
        opts = []
        for g in groups:
            sig = {tuple(up[i])+tuple(up[j][i] for j in range(n)) for i in g}
            opts.append([tuple(g)] if len(sig) == 1 else list(itertools.permutations(g)))
        best = None
        for q in itertools.product(*opts):
            o = [i for g in q for i in g]; b = 0
            for i in o:
                for j in o: b = b*2+up[i][j]
            if best is None or b < best: best = b
        c[best] += 1
    N = math.factorial(n); return dict(n=n, classes=len(c), entropy=-sum(v/N*math.log2(v/N) for v in c.values()), log2fact=math.log2(N))

def rounding(a):
    d, seed = a; rng = np.random.default_rng([9, d, seed]); n = 200; X = rng.random((n, d+1))
    q = 2.0**math.ceil(2*math.log2(n)+4); return bool((rel(X, X) == rel(np.round(X*q)/q, np.round(X*q)/q)).all())

if __name__ == '__main__':
    out = {}; ks = [64, 256, 1024, 4096]
    with Pool(4) as p:
        S1 = {}; S2 = {}; vals = {}
        for d in (1, 2, 3):
            v = np.array(p.map(classvol, [(d, k, s) for k in ks for s in range(80)], chunksize=4)).reshape(len(ks), 80)
            h = -np.log2(v).mean(1); r2 = -np.log2(v.mean(1)); vals[d] = dict(k=ks, bits=h.tolist(), collision=r2.tolist())
            S1[d] = float(np.polyfit(np.log2(ks), h, 1)[0]); S2[d] = float(np.polyfit(np.log2(ks), r2, 1)[0])
        out['S1'] = dict(slopes=S1, data=vals, ok=all(abs(S1[d]/(d+1)-1) < .06 for d in S1))
        out['S2'] = dict(slopes=S2, ok=all(abs(S2[d]/(d+1)-1) < .12 for d in S2))
        e = p.map(exact, [3, 4, 5, 6, 7, 8], chunksize=1); g = [q['log2fact']-q['entropy'] for q in e]
        out['S3'] = dict(rows=e, gaps=g, ok=1.2 < g[-1] < 2.2 and abs(g[-1]-g[-2]) < .25)
        r = {d: float(np.mean(p.map(rounding, [(d, s) for s in range(200)]))) for d in (1, 2, 3)}; out['S4'] = dict(share=r, ok=min(r.values()) >= .8)
    for k, v in out.items(): print(k, 'PASS' if v['ok'] else 'FAIL', json.dumps(v))
    json.dump(out, open(os.path.join(HERE, 'results.json'), 'w'), indent=1)
