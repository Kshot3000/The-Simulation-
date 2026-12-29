"""Round two. W1 failed because its linear program saw only gaps up to 60 tau, where a
function can cheat by growing further out. Here every trial function is right for all
gaps: h(t) = int_0^x b(w) sin(wt)/w dw + s sin(xt) with b(0) = 2/pi, so h -> 1 up to
the last wave. W5 repeated W3 in effect; here is a real test with both messengers.

PASS RULES, fixed before the first run
  W6  for x = 1..8: A/V <= L_lp(x), L_lp/(1+L_lp) <= (1-lambda0)/2, and at x = 8 L_lp is
      within 10% of sqrt(2/(pi x)) exp(-x).
  W7  two entangled messengers with 10 levels each, caps E_A tau = 6 and E_B tau = 1, 2, 3,
      event A at a known time: a see-saw over joint states and joint measurements (4 starts
      each) never gives an average error below A/(2V) at x = E_B tau.
"""
import json, os
import numpy as np
from multiprocessing import Pool
from scipy.optimize import linprog
from tests import AV, lam0, nodes
HERE = os.path.dirname(os.path.abspath(__file__))
def L_lp(x, m=16, R=80):
    u, W = np.polynomial.legendre.leggauss(int(400+x*R)); u = (u+1)/2; W = W/2
    t = np.concatenate([1+np.linspace(0, 1, 500)**2*4, np.linspace(5, R, int(75*x*4)+200)])
    S = np.sin(np.outer(t, x*u))*(W/u)                       # int_0^1 b sin(x u t)/u du
    P = np.stack([np.polynomial.legendre.Legendre.basis(j)(2*u*u-1) for j in range(m)], 1)
    M = np.c_[S@P, np.sin(x*t)]; o = np.ones((t.size, 1))
    b0 = np.r_[[(-1.)**j for j in range(m)], 0, 0]           # b at w = 0
    r = linprog(np.r_[np.zeros(m+1), 1], A_ub=np.block([[M, -o], [-M, -o]]), b_ub=np.r_[np.ones(t.size), -np.ones(t.size)],
                A_eq=[b0], b_eq=[2/np.pi], bounds=[(None, None)]*(m+1)+[(0, None)], method='highs')
    return float(r.fun)
def joint(a):
    xB, seed = a; n = 10; rng = np.random.default_rng(seed); z, c = nodes(xB, 60); s = np.r_[1, z]
    p = np.r_[.5, c]; p = p/p.sum()/2; e = np.linspace(0, xB, n)
    U = np.exp(-1j*np.outer(s, e)); G = np.einsum('k,ki,kj->ij', p, U, U.conj()); D = np.kron(np.ones((n, n)), G-G.conj())
    v = rng.normal(size=n*n)+1j*rng.normal(size=n*n); v /= np.linalg.norm(v); old = 2
    for _ in range(400):
        l, Q = np.linalg.eigh(D*np.outer(v, v.conj())); err = .5-l[l > 0].sum(); Q = Q[:, l > 1e-14]
        M = D*(Q@Q.conj().T).T; v = np.linalg.eigh(((M+M.conj().T)/2).conj())[1][:, -1]
        if abs(old-err) < 1e-12: break
        old = err
    A, V = AV(xB); return float(err), float(A/(2*V))
if __name__ == '__main__':
    with Pool(4) as p:
        xs = range(1, 9); L = p.map(L_lp, xs); rows = [dict(x=x, own=AV(x)[0]/AV(x)[1], L=l, least=l/(1+l), reach=q/2) for x, l, q in zip(xs, L, p.map(lam0, [x/2 for x in xs]))]
        asy = np.sqrt(2/(np.pi*8))*np.exp(-8)
        out = {'W6': dict(rows=rows, ratio8=L[-1]/asy, ok=bool(all(r['own'] <= r['L'] and r['least'] <= r['reach'] for r in rows) and abs(L[-1]/asy-1) < .1))}
        r = p.map(joint, [(float(x), s) for x in (1, 2, 3) for s in range(4)]); out['W7'] = dict(rows=r, ok=all(q[0] >= q[1] for q in r))
    for k, v in out.items(): print(k, 'PASS' if v['ok'] else 'FAIL', json.dumps(v, default=float))
    json.dump(out, open(os.path.join(HERE, 'results_two.json'), 'w'), indent=1, default=float)
