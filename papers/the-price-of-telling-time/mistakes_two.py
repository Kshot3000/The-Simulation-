"""Second round. Y1 failed at P = 0.2 only (0.75% off) and Y2 missed its 6% mark (6.5%).
Rules committed before the first run. Causes found by hand: the levels in Y1 sat at the left end of
each step, which shifts every energy down by half a step. In Y2 the gap halves whenever the row
doubles, so it is a 1/k effect of a short row.
Y4 PASS if with levels in the middle of each step Y1 passes unchanged.
Y5 PASS if for P = 0.7 and rows of 10 and 20 ticks the least energies extrapolate (gap ~ 1/k) to within 2% of E(0.7).
"""
import json, pathlib
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import mistakes as m


def go(job): return m.search(job, .7)


def main():
    y = [[P, m.price(P), m.levels(P) + .5 / 2000] for P in (.99, .9, .7, .5, .2)]
    with ProcessPoolExecutor(4) as ex: rows = list(ex.map(go, [(k, s) for k in (20, 10) for s in range(4)]))
    b = {k: min(E + (.7 - P) * .3 for kk, P, E in rows if kk == k and abs(P - .7) < .01) for k in (10, 20)}; lim = 2 * b[20] - b[10]
    out = dict(Y4=all(abs(v[2] / v[1] - 1) < .005 for v in y), Y5=abs(lim / m.price(.7) - 1) < .02)
    pathlib.Path(__file__).with_name("mistakes_two.json").write_text(json.dumps(dict(passed={k: bool(v) for k, v in out.items()}, curve=y, rows=b, limit=lim, target=m.price(.7))))
    print({k: bool(v) for k, v in out.items()}, np.round(y, 5).tolist(), b, lim, m.price(.7))


if __name__ == "__main__":
    main()
