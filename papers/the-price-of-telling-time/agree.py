"""What does it cost two people to keep agreeing on the time? Pass rules, committed before the first run.

Two private clocks drift apart at random: the variance of their difference grows by D per unit of
time. One sends the other a flash whenever needed. A flash of mean energy e tells its time with an
error of rms size s, and e s >= c hbar with c = 1.376 (Airy function, known). The difference must
never have a variance above V. Derived by hand beforehand (hbar = D = V = 1):
  a flash when the clocks have drifted by theta, read with the best linear correction:
  power = c / sqrt(theta (1 - theta)), least at theta = 1/2:   P = 2 c hbar D / V^1.5 = 2.752.
  "Wait until half of the allowed variance is drift, then send one flash as uncertain as the
  whole allowance."
Z1 PASS if the least energy times rms time on a grid gives c = 1.376 within 0.5%.
Z2 PASS if a simulation of 200,000 pairs of clocks over 60 flashes, with flashes drawn from the real
   (non-normal) distribution of the best pulse, keeps the variance just before a flash at V within 2%.
Z3 PASS if no other theta (0.05 to 0.95) in the same simulation needs less power, beyond 1%.
Z4 (open) PASS if messages designed around what the reader already knows (normal prior, best
   quantum reading, best pulse found numerically) save less than half of the power.
"""
import json, pathlib
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.linalg import eigh_tridiagonal, eigh
from scipy.optimize import brentq


def airy(n=6000, X=16.):
    h = X / n; x = h * np.arange(1, n); w, v = eigh_tridiagonal(2 / h ** 2 + x, -np.ones(n - 2) / h ** 2, select="i", select_range=(0, 0)); f = v[:, 0]; e = f ** 2 @ x; return float(e * np.sqrt(w[0] - e)), x, f


def flashes(x, f, rng, size):
    """Arrival-time errors of the best pulse, scaled to rms 1, drawn from |Fourier transform|^2."""
    N = 2 ** 17; h = x[1] - x[0]; g = np.abs(np.fft.fftshift(np.fft.fft(np.r_[0, f], N))) ** 2; t = 2 * np.pi * np.fft.fftshift(np.fft.fftfreq(N, h)); g /= g.sum()
    s = np.sqrt(g @ t ** 2); return np.interp(rng.random(size), np.cumsum(g), t) / s


def run(theta, x, f, rng, n=200000, rounds=60, V=1.):
    p = V - theta; s = np.sqrt(1 / (1 / p - 1 / V)); k = V / (V + s * s); d = rng.normal(size=n) * np.sqrt(p); out = []
    for i in range(rounds): d += rng.normal(size=n) * np.sqrt(theta); out.append(d.var()); d -= k * (d + s * flashes(x, f, rng, n))
    return float(np.mean(out[20:])), 1 / (s * theta)


def smart(p, n=64, X=12.):
    """Least mean energy of a pulse that takes a normal prior of variance 1 to an average variance p."""
    x = (np.arange(n) + .5) * X / n; D = x[:, None] - x[None]; G = np.exp(-D ** 2 / 2); dx = X / n
    def solve(mu):
        a = np.exp(-x); a /= np.linalg.norm(a); old = 9e9
        for _ in range(500):
            R = np.outer(a, a) * G; R1 = 1j * np.outer(a, a) * (-D) * G      # average of rho_t and of t rho_t, rho_t = e^{-i x t} rho e^{i x t}
            w, U = np.linalg.eigh(R); K = U.conj().T @ R1 @ U; S = w[:, None] + w[None]; L = U @ np.where(S > 1e-13, 2 * K / np.where(S > 1e-13, S, 1), 0) @ U.conj().T
            # variance for a given reading L is quadratic in the pulse: 1 - 2 Re tr(R1 L) + tr(R L^2)
            M = np.real((L @ L).T * G) - 2 * np.real((1j * (-D) * G) * L.T); M = (M + M.T) / 2; q, v = eigh(mu * M + np.diag(x), subset_by_index=[0, 0]); a = v[:, 0]
            if a.sum() < 0: a = -a
            var = 1 + a @ M @ a; e = a ** 2 @ x
            if abs(mu * var + e - old) < 1e-8: break
            old = mu * var + e
        return float(var), float(e)
    lo, hi = -3, 6
    for _ in range(13):
        m = (lo + hi) / 2; v, e = solve(np.exp(m))
        if v > p: lo = m
        else: hi = m
    return v, e


def main():
    c, x, f = airy(); rng = np.random.default_rng(1); v, p = run(.5, x, f, rng); T = [.05, .1, .2, .3, .4, .45, .5, .55, .6, .7, .8, .9, .95]
    scan = [[t, *(lambda r: (r[0], c * r[1] * r[0] ** 1.5))(run(t, x, f, rng, 100000, 40))] for t in T]; best = [r for r in scan if r[0] == .5][0][2]
    Q = (.95, .9, .8, .7, .6, .5, .4, .3, .2)
    with ProcessPoolExecutor(4) as ex: sm = [[1 - q, *r] for q, r in zip(Q, ex.map(smart, Q))]
    sm = [[t, v_, e, e / (1 - v_)] for t, v_, e in sm]; sp = min(r[3] for r in sm)
    out = dict(Z1=abs(c / 1.376 - 1) < .005, Z2=abs(v - 1) < .02, Z3=all(r[2] >= .99 * best for r in scan), Z4=sp > c)
    pathlib.Path(__file__).with_name("agree.json").write_text(json.dumps(dict(passed={k: bool(q) for k, q in out.items()}, c=c, variance=v, power=c * p, scan=scan, smart=sm)))
    print({k: bool(q) for k, q in out.items()}, c, v, c * p); print(np.round(scan, 4).tolist()); print(np.round(sm, 4).tolist())


if __name__ == "__main__":
    main()
