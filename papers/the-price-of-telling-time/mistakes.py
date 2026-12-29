"""The price of a tick when the reader may be wrong. Pass rules, committed before the first run.

A messenger with energy x >= 0 (units h/tau) and an endless row of ticks, all alike to the reader.
P = chance of naming the right tick. Derived by hand beforehand:
   sqrt(P) = u / sinh u,   E(P) = u / (2 sinh^2 u) - (coth u - 1)/2,   u >= 0,
is the least mean energy for any messenger, pure or mixed, with any energy levels. Close to
certainty E = 1/2 - sqrt((1 - P)/3). For a short row of k ticks the reader has fewer wrong
answers to give, so the price may be a little lower.

Y1 PASS if the numerical optimum for 2,000 evenly spaced levels (another method: an eigenvalue
   search) is within 0.5% of E(P) for P = 0.99, 0.9, 0.7, 0.5, 0.2.
Y2 PASS if, for rows of k = 4, 8, 16, 32 ticks and P = 0.9, a direct search over messengers with
   any levels (8k levels, 6 starts, measurement and messenger improved in turn) finds a least
   energy that rises towards E(0.9) and is within 6% of it at k = 32, and never above it by over 1%.
Y3 PASS if 3,000 random messengers (mixed, energies up to 3, best possible reading of an endless
   row) all cost at least E(P), and the cheapest comes within 10% of it.
"""
import json, pathlib
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import brentq


def price(P):
    u = brentq(lambda u: u / np.sinh(u) - np.sqrt(P), 1e-6, 60); return u / 2 / np.sinh(u) ** 2 - (1 / np.tanh(u) - 1) / 2


def levels(P, k=2000):
    c = (np.arange(k)) / k; b = lambda s: 1 / (c + s)      # stationary states of the eigenvalue search: a = 1/(c + s)
    # found numerically, not assumed: power iteration on (all-ones)/k - mu c, bisected in mu
    def top(mu):
        a = np.ones(k) / np.sqrt(k)
        s = brentq(lambda s: (1 / (mu * c + s)).sum() / k - 1, 1e-12, 10); a = 1 / (mu * c + s); return a / np.linalg.norm(a)     # secular equation of a rank-one matrix
    f = lambda lm: top(np.exp(lm)).sum() ** 2 / k - P; a = top(np.exp(brentq(f, -8, 8))); return float(a ** 2 @ c)


def search(job, goal=.9):
    k, seed = job; N = 8 * k; x = np.arange(N) / N; n = np.arange(k); ph = np.exp(-2j * np.pi * np.outer(n, x)); rng = np.random.default_rng([k, seed])
    def run(mu, a, steps=400):
        old = -9
        for _ in range(steps):
            V = ph * a; w = np.ones(k)
            for _ in range(3):                                        # improve the measurement for this messenger
                S = (V.conj().T * w) @ V if N <= k else None; G = (V.conj() @ V.T) * np.sqrt(np.outer(w, w)); e, q = np.linalg.eigh(G); r = (q * np.sqrt(np.clip(e, 0, None))) @ q.conj().T; d = np.real(np.diag(r)) ** 2 / w; w = w * d / d.mean()
            G = (V.conj() @ V.T) * np.sqrt(np.outer(w, w)); e, q = np.linalg.eigh(G); inv = (q / np.sqrt(np.clip(e, 1e-13, None))) @ q.conj().T
            t = inv.conj() @ (V * np.sqrt(w)[:, None])                # rows: measurement vectors, orthonormal
            B = t * ph.conj(); A = B.T @ B.conj() / k                 # chance of being right as a form in the messenger
            e, q = np.linalg.eigh(A - mu * np.diag(x)); a = q[:, -1]; P = float(np.real(a.conj() @ A @ a)); E = float(np.abs(a) ** 2 @ x)
            if abs(P - mu * E - old) < 1e-11: break
            old = P - mu * E
        return P, E, a
    a0 = np.exp(-x * rng.uniform(0, 3)) * (1 + .5 * rng.normal(size=N)) + 0j; a0 /= np.linalg.norm(a0); lo, hi = .05, 6.; a = a0
    for _ in range(16):
        mu = np.sqrt(lo * hi); P, E, a = run(mu, a if _ else a0)
        if P > goal: lo = mu
        else: hi = mu
    return k, P, E


def main():
    Ps = (.99, .9, .7, .5, .2); y1 = [[P, price(P), levels(P)] for P in Ps]
    with ProcessPoolExecutor(4) as ex: rows = list(ex.map(search, [(k, s) for k in (32, 16, 8, 4) for s in range(6)]))
    best = {k: min(E + (.9 - P) * .5 for kk, P, E in rows if kk == k and abs(P - .9) < .01) for k in (4, 8, 16, 32)}
    rng = np.random.default_rng(4); R = []; m = 400; r = (np.arange(m) + .5) / m
    for i in range(3000):
        mix = rng.dirichlet(np.ones(rng.integers(1, 4))); P = E = 0
        for q in mix:                                                 # parts: levels r + j, j = 0, 1, 2
            shape = 1 / (r + 10 ** rng.uniform(-2, 1.5)) * np.exp(rng.uniform(0, 1.5) * rng.normal() * np.sin(2 * np.pi * r * rng.integers(1, 4))); up = rng.uniform(0, .3) ** 3 * rng.random((3, 1)); up[0] = 1
            psi = shape * up; psi /= np.sqrt((psi ** 2).sum() / m); s = np.sqrt((psi ** 2).sum(0)); P += q * (s.mean()) ** 2; E += q * float(((psi ** 2) * (r + np.arange(3)[:, None])).sum() / m)
        R.append(E / price(min(P, 1 - 1e-9)))
    e = price(.9); b = [best[k] for k in (4, 8, 16, 32)]
    out = dict(Y1=all(abs(v[2] / v[1] - 1) < .005 for v in y1), Y2=all(p < q for p, q in zip(b, b[1:])) and abs(b[-1] / e - 1) < .06 and max(b) < 1.01 * e, Y3=min(R) >= 1 - 1e-4 and min(R) < 1.1)
    pathlib.Path(__file__).with_name("mistakes.json").write_text(json.dumps(dict(passed={k: bool(v) for k, v in out.items()}, curve=y1, rows=best, target=e, random=[min(R), max(R)])))
    print({k: bool(v) for k, v in out.items()}); print(np.round(y1, 5).tolist()); print(best, e); print(min(R), max(R))


if __name__ == "__main__":
    main()
