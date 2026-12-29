"""The clock's own energy bill: pass rules, committed before the first run.

The universe obeys one fixed law, H Psi = 0 with H = H_C + V. H_C = -i hbar d/dt moves
the clock and V = integral |t><t| (x) H_S(t) dt lets the clock drive the system. Then
H_C Psi = -V Psi, so clock and system have the same energy spread s in the still state,
and s is at least the root mean square of the system's spread along its history.

Derived by hand beforehand, with y = s T / hbar and g_c(a) = sqrt(sin(a)^2 + c):
  two moments an angle theta apart, first to last:
      2^E >= 1 + 2 sqrt(e(1-e)),  e = max over c >= 0 of [ (2 I_c / y)^2 - c ],
      I_c = integral of g_c from 0 to theta/2;
  so  E ln2 * s * T >= about 2 (2 - sqrt 2) hbar for small E, theta = pi/2.
  k distinct moments, small E:  E ln2 * y >= 2 Q_k, where Q_k is the least value of
      ( sum_i c_i^(2/3) )^(3/2),  sum_i cos(b_i)^2 = 1,
      c_i = w_i sin(b_i) ( cos(max(b_i - pi/4, 0)) - cos(b_i) ),  w = 1 at the ends, else 2.

C1 TWO MOMENTS. PASS if a search over histories (dimensions 2 and 3; y = 2, 3, 5, 10, 40)
   never gets more than 1% below the law in 2^E - 1 and gets within 3% of it in all 10 cases.
C2 MANY MOMENTS, FLOOR. PASS if the search for k = 3, 4, 5, 6 never finds a price more than
   1% below 2 Q_k.
C3 (not known beforehand) PASS if for every k = 3..6 the best price found is within 10% of 2 Q_k.
C4 ONE FIXED LAW. PASS if a fixed H built on a finite clock with 256 readings, for the best
   closed two-moment history, holds Psi still (|H Psi| below 1e-6 of the spread) and gives
   clock and system equal spreads to 1e-6.
"""
import json, os, pathlib
os.environ.setdefault("XLA_FLAGS", "--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1")
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize, minimize_scalar

I = lambda c, th: quad(lambda a: np.sqrt(np.sin(a) ** 2 + c), 0, th / 2, epsabs=1e-13)[0]


def share(y, th=np.pi / 2, trips=1):
    """Least weight outside the resting state; trips = 2 for a closed loop."""
    f = lambda u: -((2 * trips * I(np.exp(u), th) / y) ** 2 - np.exp(u))
    u = np.linspace(-30, 12, 200); i = int(np.argmin([f(a) for a in u]))
    return max(-minimize_scalar(f, bounds=(u[max(i - 1, 0)], u[min(i + 1, 199)]), method="bounded", options=dict(xatol=1e-11)).fun, (2 * trips * I(0, th) / y) ** 2)


def law(y, **k):
    e = min(share(y, **k), .5)
    return 1 + 2 * np.sqrt(e * (1 - e))


def Q(k):
    w = np.r_[1, np.full(k - 2, 2.), 1]
    def f(v):
        b = np.arccos(np.clip(np.abs(v) / np.linalg.norm(v), 0, 1))
        return (np.maximum(w * np.sin(b) * (np.cos(np.maximum(b - np.pi / 4, 0)) - np.cos(b)), 0) ** (2 / 3)).sum() ** 1.5
    return float(min(minimize(f, np.random.default_rng(s).exponential(size=k) ** 2 + 1e-3, method="L-BFGS-B").fun for s in range(60)))


def search(job):
    """k basis states in order. kind 'finite': fixed y. kind 'limit': long times, resting on leg j."""
    kind, k, d, y, j, seed = job
    import jax, jax.numpy as jnp
    jax.config.update("jax_enable_x64", True)
    n = 40 if k == 2 else 24
    rng = np.random.default_rng([k, d, int(10 * y), j, seed]); N = n * (k - 1) + 1; marks = np.arange(k) * n
    free = np.setdiff1d(np.arange(N), marks); base = np.zeros((N, d), complex); base[marks, np.arange(k)] = 1; rest = j * n + n // 2; m0 = 2 * len(free) * d

    def parts(v):
        z = v[:m0].reshape(2, len(free), d); p = jnp.asarray(base).at[free].set(z[0] + 1j * z[1]); p = p / jnp.sqrt((jnp.abs(p) ** 2).sum(1, keepdims=True))
        s = (p[:-1].conj() * p[1:]).sum(1); o = jnp.abs(s); a = jnp.arctan2(jnp.sqrt(jnp.maximum(1 - o ** 2, 1e-16)), o)
        q = p[1:] * (s.conj() / (o + 1e-15))[:, None]; m = p[:-1] + q; m = m / jnp.sqrt((jnp.abs(m) ** 2).sum(1, keepdims=True))
        w = jax.nn.softmax(v[m0:])                                  # time spent on each arc
        op = lambda c, u: jnp.einsum("n,ni,nj->ij", c, u, u.conj())
        return p, op(w / 6, p[:-1]) + op(w / 6, q) + op(4 * w / 6, m), jnp.sqrt((a ** 2 / w).sum())

    def cost(v, eps, mu):
        p, S, Y = parts(v)
        if kind == "limit":
            P = jnp.eye(d) - jnp.outer(p[rest], p[rest].conj()); e = jnp.linalg.eigvalsh(P @ S @ P + jnp.diag(jnp.arange(d)) * 1e-14)
            return 2 * (jnp.sqrt(jnp.maximum(e, 0) + eps * jnp.trace(P @ S @ P).real)).sum() * Y
        e = jnp.linalg.eigvalsh(S + jnp.diag(jnp.arange(d)) * 1e-14)
        return jnp.sqrt(jnp.maximum(e, 0) + eps).sum() ** 2 + mu * jnp.maximum(Y / y - 1, 0) ** 2

    g = jax.jit(jax.value_and_grad(cost)); u = np.linspace(0, 1, n + 1)[1:-1, None]; legs = []
    for i in range(k - 1):
        r = rng.normal(size=d) + 1j * rng.normal(size=d)
        legs.append(np.eye(d)[i] * (1 - u) + np.eye(d)[i + 1] * u + np.sin(np.pi * u) * rng.uniform(0, 1.5) * r / np.sqrt(d))
    z = np.concatenate(legs); v = np.concatenate([z.real.ravel(), z.imag.ravel(), .2 * rng.normal(size=N - 1)])
    for eps, mu in ((1e-2, 10), (1e-3, 100), (1e-4, 1e3), (1e-6, 1e4), (1e-8, 1e5), (1e-10, 1e6)):
        f = lambda x: (lambda o: (float(o[0]), np.nan_to_num(np.asarray(o[1], float))))(g(x, eps, mu))
        v = minimize(f, v, jac=True, method="L-BFGS-B", options=dict(maxiter=2500, maxfun=5000, maxcor=30, ftol=1e-14, gtol=1e-10)).x
    p, S, Y = parts(v); t = float(np.sqrt(np.clip(np.linalg.eigvalsh(np.asarray(S)), 0, None)).sum() ** 2)
    return dict(kind=kind, k=k, d=d, y=y, seed=seed, leg=j, value=t, used=float(Y), cost=float(cost(v, 0., 0.)))


def fixed_law(N=256, y=12.):
    """Best closed two-moment history on a finite clock, with one fixed H."""
    lo, hi = -30., 12.
    L = lambda c: quad(lambda a: 1 / np.sqrt(np.sin(a) ** 2 + c), 0, np.pi / 4)[0]
    Yc = lambda c: 4 * np.sqrt(L(c) * I(c, np.pi / 2))                       # spread times time for the loop with constant c
    for _ in range(80):
        m = (lo + hi) / 2
        if Yc(np.exp(m)) > y: lo = m
        else: hi = m
    c = np.exp(lo); a = np.linspace(-np.pi / 4, np.pi / 4, 40001); s = np.concatenate([[0], np.cumsum(np.diff(a) / np.sqrt(np.sin((a[1:] + a[:-1]) / 2) ** 2 + c))])
    t = np.arange(N) / N * 2; al = np.interp(np.where(t < 1, t, 2 - t) * s[-1], s, a)
    psi = np.stack([np.cos(al), np.sin(al)], 1).astype(complex)               # one reading per row, T = 1, hbar = 1
    K = np.fft.fftfreq(N, 1 / N) * 2 * np.pi; Fm = np.fft.fft(np.eye(N)) / np.sqrt(N); HC = Fm.conj().T @ (K[:, None] * Fm)
    chi = -(HC @ psi); H = np.kron(HC, np.eye(2))
    for i in range(N):
        b = np.vdot(psi[i], chi[i]).real; B = np.outer(chi[i], psi[i].conj()); B = B + B.conj().T - b * np.outer(psi[i], psi[i].conj()); H[2 * i:2 * i + 2, 2 * i:2 * i + 2] += B
    P = psi.ravel() / np.sqrt(N); V = H - np.kron(HC, np.eye(2)); sd = lambda O: float(np.sqrt(np.linalg.norm(O @ P) ** 2 - np.vdot(P, O @ P).real ** 2))
    a_, b_ = sd(np.kron(HC, np.eye(2))), sd(V); E = np.linalg.svd(psi / np.sqrt(N), compute_uv=False).sum() ** 2
    return dict(residual=float(np.linalg.norm(H @ P) / a_), clock=a_, system=b_, wanted=y, twoE=float(E), law=float(law(a_, trips=2)), hermitian=float(abs(H - H.conj().T).max()))


def main():
    ys = (2., 3., 5., 10., 40.)
    jobs = [("limit", k, k, 0., j, s) for k in (6, 5, 4, 3) for j in range(k // 2) for s in range(4)] + [("finite", 2, d, y, 0, s) for d in (2, 3) for y in ys for s in range(3)]
    with ProcessPoolExecutor(4, mp_context=mp.get_context("spawn")) as ex: rows = list(ex.map(search, jobs))
    two = []
    for d in (2, 3):
        for y in ys:
            r = [(q["value"] - 1) / (law(q["used"]) - 1) for q in rows if q["kind"] == "finite" and q["d"] == d and q["y"] == y]; two.append(dict(d=d, y=y, lowest=min(r), used=[q["used"] for q in rows if q["kind"] == "finite" and q["d"] == d and q["y"] == y]))
    many = {k: dict(floor=2 * Q(k), found=min(q["cost"] for q in rows if q["kind"] == "limit" and q["k"] == k)) for k in (3, 4, 5, 6)}
    c4 = fixed_law()
    out = dict(C1=all(.99 <= t["lowest"] <= 1.03 for t in two), C2=all(m["found"] >= .99 * m["floor"] for m in many.values()), C3=all(m["found"] <= 1.1 * m["floor"] for m in many.values()),
               C4=c4["residual"] < 1e-6 and abs(c4["clock"] / c4["system"] - 1) < 1e-6)
    dump = lambda o: json.dumps(o, default=lambda x: x.item())
    pathlib.Path(__file__).with_name("clock.json").write_text(dump(dict(passed=out, two=two, many=many, fixed=c4, rows=rows)))
    print(out); [print(t["d"], t["y"], round(t["lowest"], 4), np.round(t["used"], 3)) for t in two]
    for k, m in many.items(): print(k, m, round(m["found"] / m["floor"], 4), sorted(round(q["cost"], 3) for q in rows if q["kind"] == "limit" and q["k"] == k)[:4])
    print(c4, [round(float(np.log(law(y)) * y), 4) for y in (2, 10, 100, 1e4)])


if __name__ == "__main__":
    main()
