"""Entanglement, energy and time: pass rules, committed before the first run.

A clock shows a system moving through pure states psi(t) for a total time T. The
system's energy spread never exceeds dE, so psi moves at angular speed <= dE/hbar.
Somewhere in that time it shows two perfectly distinct (orthogonal) moments.
E is the logarithmic negativity between clock and system, x = dE T / hbar >= pi/2.

Derived by hand beforehand, for any dimension and any driving:
    2^E >= 1 + 2 sqrt(d (1 - d)),   d = (pi - 2) / (4 x),
reached by starting at one moment, resting half way, and ending at the other.
For small E, in natural units:  E^2 dE T >= (pi - 2) hbar.

U1 PASS if a numerical search over discretised paths (dimensions 2, 3, 4; six
   values of x from 2 to 40; 4 random starts each) never gets below the bound by
   more than the discretisation error, 1%, of 2^E - 1, and gets within 3% of it.
Not known beforehand:
U2 RESTING HALF WAY IS WHAT THE SEARCH FINDS. PASS if, in at least 90% of the
   18 cases, the best path found spends most of its time within 0.15 radians of
   one state that is equally far (to 0.15 radians) from both moments.
U3 THREE MOMENTS. Guess: for k distinct moments the least E^2 dE T at large x
   grows as (k-1)^2. PASS if the k = 3 value at x = 300 is within 10% of 4 times
   the k = 2 value.
"""
import json, os, pathlib, sys
os.environ.setdefault("XLA_FLAGS", "--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1")
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
import numpy as np

N = 48                                            # arcs in a path; each can also end in a rest


def bound(x):
    d = (np.pi - 2) / (4 * x)
    return 1 + 2 * np.sqrt(d * (1 - d))


def search(job):
    """Cheapest path through k orthogonal moments: arcs at full speed plus rests."""
    k, d, x, seed = job
    import jax, jax.numpy as jnp
    from scipy.optimize import minimize
    jax.config.update("jax_enable_x64", True)
    marks = np.linspace(4, N - 4, k).round().astype(int)
    rng = np.random.default_rng([k, d, int(x * 10), seed])
    nv = 2 * d * (N + 1)

    def path(v):
        z = v[:nv].reshape(N + 1, 2, d); z = z[:, 0] + 1j * z[:, 1]
        p = z / jnp.sqrt((jnp.abs(z) ** 2).sum(1, keepdims=True))
        o = jnp.abs((p[:-1].conj() * p[1:]).sum(1))
        a = jnp.arctan2(jnp.sqrt(jnp.maximum(1 - o ** 2, 1e-16)), o)      # least angle between neighbours
        free = 1 - a.sum() / x
        w = v[nv:] ** 2 / (v[nv:] ** 2).sum() * free
        return p, a / x, w, free, o

    def cost(v, mu, lam, stiff):
        p, a, w, free, o = path(v)
        # average over each arc, exact for a geodesic: ends and midpoint by Simpson
        s = (p[:-1].conj() * p[1:]).sum(1); q = p[1:] * (s.conj() / (jnp.abs(s) + 1e-15))[:, None]
        m = p[:-1] + q; m = m / jnp.sqrt((jnp.abs(m) ** 2).sum(1, keepdims=True))
        op = lambda c, y: jnp.einsum("n,ni,nj->ij", c, y, y.conj())
        r = op(a / 6, p[:-1]) + op(a / 6, q) + op(4 * a / 6, m) + op(w, p)
        t = jnp.sqrt(jnp.maximum(jnp.linalg.eigvalsh(r + 1e-12 * jnp.eye(d)), 1e-14)).sum() ** 2
        f = jnp.array([jnp.abs((p[i].conj() * p[j]).sum()) for n, i in enumerate(marks) for j in marks[n + 1:]])
        return t + stiff * N * ((a * x) ** 2).sum() + mu * (f ** 2).sum() + lam * jnp.maximum(-free, 0) ** 2, (t, f.max(), free)

    g = jax.jit(jax.value_and_grad(cost, has_aux=True))
    # smooth random start (a random great circle plus slow wiggles), rest spread evenly
    u = np.linspace(-1, 1, N + 1)[:, None, None]
    z = rng.normal(size=(1, 2, d)) + u * rng.normal(size=(1, 2, d)) + .3 * np.sin(np.pi * u) * rng.normal(size=(1, 2, d))
    v = np.concatenate([z.ravel(), 1 + .1 * rng.normal(size=N + 1)])
    # stiff: a smoothing term that helps the search early on and is exactly zero at the end
    for mu, stiff in ((1, .1), (10, .1), (100, .1), (1e3, .03), (1e4, .01), (1e4, .001), (1e4, 0.), (1e5, 0.), (1e6, 0.)):
        fun = lambda u: (lambda o: (float(o[0][0]), np.asarray(o[1], float)))(g(u, mu, 1e5, stiff))
        v = minimize(fun, v, jac=True, method="L-BFGS-B", options=dict(maxiter=700 if stiff else 4000, maxfun=20000, maxcor=40, ftol=1e-15, gtol=1e-10)).x
    (_, (t, f, free)), _ = g(v, 1., 1., 0.)
    p, a, w, *_ = path(v); p, w, a = map(np.asarray, (p, w, a))
    A = np.arccos(np.clip(abs(p.conj() @ p.T), 0, 1))                    # angles between all points of the path
    time_near = [w[A[c] < .15].sum() + a[np.maximum(A[c][:-1], A[c][1:]) < .15].sum() for c in range(N + 1)]
    c = int(np.argmax(time_near)); near = time_near[c]
    return dict(k=k, d=d, x=x, value=float(t), overlap=float(f), free=float(free), near=float(near), to_marks=[float(A[c][i]) for i in marks])


def best(rows):
    ok = [r for r in rows if r["overlap"] < 2e-3 and r["free"] > -1e-6]
    return min(ok, key=lambda r: r["value"]) if ok else None


def main():
    jobs = [(2, d, x, s) for d in (2, 3, 4) for x in (2., 3., 5., 10., 20., 40.) for s in range(4)]
    jobs += [(k, d, 300., s) for k, d in ((2, 2), (3, 3), (3, 4)) for s in range(6)]
    with ProcessPoolExecutor(4, mp_context=mp.get_context("spawn")) as ex:
        rows = list(ex.map(search, jobs))
    two = [best([r for r in rows if (r["k"], r["d"], r["x"]) == (2, d, x)]) for d in (2, 3, 4) for x in (2., 3., 5., 10., 20., 40.)]
    rel = [(r["value"] - 1) / (bound(r["x"]) - 1) for r in two]
    rest = [r["near"] > .5 and abs(r["to_marks"][0] - r["to_marks"][1]) < .15 for r in two]
    c = {k: min(x["x"] * np.log(x["value"]) ** 2 for x in [best([r for r in rows if r["k"] == k and r["x"] == 300. and r["d"] == d]) for d in ((2,) if k == 2 else (3, 4))]) for k in (2, 3)}
    out = dict(U1=dict(lowest=min(rel), highest=max(rel), passed=min(rel) > .99 and max(rel) < 1.03),
               U2=dict(share=float(np.mean(rest)), passed=bool(np.mean(rest) >= .9)),
               U3=dict(k2=c[2], k3=c[3], ratio=c[3] / c[2], limit_k2=np.pi - 2, passed=bool(abs(c[3] / c[2] / 4 - 1) <= .1)))
    out = json.loads(json.dumps(out, default=lambda o: o.item()))
    print(json.dumps(out, indent=1)); print([round(r, 4) for r in rel])
    pathlib.Path(__file__).with_name("results.json").write_text(json.dumps(dict(out, two=two, rows=rows), default=lambda o: o.item()))


if __name__ == "__main__":
    main()
