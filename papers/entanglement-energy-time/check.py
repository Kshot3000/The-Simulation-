"""Checks of the proof (written after tests.py ran; not pass/fail tests).

General form, two moments an angle theta apart (theta = pi/2: perfectly distinct):
    2^E >= 1 + 2 sqrt(d(1-d)),  d = (theta - sin theta) / (2x),  x = dE T / hbar >= theta
"""
import json, pathlib
import numpy as np
from scipy.linalg import expm

F = lambda a: a / 2 - np.sin(2 * a) / 4                     # integral of sin^2 from 0 to a
law = lambda d: 1 + 2 * np.sqrt(d * (1 - d))
dd = lambda th, x: (th - np.sin(th)) / (2 * x)
count = lambda r: np.sqrt(np.clip(np.linalg.eigvalsh(r), 0, None)).sum() ** 2
out = {}

# 1. the path that rests half way, by direct averaging
worst = 0
for th in (.3, 1., np.pi / 2):
    for x in (th, 2., 3., 5., 40., 300.):
        n = 20000; a = -th / 2 + (np.arange(n) + .5) * th / n
        p = np.stack([np.cos(a), np.sin(a)]); r = p @ p.T / n * th / x + (1 - th / x) * np.diag([1, 0])
        worst = max(worst, abs(count(r) - law(dd(th, x))))
out["rest_half_way_minus_formula"] = float(worst)

# 2. the inequality inside the proof, on a grid of angles a1, a2 to the centre and lengths L
gap = np.inf
for th in np.linspace(.1, np.pi / 2, 15):
    g = np.linspace(0, np.pi / 2, 91); a1, a2 = np.meshgrid(g, g); ok = a1 + a2 >= th - 1e-12
    for L in np.linspace(th, np.pi, 20):
        h = np.maximum(0, (a1 + a2 - L) / 2)
        reach = ok & (abs(a1 - a2) <= L)
        gap = min(gap, (F(a1) + F(a2) - 2 * F(h) - 2 * F(th / 2))[reach].min())
out["proof_step_smallest_gap"] = float(gap)

# 3. thousands of randomly driven systems, any two moments along the way
rng = np.random.default_rng(1); lows = []
for _ in range(3000):
    D = rng.integers(2, 6); K = rng.integers(1, 5); v = rng.normal(size=D) + 1j * rng.normal(size=D); v /= np.linalg.norm(v)
    ps, sp = [], []
    for _ in range(K):
        H = rng.normal(size=(D, D)) + 1j * rng.normal(size=(D, D)); H = (H + H.conj().T) * rng.choice([.05, .3, 1.]) / 2
        U = expm(-1j * H * .01)
        for _ in range(rng.integers(20, 120)):
            Hv = H @ v; sp.append(np.sqrt(max(0, np.vdot(Hv, Hv).real - np.vdot(v, Hv).real ** 2))); ps.append(v); v = U @ v
    p = np.array(ps); x = max(sp) * .01 * len(p)
    th = np.arccos(np.clip(abs(p.conj() @ p.T), 0, 1)).max()
    lows.append((count(p.T @ p.conj() / len(p)) - 1) / (law(dd(th, x)) - 1))
out["random_driving"] = dict(n=len(lows), lowest=float(min(lows)), median=float(np.median(lows)), below=int(sum(l < 1 for l in lows)))

# 4. sizes: one second, spread of one electronvolt
x = 1.602176634e-19 / 1.054571817e-34
out["one_eV_one_second"] = dict(x=x, ebits=float(np.log2(law(dd(np.pi / 2, x)))))
print(json.dumps(out, indent=1)); pathlib.Path(__file__).with_name("check.json").write_text(json.dumps(out))
