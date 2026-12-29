"""Round two. E4 failed because the edges of the region were weighted wrongly on
the grid of momenta (an overlap of exactly 1/1001 at every event). Here every
class of (energy, momentum) is counted exactly once.

PASS RULES, fixed before the first run
  E5  the same as E4: 7 x 7 events, every overlap below 1e-6, energy within 1% of 3/4.
  E6  one flash alone (right mover only, any of 200 random momentum profiles):
      events on one light path are never told apart (overlap above 0.999), while
      the two-flash state of E5 tells the same events apart (below 1e-6).
  E7  the best grid found in E3, computed again with 200,000 fresh points, is
      below 0.83 and above the bound 0.7908.
"""
import json, os
import numpy as np
from tests import folded
HERE = os.path.dirname(os.path.abspath(__file__))
n = 400
d, j = np.meshgrid(np.arange(-n//2+1, n//2+1), np.arange(n//2), indexing='ij')
s = np.abs(d)+1+2*j                       # a=(s+d)/2n, b=(s-d)/2n: both flashes have energy > 0
assert ((s-np.abs(d)) > 0).all()
E, P = s.ravel()/n, d.ravel()/n
R = [(t, x) for t in range(-6, 7) for x in range(-6, 7) if (t, x) != (0, 0)]
ov = {g: abs(np.exp(2j*np.pi*(E*g[0]-P*g[1])).mean()) for g in R}
out = {'E5': dict(worst=max(ov.values()), energy=E.mean(), ok=bool(max(ov.values()) < 1e-6 and abs(E.mean()/.75-1) < .01))}
rng = np.random.default_rng(5); p = (np.arange(800)+.5)/400; lo = 1.
for _ in range(200):
    w = rng.random(800)**rng.uniform(.5, 6); w /= w.sum()
    lo = min(lo, min(abs((w*np.exp(2j*np.pi*(p*m-p*m))).sum()) for m in range(1, 7)))
two = max(ov[(m, m)] for m in range(1, 7))
out['E6'] = dict(one_flash_least=float(lo), two_flash_most=float(two), ok=bool(lo > .999 and two < 1e-6))
B = np.array(json.load(open(os.path.join(HERE, 'results.json')))['E3']['best'][2])
e = np.concatenate([folded(B, rng.random((20000, 4))) for _ in range(10)])
out['E7'] = dict(energy=float(e.mean()), err=float(e.std()/len(e)**.5), bound=.8*(3/np.pi)**.25, ok=bool(.7908 < e.mean() < .83))
for k, v in out.items(): print(k, 'PASS' if v['ok'] else 'FAIL', v)
json.dump(out, open(os.path.join(HERE, 'results_two.json'), 'w'), indent=1)
