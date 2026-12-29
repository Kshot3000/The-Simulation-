"""Clocks that disturb what they time. Pass rules, committed before the first run.

An interacting clock can put the system through any history |psi_1>, ..., |psi_M>:
it may push, pause or scramble the system differently at each reading. E is the
logarithmic negativity between the system and everything else.

Derived by hand beforehand:
  Ceiling for any clock at all: A <= sqrt(M 2^E). (Steady clocks obey A <= 2^E.)
  Exact price of k perfectly distinct moments among M equally likely readings:
      2^E >= [ (k-1)/sqrt(M) + sqrt(1 - (k-1)/M) ]^2, reached by a clock that waits.
  So for fixed k the price falls toward zero as M grows, and is never zero.

I1 PASS if a numerical search over histories (60 random k <= 6, M <= 60, 4 starts
   each, mixed states allowed) never gets below the price by more than 1e-6 and
   always gets within 1e-3 of it.
I2 PASS if 2^E <= A <= sqrt(M 2^E) in all 200 universes of I3 (to 1e-4).
Not known beforehand:
I3 PASS if the steady law A = 2^E still holds within 5% in at least 90% of 200
   universes whose clock gives the system a random kick at every reading
   (2 to 5 levels, 12 readings, kick strength 0.01 to 3, spread evenly in log).
"""
import json, pathlib, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize


def price(k, M):
    return ((k - 1) / np.sqrt(M) + np.sqrt(1 - (k - 1) / M)) ** 2


def search(seed):
    rng = np.random.default_rng([7, seed])
    k = int(rng.integers(2, 7)); M = int(rng.integers(k, 61)); d = k + 1; best = np.inf
    base = np.diag([1.] * k + [0.]) / M
    def cost(v):
        B = v.reshape(d, 2 * d); s = B @ B.T; n = np.trace(s)
        w, U = np.linalg.eigh(base + (1 - k / M) * s / n)
        r = np.sqrt(np.maximum(w, 0) + 1e-13)
        G = (U / (2 * r)) @ U.T * (1 - k / M)                   # d Tr sqrt / d(s/n)
        g = 2 * (G - np.trace(G @ s) / n * np.eye(d)) @ B / n
        return r.sum(), g.ravel()
    for _ in range(4):                                          # real states suffice: phases only rotate the basis
        r = minimize(cost, rng.normal(size=2 * d * d), jac=True, method="L-BFGS-B", options=dict(maxiter=3000, ftol=1e-15, gtol=1e-10))
        B = r.x.reshape(d, 2 * d); s = B @ B.T; s /= np.trace(s)
        best = min(best, np.sqrt(np.maximum(np.linalg.eigvalsh(base + (1 - k / M) * s), 0)).sum() ** 2)
    return k, M, float(best), float(price(k, M))


def kicked(seed):
    from tests import best_guess
    rng = np.random.default_rng([8, seed]); d, M = int(rng.integers(2, 6)), 12
    E, g = rng.choice(M, d, replace=False), 10 ** rng.uniform(-2, np.log10(3))
    v = np.sqrt(rng.dirichlet(np.ones(d))) * np.exp(2j * np.pi * rng.random(d)); S = []
    for _ in range(M):
        S.append(v); X = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)); X = (X + X.conj().T) / np.sqrt(8 * d)
        v = expm(-1j * g * X) @ (np.exp(-2j * np.pi * E / M) * v); v /= np.linalg.norm(v)
    S = [np.outer(a, a.conj()) for a in S]
    two = np.sqrt(np.maximum(np.linalg.eigvalsh(sum(S) / M), 0)).sum() ** 2
    return float(g), float(two), float(M * best_guess(S)), d


def main():
    with ProcessPoolExecutor() as ex:
        a, b = list(ex.map(search, range(60))), list(ex.map(kicked, range(200)))
    A = np.array(a); B = np.array(b); r = B[:, 2] / B[:, 1]
    res = dict(I1=dict(lowest_minus_price=float((A[:, 2] - A[:, 3]).min()), worst_gap=float((A[:, 2] - A[:, 3]).max())),
               I2=dict(min_ratio=float(r.min()), max_vs_ceiling=float((B[:, 2] / np.sqrt(12 * B[:, 1])).max())),
               I3=dict(share=float(np.mean(abs(r - 1) <= .05)), median=float(np.median(r)), max=float(r.max()),
                       by_kick={n: float(np.mean(abs(r[m] - 1) <= .05)) for n, m in
                                (("under 0.1", B[:, 0] < .1), ("0.1 to 1", (B[:, 0] >= .1) & (B[:, 0] < 1)), ("over 1", B[:, 0] >= 1))}))
    res["I1"]["passed"] = res["I1"]["lowest_minus_price"] > -1e-6 and res["I1"]["worst_gap"] < 1e-3
    res["I2"]["passed"] = res["I2"]["min_ratio"] > 1 - 1e-4 and res["I2"]["max_vs_ceiling"] < 1 + 1e-4
    res["I3"]["passed"] = res["I3"]["share"] >= .9
    print(json.dumps(res, indent=1)); res["rows"] = b
    pathlib.Path(__file__).with_name("interacting.json").write_text(json.dumps(res))


if __name__ == "__main__":
    main()
