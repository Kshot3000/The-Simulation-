"""Three or more moments: pass rules, committed before the first run.

Derived by hand beforehand. For k mutually distinct moments and small entanglement,
the cost C = (E ln 2)^2 dE T / hbar is at least 4 R^2, where R is the least value of
    sum_i sin(b_i) sqrt(w_i G(b_i)),   sum_i cos(b_i)^2 = 1,
    G(b) = F(b) - F(max(b - pi/4, 0)),  F(a) = a/2 - sin(2a)/4,
    w = 1 for the first and last moment and 2 for the others.
Two explicit histories give ceilings. "Star": go from one resting state out to each
moment and back by the shortest way. "Chain": go straight from moment to moment and
rest at the best point on the way.

W1 FLOOR. PASS if a search over paths through k = 3, 4, 5, 6 moments never finds a
   cost more than 0.5% below the floor (0.5% allows for the discretised path).
Not known beforehand:
W2 STAR OR CHAIN IS BEST. PASS if for every k the best path found is within 3% of
   the cheaper of the two explicit histories.
W3 THE FLOOR IS NEARLY REACHED. PASS if for every k the best path found is within
   10% of the floor.
"""
import json, os, pathlib
os.environ.setdefault("XLA_FLAGS", "--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1")
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
import numpy as np
from scipy.optimize import minimize, minimize_scalar

KS, n = (3, 4, 5, 6), 16                                    # n arcs from each moment to the next
F = lambda a: a / 2 - np.sin(2 * a) / 4
G = lambda b: F(b) - F(np.maximum(b - np.pi / 4, 0))
weights = lambda k: np.r_[1, np.full(k - 2, 2.), 1]


def floor(k):
    """By convexity the two ends share one angle and the middle moments another."""
    f = lambda a, w: np.sqrt(1 - a) * np.sqrt(w * G(np.arccos(np.sqrt(a))))      # a = cos(b)^2
    t = lambda a: 2 * f(a, 1.) + (k - 2) * f((1 - 2 * a) / max(k - 2, 1), 2.)
    if k == 2: return 4 * (2 * f(.5, 1.)) ** 2
    g = np.linspace(0, .5, 2001); i = int(np.argmin([t(a) for a in g]))
    return 4 * minimize_scalar(t, bounds=(g[max(i - 1, 0)], g[min(i + 1, 2000)]), method="bounded", options=dict(xatol=1e-12)).fun ** 2


def star(k):
    def c(v):
        p = np.abs(v) / np.linalg.norm(v); b = np.arccos(p); m = np.eye(k) - np.outer(p, p)
        m = m / np.linalg.norm(m, axis=0)
        return 4 * np.sqrt(np.clip(np.linalg.eigvalsh((m * (weights(k) * F(b))) @ m.T), 0, None)).sum() ** 2
    return min(minimize(c, np.random.default_rng(s).uniform(.2, 1, k), method="Nelder-Mead", options=dict(maxiter=6000, xatol=1e-9, fatol=1e-11)).fun for s in range(4))


def chain(k):
    S = np.diag(weights(k) * np.pi / 4) + .5 * (np.eye(k, k=1) + np.eye(k, k=-1))
    def c(u, j):
        p = np.zeros(k); p[j], p[j + 1] = np.cos(u), np.sin(u); P = np.eye(k) - np.outer(p, p)
        return 4 * np.sqrt(np.clip(np.linalg.eigvalsh(P @ S @ P), 0, None)).sum() ** 2
    return min(c(u, j) for j in range(k - 1) for u in np.linspace(0, np.pi / 2, 181))


def search(job):
    """Cheapest path through the k basis states, resting at one point of leg j."""
    k, j, seed = job
    import jax, jax.numpy as jnp
    jax.config.update("jax_enable_x64", True)
    rng = np.random.default_rng([k, j, seed]); N = n * (k - 1) + 1
    marks = np.arange(k) * n; free = np.setdiff1d(np.arange(N), marks); base = np.zeros((N, k), complex); base[marks] = np.eye(k)
    rest = j * n + n // 2

    def cost(v, eps):
        z = v.reshape(2, len(free), k); p = jnp.asarray(base).at[free].set(z[0] + 1j * z[1])
        p = p / jnp.sqrt((jnp.abs(p) ** 2).sum(1, keepdims=True))
        s = (p[:-1].conj() * p[1:]).sum(1); o = jnp.abs(s)
        a = jnp.arctan2(jnp.sqrt(jnp.maximum(1 - o ** 2, 1e-14)), o)
        q = p[1:] * (s.conj() / (o + 1e-15))[:, None]; m = p[:-1] + q; m = m / jnp.sqrt((jnp.abs(m) ** 2).sum(1, keepdims=True))
        op = lambda c, y: jnp.einsum("n,ni,nj->ij", c, y, y.conj())
        S = op(a / 6, p[:-1]) + op(a / 6, q) + op(4 * a / 6, m)
        P = jnp.eye(k) - jnp.outer(p[rest], p[rest].conj())
        e = jnp.linalg.eigvalsh(P @ S @ P + jnp.diag(jnp.arange(k)) * 1e-13)
        return 4 * jnp.sqrt(jnp.maximum(e, 0) + eps).sum() ** 2, a.sum()

    g = jax.jit(jax.value_and_grad(cost, has_aux=True))
    u = np.linspace(0, 1, n + 1)[1:-1, None]                # random smooth legs: each bends towards its own random state
    legs = [np.eye(k)[i] * (1 - u) + np.eye(k)[i + 1] * u + np.sin(np.pi * u) * rng.uniform(0, 1.5) * (rng.normal(size=k) + 1j * rng.normal(size=k)) / np.sqrt(k) for i in range(k - 1)]
    z = np.concatenate(legs); v = np.stack([z.real, z.imag]).ravel()
    for eps in (1e-2, 1e-3, 1e-4, 1e-6, 1e-8):
        fun = lambda y: (lambda o: (float(o[0][0]), np.nan_to_num(np.asarray(o[1], float))))(g(y, eps))
        v = minimize(fun, v, jac=True, method="L-BFGS-B", options=dict(maxiter=1500, maxfun=4000, maxcor=30, ftol=1e-13, gtol=1e-9)).x
    c, L = cost(v, 0.)
    return dict(k=k, leg=j, seed=seed, cost=float(c), length=float(L))


def main():
    jobs = [(k, j, s) for k in KS for j in range(k // 2) for s in range(8)]
    with ProcessPoolExecutor(4, mp_context=mp.get_context("spawn")) as ex:
        rows = list(ex.map(search, jobs))
    T = {k: dict(floor=float(floor(k)), star=float(star(k)), chain=float(chain(k)), found=min(r["cost"] for r in rows if r["k"] == k)) for k in KS}
    out = dict(W1=all(t["found"] >= .995 * t["floor"] for t in T.values()),
               W2=all(abs(t["found"] / min(t["star"], t["chain"]) - 1) <= .03 for t in T.values()),
               W3=all(t["found"] <= 1.1 * t["floor"] for t in T.values()))
    more = {k: dict(floor=float(floor(k)), chain=float(chain(k))) for k in (2, 10, 100)}
    pathlib.Path(__file__).with_name("many.json").write_text(json.dumps(dict(passed=out, table=T, more=more, rows=rows)))
    print(out)
    for k, t in T.items():
        b = min((r for r in rows if r["k"] == k), key=lambda r: r["cost"]); print(k, {a: round(c, 3) for a, c in t.items()}, "ratio", round(t["found"] / t["floor"], 3), "leg", b["leg"], "length", round(b["length"], 2), sorted(round(r["cost"], 2) for r in rows if r["k"] == k)[:5])
    print(more)


if __name__ == "__main__":
    main()
