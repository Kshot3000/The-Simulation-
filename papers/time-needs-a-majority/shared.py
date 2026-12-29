"""Shared records: what does a copy that someone else holds do to time?
Pass rules, committed before the first run.

Model as in tests.py, but part of the record is shared: entry c (weight r_c) is held by the group G
AND by someone outside it. The rest of the group's record is private (d_a), and so is the
outsiders' (d_b). A moment is  sum_cab sqrt(r_c p_a q_b) w_cabm |c,a>_G |c,b>_R.
G alone sees no interference between different c. Derived by hand beforehand:

  fully shared (d_a = d_b = 1): A(G alone) = g(M) = mean of the largest of M squared normal
      numbers, <= 2 ln M + 2. It depends on the length of the history only, not on the record.
  partly shared: the shared part drops out. A(G alone) is what the private parts alone give.
  every holder taking part, by talking only: a fully shared record gives the full joint count.
  one faint outside copy, whose states overlap by s:  s 2^E <= A <= s 2^E + (1 - s) g(M).

L1 PASS if for a fully shared record of 1024 entries (even, linear, thermal scale 192) and M = 1024
   the exact best count is within 5% of g(M), and for even also at 64 and 256 entries.
L2 PASS if with d_a = d_b = 32 and M = 2048 the low and the high value each differ by under 5%
   between no shared part and a shared part of 16 entries.
L3 PASS if for two holders of a shared record (64 even entries, M = 1024) the talking protocol
   (one measures in the Fourier basis and says the result) gives the joint count to 1 part in 10^6.
L4 PASS if for one faint outside copy (64 even entries, M = 1024, s = 0.5, 0.1, 0.02) the low value is
   at least 0.95 s d and the high value at most 1.05 (s d + (1 - s) g(M)).
"""
import json, pathlib
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy import integrate, stats
from tests import alone, draw, rec


def g(M): return integrate.quad(lambda t: -np.expm1(M * np.log1p(-stats.chi2.sf(t, 1))), 0, 4 * np.log(M) + 60, limit=400)[0]


def pgm(z):
    """'Pretty good' measurement for pure real states in the rows of z: vectors t_m with sum |t><t| = 1."""
    e, u = np.linalg.eigh(z.T @ z); return z @ (u / np.sqrt(e)) @ u.T


def bracket(rho, steps=60):
    """Best count for states rho[m]: a valid measurement (low) and a valid ceiling (high)."""
    M, d, _ = rho.shape; P = np.repeat(np.eye(d)[None] / M, M, 0); low, high = 0, np.inf
    for i in range(steps):
        R = rho @ P @ rho; w, v = np.linalg.eigh(R.sum(0)); h = (v / np.sqrt(w)) @ v.T; P = h @ R @ h
        rp = rho @ P; low = max(low, np.einsum('mii->', rp))
    K = rp.sum(0); K = (K + K.T) / 2; w, v = np.linalg.eigh(K); kh = (v / np.sqrt(w)) @ v.T; ev = np.linalg.eigvalsh(kh @ rho @ kh)
    w0, V = np.linalg.eigh(kh @ rho @ kh); kk = (v * np.sqrt(w)) @ v.T
    for c in np.linspace(.8, ev.max(), 80):    # K' = c K + the parts of each state above c K
        ex = np.clip(w0 - c, 0, None); high = min(high, c * np.trace(K) + np.einsum('mib,mb,mib->', kk @ V, ex, kk @ V))
    return float(low), float(high)


def job(a):
    name, arg = a; rng = np.random.default_rng([5, *map(ord, name + str(arg))])
    if name == "L1":
        kind, d = arg; r = rec(kind, d, 192); v = []
        for _ in range(8): x = r * rng.normal(size=(1024, d)) ** 2; x /= x.sum(1, keepdims=True); v.append(x.max(0).sum())
        return name, arg, g(1024), float(np.mean(v)), float(np.mean(v))
    if name == "L2":
        M = 2048; e = rec("even", 32); x = rng.normal(size=(M, arg, 32, 32)); x /= np.sqrt((x ** 2).sum((1, 2, 3)))[:, None, None, None]
        t = [alone(x[:, c], e) for c in range(arg)]; return name, arg, 4., sum(v[0] for v in t), sum(v[1] for v in t)
    if name == "L3":
        d, M = 64, 1024; x = rng.normal(size=(M, d)); x /= np.linalg.norm(x, axis=1)[:, None]; t = pgm(x); joint = float(((t * x).sum(1) ** 2).sum()); talk = 0.
        F = np.exp(2j * np.pi * np.outer(np.arange(d), np.arange(d)) / d) / np.sqrt(d)
        for k in range(d):   # first holder finds k; the second undoes the phase and measures
            y = x * F[k].conj(); y = y * np.exp(2j * np.pi * k * np.arange(d) / d); talk += (np.abs((t * y).sum(1)) ** 2).sum()
        return name, arg, joint, float(talk), float(talk)
    if name == "L4":
        x = rng.normal(size=(1024, 64)); x /= np.linalg.norm(x, axis=1)[:, None]; r = arg * x[:, :, None] * x[:, None, :]; i = np.arange(64); r[:, i, i] += (1 - arg) * x ** 2
        return name, arg, arg * 64, *bracket(r), arg * 64 + (1 - arg) * g(1024)


def main():
    jobs = [("L1", x) for x in (("even", 64), ("even", 256), ("even", 1024), ("linear", 1024), ("thermal", 1024))] + [("L2", 1), ("L2", 16), ("L3", 0)] + [("L4", s) for s in (.5, .1, .02)]
    with ProcessPoolExecutor(2) as ex: rows = list(ex.map(job, jobs))
    R = lambda n: [r for r in rows if r[0] == n]; a, b = R("L2"); t = R("L3")[0]
    out = dict(L1=all(abs(r[3] / r[2] - 1) <= .05 for r in R("L1")), L2=all(abs(b[i] / a[i] - 1) < .05 for i in (3, 4)), L3=abs(t[3] / t[2] - 1) < 1e-6, L4=all(r[3] >= .95 * r[2] and r[4] <= 1.05 * r[5] for r in R("L4")))
    pathlib.Path(__file__).with_name("shared.json").write_text(json.dumps(dict(passed={k: bool(v) for k, v in out.items()}, rows=rows), default=lambda o: o.item()))
    print({k: bool(v) for k, v in out.items()}, "g(8e60) at most", 2 * np.log(8e60) + 2)
    for r in rows: print(r[0], r[1], [round(float(v), 4) for v in r[2:]])


if __name__ == "__main__":
    main()
