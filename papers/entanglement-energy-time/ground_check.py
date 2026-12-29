"""Second route for Theorem 6 (uneven readings) by direct averaging; not a pass/fail test.

2^E >= 1 + 2 sqrt(e(1-e)), e = (hbar p / 2s)^2, where p is the smaller of the two chances per
unit time of reading two distinct moments. Histories are random, die away at both ends, and
half of them use only energies above a ground level."""
import json, pathlib
import numpy as np

M = 512; t = np.linspace(-1, 1, M, endpoint=False) * 12; dt = t[1] - t[0]; w = np.fft.fftfreq(M, dt) * 2 * np.pi


def ratio(psi):
    psi = psi / np.sqrt((abs(psi) ** 2).sum() * dt); f = np.fft.fft(psi, axis=1); q = (abs(f) ** 2).sum(0); q /= q.sum()
    s = np.sqrt((q * w ** 2).sum() - (q * w).sum() ** 2); E2 = np.sqrt(np.clip(np.linalg.eigvalsh(psi @ psi.conj().T * dt), 0, None)).sum() ** 2
    n = np.sqrt((abs(psi) ** 2).sum(0)); G = abs(psi.conj().T @ psi) / np.maximum(np.outer(n, n), 1e-9); p = np.minimum.outer(n ** 2, n ** 2)
    p = np.where(G < .02, p, 0).max()                     # best pair of (nearly) distinct moments
    if p <= 0: return np.inf, 0.
    e = min((p / (2 * s)) ** 2, .5); return (E2 - 1) / (2 * np.sqrt(e * (1 - e))), p / s


rng = np.random.default_rng(5); low = np.inf; used = 0
for i in range(6000):
    env = np.exp(-(t / rng.uniform(1, 4)) ** 2); d = int(rng.integers(2, 4)); psi = np.zeros((d, M), complex)
    for a in range(d):
        for _ in range(rng.integers(1, 4)):
            psi[a] += rng.normal() * np.exp(-((t - rng.normal()) / rng.uniform(.2, 3)) ** 2 + 1j * rng.normal() * rng.choice([0, 1.]) * t) * (t if rng.random() < .5 else 1)
    psi *= 10 ** rng.uniform(-2, 0, (d, 1)); psi *= env
    if i % 2: f = np.fft.fft(psi, axis=1); f[:, w > 0] = 0; psi = np.fft.ifft(f, axis=1)
    r, _ = ratio(psi); used += np.isfinite(r); low = min(low, r)
out = dict(histories=int(used), lowest_ratio=float(low)); print(out)
pathlib.Path(__file__).with_name("ground_check.json").write_text(json.dumps(out))
