"""Round two. V2 failed on small numbers: at s = 2048 there were 1 to 4 disagreements in 1,600
cases. Here every pair (a, its stand-in a') is compared on 4,000 private events b, and the
chance of disagreement is taken as twice the mean share, as in the proof.

PASS RULES, fixed before the first run
  V5  d = 1, 2, 3, s = 32, 128, 512, 2048, 320 events a each: slope of the doubled share
      within 10% of -1.
  V6  the values agree with the counts of V2: summed over s, the expected number of
      disagreements in V2 lies within 3 standard deviations of the number found, for each d.
"""
import json, os
import numpy as np
from multiprocessing import Pool
from tests import rel, twin
HERE = os.path.dirname(os.path.abspath(__file__))
def one(a):
    d, s, seed = a; rng = np.random.default_rng([5, d, s, seed]); o = []
    for _ in range(4):
        P = rng.random((s, d+1)); X = rng.random(d+1); Y = twin(X, P, rel(P, X[None])[0], rng); B = rng.random((4000, d+1))
        o.append((rel(B, X[None])[0] != rel(B, Y[None])[0]).mean())
    return o
if __name__ == '__main__':
    ks = [32, 128, 512, 2048]; old = json.load(open(os.path.join(HERE, 'results.json')))['V2']['share']; out = {}
    with Pool(4) as p:
        v = {d: [np.concatenate(p.map(one, [(d, s, i) for i in range(80)], chunksize=2)) for s in ks] for d in (1, 2, 3)}
    m = {d: [2*float(x.mean()) for x in v[d]] for d in v}; se = {d: [2*float(x.std()/len(x)**.5) for x in v[d]] for d in v}
    sl = {d: float(np.polyfit(np.log(ks), np.log(m[d]), 1)[0]) for d in m}
    out['V5'] = dict(s=ks, share=m, se=se, slopes=sl, times_s={d: [q*s for q, s in zip(m[d], ks)] for d in m}, ok=all(abs(x+1) < .1 for x in sl.values()))
    c = {d: (1600*sum(m[d]), 1600*sum(old[str(d)])) for d in m}; out['V6'] = dict(expected_found=c, ok=all(abs(a-b) < 3*a**.5 for a, b in c.values()))
    for k, q in out.items(): print(k, 'PASS' if q['ok'] else 'FAIL', json.dumps(q, default=float))
    json.dump(out, open(os.path.join(HERE, 'results_two.json'), 'w'), indent=1, default=float)
