"""Several observers in one closed universe: who can tell what time it is?
Pass rules, committed before the first run.

Model: as in papers/an-observers-time (Harlow, Usatyuk and Zhao, arXiv 2501.02359), but the
record that is copied into the surroundings belongs to several observers. Split them into a
group G (record i, weights p_i) and everyone else R (record j, weights q_j). A moment m becomes
    x_m = sum_ij sqrt(p_i q_j) w_ijm |i>|j>,   w real, independent, mean 0, variance 1.
G may measure only its own side. A = M x (best chance of naming the moment), M moments.

Derived by hand beforehand (long history, not exponentially long):
  even records:   A(G alone) -> (1 + sqrt(d_G/d_R))^2.  Much below half the total: 1.
                  Much above half: d_G/d_R. Two equal observers: 4 each, however large.
  uneven records, d_G >> d_R:   A(G alone) -> 2^E(G) x max q = 2^(E(G) - Smin(R)).
  talking (any local measurements plus classical messages): A <= d_G d_R x mean(top product
                  overlap) -> (sqrt d_G + sqrt d_R)^2. Together with a joint measurement: d_G d_R.
  two moments, even, d_G << d_R:   A = 1 + (4 sqrt2 / 3 pi) sqrt(d_G/d_R).

Every count is bracketed: a valid measurement (low) and a valid ceiling (high).
M1 PASS if low and high are both within 10% of the formula for (d_G, d_R) = (64,256), (128,128),
   (256,64), M = 4096.
M2 PASS if two moments with d_G = 32, d_R = 512 give A - 1 within 5% of the formula (200 draws).
M3 PASS if low and high are both within 10% of 2^E(G) max q for d_G = 512, d_R = 8, M = 8192, and
   (G, R) = (linear, linear), (thermal, linear), (linear, thermal), (thermal, thermal), thermal
   scales 96 and 1.6.
M4 PASS if, for two even observers of 16 records each and M = 4096, a simple one-way message
   lets them name at least 3 times as many moments as either alone (low of talk over high of
   alone), and still under a quarter of the joint count.
M5 PASS if, for five equal observers of 4 records each and M = 4096, groups of 1, 2, 3 and 4 have
   low and high within 15% of the formula.
"""
import json, pathlib, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np


def rec(kind, d, s=None):
    a = np.arange(1, d + 1); p = dict(even=np.ones(d), linear=a * 1., thermal=np.exp(-a / (s or 1)))[kind]; return p / p.sum()


def alone(x, p):
    """x: M x d_G x d_R, each of unit length. Returns (low, high) for a measurement on G only."""
    M, d, _ = x.shape; k = np.sqrt(p) / np.sqrt(p).sum(); y = x / np.sqrt(k)[None, :, None].astype(x.dtype)   # test operator K = c diag(k)
    if d <= y.shape[2]: w, v = np.linalg.eigh(y @ y.transpose(0, 2, 1)); top = v[:, :, -1]
    else:
        w, v = np.linalg.eigh(y.transpose(0, 2, 1) @ y); top = np.einsum('mij,mj->mi', y, v[:, :, -1]) / np.sqrt(w[:, -1:])
    # ceiling: K = c k + sum of the parts of each state above c k. Valid for any c.
    high = np.inf
    for c in np.linspace(w[:, -1].min() * .8, w[:, -1].max(), 60):
        ex = np.clip(w - c, 0, None); m = ex.max(1) > 0; tr = 0.
        if m.any():
            if d <= y.shape[2]: vec = v[m]
            else: vec = np.einsum('mij,mjb->mib', y[m], v[m]) / np.sqrt(np.clip(w[m], 1e-300, None))[:, None, :]
            tr = np.einsum('i,mib,mb->', k, vec ** 2, ex[m])
        high = min(high, c + tr)
    # measurement: along K^-1/2 top, made complete
    z = top / np.sqrt(k); S = z.T @ z; e, u = np.linalg.eigh(S); t = z @ (u / np.sqrt(e)) @ u.T
    low = (np.einsum('mi,mij->mj', t, x) ** 2).sum()
    return float(low), float(high)


def draw(rng, M, p, q):
    x = np.sqrt(p)[:, None] * np.sqrt(q) * rng.normal(size=(M, len(p), len(q))); return x / np.sqrt((x ** 2).sum((1, 2)))[:, None, None]


def job(a):
    name, arg = a; rng = np.random.default_rng([len(name), sum(map(ord, str(arg)))])
    if name == "M1":
        g, r = arg; f = (1 + np.sqrt(g / r)) ** 2; return name, arg, f, *alone(draw(rng, 4096, rec("even", g), rec("even", r)), rec("even", g))
    if name == "M2":
        v = []
        for _ in range(200):
            x = draw(rng, 2, rec("even", 32), rec("even", 512)); r = x @ x.transpose(0, 2, 1); v.append(np.abs(np.linalg.eigvalsh(r[0] - r[1])).sum() / 2)
        return name, arg, 4 * np.sqrt(2) / 3 / np.pi / 4, float(np.mean(v)), float(np.mean(v))
    if name == "M3":
        p, q = rec(arg[0], 512, 96), rec(arg[1], 8, 1.6); return name, arg, np.sqrt(p).sum() ** 2 * q.max(), *alone(draw(rng, 8192, p, q), p)
    if name == "M4":
        e = rec("even", 16); x = draw(rng, 4096, e, e); lo, hi = alone(x, e); talk = 0.
        for i in range(16):   # first observer reads its record, tells the second, who then guesses
            y = x[:, i, :]; w, v = np.linalg.eigh(y.T @ y); g = np.ones(4096)
            for _ in range(60):
                w, v = np.linalg.eigh((y * g[:, None]).T @ y); h = ((y @ v) ** 2 / np.sqrt(w)).sum(1); val = (g * h ** 2).sum(); g *= h ** 2; g /= g.mean()
            talk += val
        ceil = 256 * float((np.linalg.svd(x, compute_uv=False)[:, 0] ** 2).mean())
        z = x.reshape(4096, 256); w, v = np.linalg.eigh(z.T @ z); joint = float((((z @ v) ** 2 / np.sqrt(w)).sum(1) ** 2).sum())
        return name, arg, 4., lo, hi, float(talk), ceil, joint
    if name == "M5":
        g = 4 ** arg; r = 4 ** (5 - arg); return name, arg, (1 + np.sqrt(g / r)) ** 2, *alone(draw(rng, 4096, rec("even", g), rec("even", r)), rec("even", g))


def main():
    jobs = [("M1", x) for x in ((64, 256), (128, 128), (256, 64))] + [("M2", 0)] + [("M3", (a, b)) for a in ("linear", "thermal") for b in ("linear", "thermal")] + [("M4", 0)] + [("M5", n) for n in (1, 2, 3, 4)]
    with ProcessPoolExecutor(4) as ex: rows = list(ex.map(job, jobs))
    ok = lambda n, t: all(abs(v / r[2] - 1) <= t for r in rows if r[0] == n for v in r[3:5])
    m4 = [r for r in rows if r[0] == "M4"][0]
    out = dict(M1=ok("M1", .1), M2=ok("M2", .05), M3=ok("M3", .1), M4=m4[5] >= 3 * m4[4] and m4[5] < m4[7] / 4, M5=ok("M5", .15))
    pathlib.Path(__file__).with_name("results.json").write_text(json.dumps(dict(passed={k: bool(v) for k, v in out.items()}, rows=rows), default=lambda o: o.item()))
    print({k: bool(v) for k, v in out.items()})
    for r in rows: print(r[0], r[1], [round(float(v), 4) for v in r[2:]])


if __name__ == "__main__":
    main()
