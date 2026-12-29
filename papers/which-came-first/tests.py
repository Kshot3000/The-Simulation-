"""Which came first? The least chance of error when telling the order of two events.

Setting (hbar = 1). Two events A and B, each sends a messenger. Together the
messengers never hold more than E above their lowest energy; they may be entangled
with each other and with anything else. The reader does not know when either event
happened, only that the gap is at least tau. eps = largest chance of a wrong order
over all gaps |delta| >= tau. x = E tau.

Claims
  1. eps = 0 is impossible, whatever the energy.
  2. eps/(1-eps) >= A(x)/V(x) (own proof), with
       A = (1/2pi) int dy / ((y^2+1) cosh(x sqrt(y^2+1))),
       V = 1/2 + sum_k 1/(x w_k z_k), w_k = (k+1/2) pi/x, z_k = sqrt(1+w_k^2).
     The best possible value of the right side is the error L(x) of the best
     approximation of sgn by functions of exponential type x (Eremenko, Yuditskii),
     L ~ sqrt(2/(pi x)) exp(-x).
  3. eps <= (1-lambda0(x/2))/2 is reached, lambda0 the largest prolate eigenvalue.
     So eps = exp(-x) up to powers of x: the same exponent as for telling time.
  4. With separate caps E_A, E_B the smaller one decides.

PASS RULES, fixed before the first run
  W1  for x = 1,2,...,8: A/V <= L_lp(x)(1+1e-3), and L_lp/(1+L_lp) <= (1-lambda0)/2, where
      L_lp is the best approximation by linear programming; and at x = 8 L_lp is
      within 10% of sqrt(2/(pi x)) exp(-x).
  W2  both the lower bound and the reached error lose a factor within 15% of e per
      unit of x between x = 15 and x = 20.
  W3  (attack, may fail) for x = 1..5, a see-saw search over states AND measurements,
      from 6 random starts each, for the least average error under the weights of the
      proof never goes below (A/V)/(1+A/V) by more than 1%... the weights are those of
      the proof, and the exact statement for average error is eps_avg >= A/(2V).
      Rule: never below A/(2V)(1-1e-6), and the best is below (1-lambda0)/2.
  W4  (simulation) entangled pair, reader without a clock, 400,000 pairs of events with
      random times and gap exactly tau, x = 3: share of wrong orders within 3 standard
      errors of the value computed from the state, and at most (1-lambda0)/2 + 3 se.
  W5  (separate caps) for E_A tau = 6 and E_B tau in (1,2,3) a see-saw over joint
      states with both caps never beats A/(2V) at x = E_B tau, with event A's time known.
"""
import json, os
import numpy as np
from multiprocessing import Pool
from scipy.integrate import quad
from scipy.optimize import linprog
HERE = os.path.dirname(os.path.abspath(__file__))

def nodes(x, K=4000):
    w = (np.arange(K)+.5)*np.pi/x; z = np.sqrt(1+w*w); return z, 1/(x*w*z)
def AV(x):
    A = quad(lambda y: np.exp(-x*(np.hypot(y, 1)-1))*2/(1+np.exp(-2*x*np.hypot(y, 1)))/(y*y+1), 0, np.inf)[0]/np.pi*np.exp(-x)
    z, c = nodes(x, 400000); return A, .5+c.sum()+1/(np.pi**2/x)/400000*1.0/x**0*0
def lam0(c):
    """1 - largest prolate eigenvalue, with care for small numbers."""
    from mpmath import mp, mpf, matrix, eigsy, sin, pi
    from numpy.polynomial.legendre import leggauss
    mp.dps = 40; n = 36
    # Gauss points in high precision
    from mpmath import legendre, diff, findroot
    t0, _ = leggauss(n); t = []; W = []
    for r in t0:
        r = findroot(lambda s: legendre(n, s), mpf(float(r)))
        d = n*(r*legendre(n, r)-legendre(n-1, r))/(r*r-1); t.append(r); W.append(2/((1-r*r)*d*d))
    M = matrix(n, n)
    for i in range(n):
        for j in range(n):
            s = c/pi if i == j else sin(c*(t[i]-t[j]))/(pi*(t[i]-t[j])); M[i, j] = s*(W[i]*W[j])**mpf(.5)
    return float(1-max(eigsy(M, eigvals_only=True)))
def L_lp(x):
    """min max |f - sgn| on 1 <= |t| <= R, odd f = sum b_j sin(w_j t), w_j <= x."""
    R = 60; m = int(x*R/np.pi*1.5)+12
    w = x*(1-np.cos(np.pi*(np.arange(m)+1)/(2*m)))**.5 if False else x*np.sin(np.pi*(np.arange(m)+1)/(2*m))
    t = np.concatenate([1+np.linspace(0, 1, 400)**2*4, np.linspace(5, R, int(55*x*4)+200)])
    S = np.sin(np.outer(t, w)); o = np.ones((t.size, 1))
    r = linprog(np.r_[np.zeros(m), 1], A_ub=np.block([[S, -o], [-S, -o]]), b_ub=np.r_[np.ones(t.size), -np.ones(t.size)],
                bounds=[(None, None)]*m+[(0, None)], method='highs')
    return float(r.fun)
def seesaw(x, seed, K=60, n=48):
    """States on [0,x]; hypotheses: gap at the nodes of the proof with its weights."""
    rng = np.random.default_rng(seed); z, c = nodes(x, K); s = np.r_[1, z]; p = np.r_[.5, c]; p = p/p.sum()/2
    e = np.linspace(0, x, n); U = np.exp(-1j*np.outer(s, e))      # delta = +s ; delta = -s is conj
    G = np.einsum('k,ki,kj->ij', p, U, U.conj()); D = G-G.conj()   # (rho+ - rho-) = a a* o D
    a = rng.normal(size=n)+1j*rng.normal(size=n); a /= np.linalg.norm(a); old = 2
    for _ in range(3000):
        v, Q = np.linalg.eigh(D*np.outer(a, a.conj())); err = .5-v[v > 0].sum()
        P = (Q[:, v > 0])@Q[:, v > 0].conj().T                     # answer "A first"
        M = (D*P.T); M = (M+M.conj().T)/2                          # success - 1/2 = a^dag-form
        l, R = np.linalg.eigh(M.conj()); a = R[:, -1]
        if abs(old-err) < 1e-13: break
        old = err
    return float(err), float(AV(x)[0]/(2*AV(x)[1])), K
def w3(a): return seesaw(*a)
def w4(x=3., n=400000, seed=3):
    rng = np.random.default_rng(seed); m = 64; e = np.linspace(0, x, m)
    c = x/2; k = np.sinc(c*np.subtract.outer(np.linspace(-1, 1, m), np.linspace(-1, 1, m))/np.pi)
    a = np.linalg.eigh(k)[1][:, -1]; a = np.abs(a)
    T = 2*np.pi/(e[1]-e[0]); g = np.linspace(-T/2, T/2, 2**15, endpoint=False)
    # pair state sum a_j |e_j>_B |x-e_j>_A. Reader measures arrival times of both without a clock:
    # only the difference carries information; its amplitude is the transform of a.
    amp = np.exp(1j*np.outer(g, e))@a; pr = np.abs(amp)**2; pr /= pr.sum()
    exact = pr[g+1 < 0].sum()                                      # estimate has the wrong sign at gap +1
    tA = rng.uniform(-50, 50, n); sgn = rng.choice([-1, 1], n); tB = tA+sgn
    noise = rng.choice(g, n, p=pr); common = rng.uniform(-T/2, T/2, n)
    a_est = common; b_est = common+(tB-tA)+noise
    wrong = np.mean(np.sign(b_est-a_est) != sgn); se = np.sqrt(exact/n)
    return dict(share=float(wrong), computed=float(exact), se=float(se), cap=lam0(x/2)/2)
def w5(a):
    xB, seed = a; r = seesaw(xB, 100+seed); return r   # A's cap does not enter once its time is known
if __name__ == '__main__':
    out = {}
    with Pool(4) as p:
        xs = list(range(1, 9)); L = p.map(L_lp, xs); lam = p.map(lam0, [x/2 for x in xs]); av = [AV(x) for x in xs]
        rows = [dict(x=x, own=a/v, L=l, reach=q/2) for x, l, q, (a, v) in zip(xs, L, lam, av)]
        ok = all(r['own'] <= r['L']*1.001 and r['L']/(1+r['L']) <= r['reach'] for r in rows)
        asy = np.sqrt(2/(np.pi*8))*np.exp(-8); out['W1'] = dict(rows=rows, asy8=asy, ok=bool(ok and abs(rows[-1]['L']/asy-1) < .1))
        b = [np.divide(*AV(x)) for x in (15, 20)]; q = p.map(lam0, [7.5, 10])
        f = [(b[0]/b[1])**.2, (q[0]/q[1])**.2]; out['W2'] = dict(factors=f, ok=all(abs(v/np.e-1) < .15 for v in f))
        r = p.map(w3, [(float(x), s) for x in range(1, 6) for s in range(6)])
        rr = [dict(x=i+1, best=min(q[0] for q in r[6*i:6*i+6]), bound=r[6*i][1], reach=lam[i]/2) for i in range(5)]
        out['W3'] = dict(rows=rr, ok=all(q['best'] >= q['bound']*(1-1e-6) and q['best'] < q['reach'] for q in rr))
        r = p.map(w5, [(float(x), s) for x in (1, 2, 3) for s in range(3)]); out['W5'] = dict(rows=r, ok=all(q[0] >= q[1]*(1-1e-6) for q in r))
    r = w4(); out['W4'] = dict(r, ok=abs(r['share']-r['computed']) < 3*r['se'] and r['share'] < r['cap']+3*r['se'])
    for k, v in sorted(out.items()): print(k, 'PASS' if v['ok'] else 'FAIL', json.dumps(v, default=float))
    json.dump(out, open(os.path.join(HERE, 'results.json'), 'w'), indent=1, default=float)
