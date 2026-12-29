"""Does time end where contact ends? Two hand-derived counterexamples, checked here.

Not a pass/fail test: the answers were worked out first. This confirms them by
symbolic curvature and by tracing light numerically.

A. Flat collapsing universe with scale a(t) = -t, t -> 0-. Matter with rho + 3p = 0.
B. An ordinary moment of empty flat space, and the last moments of a black hole:
   distance light can still cover, divided by the time left.
"""
import json, pathlib
import numpy as np
import sympy as sp
from scipy.integrate import quad

s, q, x, y, z = sp.symbols("s q x y z", positive=True)      # s = time left


def curvature(g, X):
    n, gi = 4, g.inv()
    G = [[[sum(gi[a, d]*(g[d, b].diff(X[c]) + g[d, c].diff(X[b]) - g[b, c].diff(X[d])) for d in range(n))/2
           for c in range(n)] for b in range(n)] for a in range(n)]
    R = [[[[G[a][b][d].diff(X[c]) - G[a][b][c].diff(X[d]) + sum(G[a][c][e]*G[e][b][d] - G[a][d][e]*G[e][b][c] for e in range(n))
            for d in range(n)] for c in range(n)] for b in range(n)] for a in range(n)]
    Ric = sp.Matrix(n, n, lambda b, d: sum(R[a][b][a][d] for a in range(n)))
    S = sum(gi[a, a]*Ric[a, a] for a in range(n))
    K = sum(g[a, a]*gi[b, b]*gi[c, c]*gi[d, d]*R[a][b][c][d]**2 for a in range(n) for b in range(n) for c in range(n) for d in range(n))
    E = (Ric - g*S/2)
    return sp.simplify(K), sp.simplify(E[0, 0]), sp.simplify(E[1, 1]/g[1, 1])


K, rho, p = curvature(sp.diag(-1, s**(2*q), s**(2*q), s**(2*q)), (s, x, y, z))
at = lambda e, v=1: sp.simplify(e.subs(q, v))
out = dict(kretschmann=str(sp.factor(K)), crunch=dict(K=str(at(K)), rho=str(at(rho)), p=str(at(p)), rho_plus_3p=str(at(rho + 3*p))))
# distance in the coordinate x that light covers from s=1 down to s=e
reach = lambda v, e: quad(lambda u: np.exp(u*(1 - v)), np.log(e), 0)[0]
out["reach_from_1"] = {f"a=s^{v}": [round(reach(v, e), 3) for e in (1e-2, 1e-4, 1e-8)] for v in (0, .5, 1)}
# there-and-back messages between two people one unit apart, a = s, until s = e
def trips(e):
    t, n = 0., 0
    while True:
        for _ in range(2):
            t += 1        # light crosses dx = 1 while ln(1/s) grows by 1
        if np.exp(-t) < e: return n
        n += 1
out["round_trips_before_s"] = {str(e): trips(e) for e in (1e-4, 1e-8, 1e-16, 1e-64)}


# black hole, r_s = c = 1: proper time left (longest path), reach along and around, in ruler distance
def hole(r):
    left = quad(lambda u: np.sqrt(u/(1 - u)), 0, r)[0]
    along = np.sqrt(1/r - 1)*quad(lambda u: u/(1 - u), 0, r)[0]
    around = r*quad(lambda u: 2/np.sqrt(1 - u*u), 0, np.sqrt(r))[0]
    return dict(r=r, along=along/left, around=around/left)
out["black_hole_reach_over_time_left"] = [hole(r) for r in (.1, .01, .0001)]
out["ordinary_moment_reach_over_time_left"] = 1
pathlib.Path(__file__).resolve().parent.parent.joinpath("assets/data/contact.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
