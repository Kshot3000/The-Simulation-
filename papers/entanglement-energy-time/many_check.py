"""Second route for the law of many moments, at finite time (not a pass/fail test).

Builds the averaged state directly from sampled histories and compares 2^E with
    1 + 2 sqrt(D(1-D)),  D = floor(k) / (4x)      when D <= 1/2,
    max(2, D)                                      otherwise."""
import json, pathlib
import numpy as np
from many import floor, chain, star

M = int(__import__("sys").argv[1]) if len(__import__("sys").argv) > 1 else 600     # samples per arc
rng = np.random.default_rng(7)
law = lambda D: 1 + 2 * np.sqrt(D * (1 - D)) if D <= .5 else max(2, D)
count = lambda r: np.sqrt(np.clip(np.linalg.eigvalsh(r), 0, None)).sum() ** 2


def arc(u, v, m=M):
    """Shortest path from u to v: its angle and the integral of the state along it."""
    s = np.vdot(u, v); v = v * (s.conj() / abs(s) if abs(s) > 1e-12 else 1); a = np.arccos(min(1, abs(s)))
    if a < 1e-9: return 0., np.zeros((len(u),) * 2, complex)
    t = (np.arange(m) + .5) / m * a; p = (np.sin(a - t)[:, None] * u + np.sin(t)[:, None] * v) / np.sin(a)
    return a, p.T @ p.conj() * a / m


low, rows = np.inf, 0
floors = {k: floor(k) for k in range(2, 9)}
for _ in range(6000):
    k = int(rng.integers(2, 9)); d = k + int(rng.integers(0, 3)); e = np.eye(d, dtype=complex)
    c = np.abs(rng.normal(size=d)) ** rng.choice([.3, 1.]) * (np.arange(d) < k) + 0j; c /= np.linalg.norm(c)      # resting state
    pts = [e[0]]
    for i in range(1, k):
        r = rng.random()
        if r < .5: pts.append(c)
        elif r < .7: w = rng.normal(size=d) + 1j * rng.normal(size=d); pts.append(w / np.linalg.norm(w))
        pts.append(e[i])
    L, S = 0., np.zeros((d, d), complex)
    for u, v in zip(pts[:-1], pts[1:]):
        a, s = arc(u, v); L += a; S += s
    x = L * (1 + 10 ** rng.uniform(-3, 3)); rest = c if rng.random() < .8 else pts[rng.integers(len(pts))]
    v = count((S + (x - L) * np.outer(rest, rest.conj())) / x); b = law(floors[k] / (4 * x))
    low = min(low, (v - 1) / (b - 1)); rows += 1
out = dict(histories=rows, lowest_ratio=float(low), star={k: float(star(k)) for k in (10, 20)}, chain={k: float(chain(k)) for k in (10, 20, 30, 40)})
for k in (10, 20, 30, 40, 100):                  # star with evenly weighted middle: a valid history, so a ceiling
    from many import F, weights
    best = min((lambda p: (lambda b, m: 4 * np.sqrt(np.clip(np.linalg.eigvalsh((m / np.linalg.norm(m, axis=0) * (weights(k) * F(b))) @ (m / np.linalg.norm(m, axis=0)).T), 0, None)).sum() ** 2)(np.arccos(p), np.eye(k) - np.outer(p, p)))(np.r_[q, np.full(k - 2, np.sqrt((1 - 2 * q * q) / (k - 2))), q]) for q in np.linspace(.01, .7, 200))
    out.setdefault("star_even", {})[k] = float(best); out.setdefault("floor", {})[k] = float(floor(k)); print(k, floor(k), best, chain(k))
x = 1.602176634e-19 / 1.054571817e-34
out["moments_for_one_unit_1eV_1s"] = dict(floor_says_at_most=float(np.sqrt(.5 * x / (np.pi / 4 + .5))))
print(json.dumps(out, indent=1)); pathlib.Path(__file__).with_name("many_check.json").write_text(json.dumps(out))
