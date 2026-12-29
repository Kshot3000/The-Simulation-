"""Second routes and the reason C4 failed (written after clock.py ran; not pass/fail tests)."""
import json, pathlib
import numpy as np
from scipy.integrate import quad
from clock import I, Q, law, share

out = {}
count = lambda r: np.sqrt(np.clip(np.linalg.eigvalsh(r), 0, None)).sum() ** 2

# 1. the best history for two moments, built directly: turning rate proportional to g_c
worst = 0
for lc in np.linspace(-25, 5, 13):
    c = np.exp(lc); L = quad(lambda a: 1 / np.sqrt(np.sin(a) ** 2 + c), 0, np.pi / 4, points=[min(np.sqrt(c), .7)], limit=400)[0]
    e = (I(c, np.pi / 2) - c * L) / L
    for trips in (1, 2):
        y = 2 * trips * np.sqrt(L * I(c, np.pi / 2)); worst = max(worst, abs(e / share(y, trips=trips) - 1))
out["best_history_reaches_law"] = float(worst)

# 2. random histories through k moments, with random speeds and rests, averaged directly
rng = np.random.default_rng(3); q = {k: Q(k) for k in range(2, 7)}; low = {}
for _ in range(5000):
    k = int(rng.integers(2, 7)); d = k + int(rng.integers(0, 2)); e = np.eye(d, dtype=complex)
    c = np.abs(rng.normal(size=d)) * (np.arange(d) < k) + 0j; c /= np.linalg.norm(c); pts = [e[0]]
    for i in range(1, k):
        if rng.random() < .6: pts.append(c)
        pts.append(e[i])
    S = np.zeros((d, d), complex); T = V = 0.
    pw, kap = rng.uniform(0, 1), 10 ** rng.uniform(-4, 0)
    for u, v in zip(pts[:-1], pts[1:]):
        s = np.vdot(u, v); v = v * (s.conj() / abs(s) if abs(s) > 1e-12 else 1); a = np.arccos(min(1, abs(s))); m = 400
        if a < 1e-9: continue
        t = (np.arange(m) + .5) / m * a; p = (np.sin(a - t)[:, None] * u + np.sin(t)[:, None] * v) / np.sin(a)
        rate = (np.clip(1 - abs(p @ c.conj()) ** 2, 0, 1) + kap) ** pw; dt = a / m / rate
        S += (p.T * dt) @ p.conj(); T += dt.sum(); V += (rate ** 2 * dt).sum()
    R = T * 10 ** rng.uniform(-2, 3); S += R * np.outer(c, c.conj()); T += R; y = np.sqrt(V * T)
    D = (q[k] / y) ** 2; b = max(1 + 2 * np.sqrt(D * (1 - D)) if D <= .5 else max(2, D), law(y))
    low[k] = min(low.get(k, 9e9), float((count(S / T) - 1) / (b - 1)))
out["random_histories_lowest"] = low

# 3. one fixed law on a finite clock: residual |H Psi| for a smooth loop and for the best loop
def fixed(al):
    N = len(al); psi = np.stack([np.cos(al), np.sin(al)], 1).astype(complex); K = np.fft.fftfreq(N, 1 / N) * 2 * np.pi
    chi = -np.fft.ifft(K[:, None] * np.fft.fft(psi, axis=0), axis=0); im = (psi.conj() * chi).sum(1).imag      # a Hermitian drive cannot supply this part
    b = (psi.conj() * chi).sum(1).real; VP = chi - 1j * im[:, None] * psi                                         # V Psi for the Hermitian drive
    sd = lambda X: np.sqrt((abs(X) ** 2).sum() / N - ((psi.conj() * X).sum().real / N) ** 2)
    return [float(np.sqrt((im ** 2).sum() / N) / sd(chi)), float(sd(chi)), float(sd(VP)), float(count(psi.T @ psi.conj() / N))]
c = np.exp(-12); a = np.linspace(-np.pi / 4, np.pi / 4, 400001); s = np.r_[0, np.cumsum(np.diff(a) / np.sqrt(np.sin((a[1:] + a[:-1]) / 2) ** 2 + c))]
for N in (256, 1024, 4096, 16384):
    t = np.arange(N) / N; best = np.interp(np.where(t < .5, 2 * t, 2 - 2 * t) * s[-1], s, a)
    f = np.sin(2 * np.pi * t); smooth = np.pi / 4 * np.sinh(3 * f) / np.sinh(3)
    r1, r2 = fixed(best), fixed(smooth); out.setdefault("fixed", {})[N] = dict(best=r1, best_law=law(r1[1], trips=2), smooth=r2, smooth_law=law(r2[1], trips=2)); print(N, out["fixed"][N])
S = np.linspace(0, np.pi, 100001); S = (S[1:] + S[:-1]) / 2
out["chain_constant"] = float(2 * np.sqrt(np.pi / 2 + np.cos(S)).mean() * np.sqrt(np.pi / 2)); out["floor_constant"] = 2 * np.sqrt(2)
x = 1.602176634e-19 / 1.054571817e-34; out["one_eV_one_second_units"] = float(np.log2(law(x)))
print(json.dumps({k: v for k, v in out.items() if k != "fixed"}, indent=1)); pathlib.Path(__file__).with_name("clock_check.json").write_text(json.dumps(out))
