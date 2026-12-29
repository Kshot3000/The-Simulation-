"""The price of an event: what a messenger needs in order to say WHERE and WHEN.

Claims (h = c = 1; a messenger always has energy E >= |p|):
  A. Endless grid of events, places L apart and times tau apart. The least mean
     energy is 1/(2 tau) + 1/(4 L): the price of when plus the price of where.
  B. Any endless set of events with nu events per unit of spacetime volume, in
     any arrangement: E >= (D/(D+1)) E0, where the cone {|p| <= E <= E0} in the D
     spacetime dimensions has volume nu. For D = 4: 0.8 (3 nu/pi)^(1/4).
     For D = 2: (2/3) sqrt(nu).
  C. No single free particle can do this for a set that fills spacetime.
     Two particles of light can.

PASS RULES, fixed before the first run
  E1 (finite grids, may fail). For N places and k times, N in (3,5), k in (2,3,4),
     L = tau = 1, the least energy by linear programming is within 1% of
     (1-1/N^2)/4 + (1-1/k)/2.
  E2 (bound B, 1+1). Over a search of all grids of unit density, slanted ones
     included, no least energy is below 2/3, and the best is within 10% of it.
  E3 (bound B, 3+1). The same for 0.8 (3/pi)^(1/4) = 0.7908 over at least 200
     grids: none below (allowing 3 standard errors), best within 15%.
  E4 (simulation). Two flashes of light in 1+1, prepared on a line of momenta and
     moved to 7 x 7 events of a grid, are told apart: every overlap below 1e-6,
     and the mean energy is within 1% of claim A for L = tau.
"""
import json, os, itertools
import numpy as np
from scipy.optimize import linprog, minimize
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))

def e1(a):
    N, k = a; n = 60                          # n divisible by 2,3,4,5: contains the expected states
    x = np.arange(0, 3*n+1)/n; y = np.arange(-2*n, 2*n+1)/n
    X, Y = np.meshgrid(x, y, indexing='ij'); m = X >= np.abs(Y)-1e-12; X = X[m]; Y = Y[m]
    A = [np.ones(X.size)]; b = [1.]
    for t in range(k):
        for s in range(-N+1, N):
            if (t, s) > (0, 0):
                ph = 2*np.pi*(t*X - s*Y); A += [np.cos(ph), np.sin(ph)]; b += [0, 0]
    r = linprog(X, A_eq=np.array(A), b_eq=b, bounds=(0, None), method='highs')
    return dict(N=N, k=k, least=r.fun, formula=(1-1/N**2)/4+(1-1/k)/2)

def folded(B, u):
    """Mean over classes of the least E in each class. Rows of B: reciprocal grid (det 1).
    First coordinate is energy, the rest momentum."""
    D = B.shape[0]; R = {2: 6, 4: 2}[D]
    # reduce the basis a little so that a small range of integers is enough
    B = B.copy(); ch = True
    while ch:
        ch = False
        for i in range(D):
            for j in range(D):
                if i != j:
                    q = np.round(B[i]@B[j]/(B[j]@B[j]))
                    if q: B[i] -= q*B[j]; ch = True
    ints = np.array(list(itertools.product(range(-R, R+1), repeat=D)))@B
    c = np.array([1.0]+[0]*(D-1))
    k0 = u@B; k0 = k0 - np.round((k0-c)@np.linalg.inv(B))@B
    best = np.full(len(u), np.inf)
    for g in ints:
        k = k0+g; e = k[:, 0]; ok = e >= np.sqrt((k[:, 1:]**2).sum(1))
        best = np.where(ok & (e < best), e, best)
    return best

def e2_one(seed):
    rng = np.random.default_rng(seed); g = (np.arange(60)+.5)/60
    u = np.array(np.meshgrid(g, g)).reshape(2, -1).T
    def f(v):
        B = v.reshape(2, 2); d = abs(np.linalg.det(B))
        if d < 1e-2: return 9.
        e = folded(B/np.sqrt(d), u).mean(); return e if np.isfinite(e) else 9.
    r = minimize(f, rng.normal(size=4), method='Nelder-Mead', options=dict(maxiter=250))
    B = r.x.reshape(2, 2); B /= np.sqrt(abs(np.linalg.det(B)))
    return float(r.fun), B.tolist()

def e3_one(seed):
    rng = np.random.default_rng(1000+seed); u = rng.random((3000, 4))
    if seed % 2: B = rng.normal(size=(4, 4))
    else:                                        # upright grids: a time step and a space grid
        S = {0: np.eye(3), 1: np.array([[1, 1, 0], [1, 0, 1], [0, 1, 1.]]),
             2: np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1.]])}[seed//2 % 3]
        B = np.zeros((4, 4)); B[0, 0] = rng.uniform(.4, 2.5)
        B[1:, 1:] = S/abs(np.linalg.det(S))**(1/3)
        B[1:, 0] = rng.choice([0, .5, rng.random()], 3)*B[0, 0]
    B /= abs(np.linalg.det(B))**.25
    e = folded(B, u); return float(e.mean()), float(e.std()/np.sqrt(len(e))), B.tolist()

def e4():
    # right mover: E = p; left mover: E = -p. Total E = a+b, P = a-b, a,b >= 0.
    # Upright grid L = tau = 1: density in (E,P) flat over |P| <= 1/2, |P| <= E <= |P|+1.
    n = 400; a = (np.arange(2*n)+.5)/n; A, Bb = np.meshgrid(a, a, indexing='ij')
    E = A+Bb; P = A-Bb
    w = ((np.abs(P) < .5) & (E < np.abs(P)+1)).astype(float)
    w += .5*(np.isclose(np.abs(P), .5) & (E < np.abs(P)+1))       # edges shared by two cells
    w -= .0
    ed = np.isclose(E, np.abs(P)+1); w[ed] = .5*np.where(np.abs(P[ed]) < .5-1e-9, 1, .5)
    lo = np.isclose(E, np.abs(P)); w[lo] *= .5
    w /= w.sum(); worst = 0
    for t in range(-6, 7):
        for s in range(-6, 7):
            if (t, s) != (0, 0): worst = max(worst, abs((w*np.exp(2j*np.pi*(E*t-P*s))).sum()))
    return dict(worst=float(worst), energy=float((w*E).sum()), formula=.75)

if __name__ == '__main__':
    out = {}
    with Pool(4) as p:
        r = p.map(e1, [(N, k) for N in (3, 5) for k in (2, 3, 4)])
        out['E1'] = dict(rows=r, ok=all(abs(q['least']/q['formula']-1) < .01 for q in r))
        r = p.map(e2_one, range(24)); b = min(r)
        out['E2'] = dict(best=b, bound=2/3, ok=all(q[0] >= 2/3 for q in r) and b[0] < 1.1*2/3)
        r = p.map(e3_one, range(240)); r = [q for q in r if np.isfinite(q[0])]; b = min(r)
        B4 = .8*(3/np.pi)**.25
        out['E3'] = dict(n=len(r), best=b, bound=B4, ok=len(r) >= 200 and all(q[0]+3*q[1] >= B4 for q in r) and b[0] < 1.15*B4)
    r = e4(); out['E4'] = dict(r, ok=r['worst'] < 1e-6 and abs(r['energy']/.75-1) < .01)
    for k, v in out.items(): print(k, 'PASS' if v['ok'] else 'FAIL', json.dumps(v))
    json.dump(out, open(os.path.join(HERE, 'results.json'), 'w'), indent=1)
