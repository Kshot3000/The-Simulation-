"""Round 2: does entanglement run out toward the center of a black hole?

The pass rules in this docstring were committed and pushed before the first run.

CONJECTURE (paper, version 2): space and time both end where entanglement ends,
so entanglement should run out toward the center of a black hole.

SETUP. A free quantum field inside a simple black hole, rs = c = hbar = 1. With
f = 1/r - 1 and y = ln f used as time (horizon at y = -infinity, center at
y = +infinity), each mode is exactly an oscillator with a changing stiffness:

    H = p^2/2 + [ r^4 k^2 + r^2 f (L + m^2 r^2) ] x^2 / 2

k is the momentum along the "tunnel" (the t direction), L is l(l+1) on the
sphere and m is the field's mass. The field starts at the horizon in the state
a falling observer finds smooth (Hartle-Hawking): thermal in k at the Hawking
temperature. States stay Gaussian, so entanglement follows exactly from the
two-point correlations. The measure is logarithmic negativity, which counts
only quantum entanglement even when the state is mixed. Mutual information, used
elsewhere in the paper, is recorded too.

The background is fixed. The field does not act back on the black hole.

BH1 ALONG THE TUNNEL. Entanglement between two neighboring stretches of the
    interior, 32 sites each on a ring of 128 (spacing 0.5), l = 0..8.
BH2 AROUND THE SPHERE. Entanglement between two hemispheres (32 rings of
    latitude, |m| <= 16, 32 momenta along the tunnel).
    For each: follow it from r = 0.999 to r = 1e-12.
    PASS (entanglement runs out) if the innermost value is below 1% of its
      largest value on the way in.
    FAIL (it does not) if the innermost value is at least 1% of the largest and
      changed by less than 1% over the last factor of 1000 in r.
    Otherwise UNRESOLVED.
    Each is repeated with half and double the spacing, a massive field (m = 5),
    a cold start (no Hawking heat) and a start five times hotter. If any
    repeat gives a different verdict, the test is UNRESOLVED.
BH3 FIXED RULER. BH1 and BH2 follow the same parts of the field all the way in.
    An observer with a ruler of fixed size sees ever fewer parts on a shrinking
    sphere. Count entanglement across the sphere with modes no finer than the
    ruler (0.01), from r = 0.9 to r = 0.01.
    PASS if (a) it falls below 1% of its largest value AND (b) the same count
      around an ordinary point of empty flat space, where nothing ends, does
      NOT. If both fall, running out does not mark an ending: FAIL.

VERDICT ON THE CONJECTURE. Supported only if BH1, BH2 and BH3 all pass.

EXPECTED, said in advance: this is not a blind guess. In the equation above both
coupling terms die away as y grows, which suggests BH1 and BH2 will level off
and fail. Entanglement in flat space is known to follow area, so BH3's control
will probably fall too. What is not known in advance is how much is left.

Only the numerical tools were tried before the rules were fixed, on problems
with known answers:  python3 code/black_hole_entanglement.py --check
"""
import json, pathlib, sys
import numpy as np
from space_from_entanglement import h2  # noqa: F401  (same units: nats)

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets/data"


# ---------- Gaussian states ----------
def symplectic(L, sign=None):
    """Symplectic eigenvalues of L L^T, ordered (x..., p...). sign flips momenta."""
    n = L.shape[-1] // 2
    s = np.ones(n) if sign is None else sign
    x, p = L[..., :n, :], L[..., n:, :] * s[:, None]
    A = np.swapaxes(x, -1, -2) @ p
    return np.linalg.eigvalsh(1j * (A - np.swapaxes(A, -1, -2)))[..., n:]


def entropy(nu):
    nu = np.maximum(nu, .5 + 1e-13)
    return ((nu + .5) * np.log(nu + .5) - (nu - .5) * np.log(nu - .5)).sum(-1)


def cov(X, P, D):
    return np.concatenate([np.concatenate([X, D], -1), np.concatenate([np.swapaxes(D, -1, -2), P], -1)], -2)


def pick(G, idx):
    n = G.shape[-1] // 2; j = np.r_[idx, np.asarray(idx) + n]
    return G[..., j[:, None], j]


def entangle(G, a, b):
    """(log negativity, mutual information) between site lists a and b, in nats."""
    ab = np.r_[a, b]; L = np.linalg.cholesky(pick(G, ab))
    nu = symplectic(L, np.r_[np.ones(len(a)), -np.ones(len(b))])
    neg = np.maximum(0, -np.log(2 * nu)).sum(-1)
    S = lambda i: entropy(symplectic(np.linalg.cholesky(pick(G, i))))
    return neg, S(a) + S(b) - entropy(symplectic(L))


# ---------- evolution ----------
def stiffness(y, k2, L, m):
    f = np.exp(y); r = 1 / (1 + f)
    return r ** 4 * k2 + r * r * f * (L + m * m * r * r)


def evolve(k2, L, m, ys, heat=1., phase=.1):
    """Yield (X, P, D) of every mode at each y. Fourth-order Magnus steps."""
    k2, L = np.broadcast_arrays(np.asarray(k2, float), np.asarray(L, float))
    w = np.sqrt(k2); th = 1 / np.tanh(2 * np.pi * w / heat) if heat else np.ones_like(w)
    y = min(ys[0] - 1, np.log(1e-6 * k2.min() / max(1, L.max() + m * m)))
    a, b, c, d = (np.ones_like(w), np.zeros_like(w), np.zeros_like(w), np.ones_like(w))
    g = np.sqrt(3) / 6; hi, lo = .25 + g, .25 - g
    kmax, Lmax = k2.max(), L.max()
    for target in ys:
        while y < target - 1e-12:
            wm = np.sqrt(max(stiffness(y, kmax, Lmax, m), stiffness(y + .05, kmax, Lmax, m)))
            h = min(.05, phase / wm, target - y)
            w1, w2 = (stiffness(y + (.5 + s * g) * h, k2, L, m) for s in (-1, 1))
            for q in (hi * w1 + lo * w2, lo * w1 + hi * w2):
                o = np.sqrt(np.maximum(q, 1e-300) * .5); C, Sn = np.cos(o * h), np.sin(o * h)
                U, V = .5 * Sn / o, -q * Sn / o
                a, b, c, d = C * a + U * c, C * b + U * d, V * a + C * c, V * b + C * d
            y += h
        x0, p0 = th / (2 * w), th * w / 2
        yield a * a * x0 + b * b * p0, c * c * x0 + d * d * p0, a * c * x0 + b * d * p0


def momenta(n, a):
    k = 2 * np.pi * (np.arange(n) + .5) / n          # antiperiodic: no zero mode
    return k, (2 * np.sin(k / 2) / a) ** 2


def ring(q, k, n):
    """Real-space matrix on a translation-invariant ring from mode values q[..., k]."""
    s = np.arange(n); c = np.cos(np.outer(np.arange(n), k)) / n
    v = q @ c.T; i = s[:, None] - s[None, :]
    return v[..., np.abs(i)]                          # cos is even; |i| < n


# ---------- the tests ----------
def path(lo=1e-12):
    r = np.r_[.999, .99, .95, np.geomspace(.9, 1e-2, 24), np.geomspace(1e-2, lo, 31)[1:]]
    return r, np.log(1 / r - 1)


def bh1(a=.5, n=128, block=32, lmax=8, m=0., heat=1., lo=1e-12):
    r, ys = path(lo); k, k2 = momenta(n, a); l = np.arange(lmax + 1)
    A, B = np.arange(block), np.arange(block, 2 * block); out = []
    for X, P, D in evolve(k2[None, :], (l * (l + 1.))[:, None], m, ys, heat):
        G = cov(*(pick2(ring(q, k, n), 2 * block) for q in (X, P, D)))
        out.append(entangle(G, A, B))
    N, I = np.array(out).transpose(1, 0, 2); w = 2 * l + 1
    return dict(r=r, neg=N @ w, mi=I @ w, neg_l=N)


def pick2(M, n):
    return M[..., :n, :n]


def latitude(n, mu):
    h = np.pi / n; t = (np.arange(n) + .5) * h; s = np.sin(t); e = np.sin(np.arange(n + 1) * h)
    K = np.diag((e[1:] + e[:-1]) / (h * h * s) + mu * mu / s ** 2)
    o = -e[1:-1] / (h * h * np.sqrt(s[1:] * s[:-1])); return K + np.diag(o, 1) + np.diag(o, -1)


def bh2(a=.5, nk=32, nth=32, mmax=16, m=0., heat=1., lo=1e-12):
    r, ys = path(lo); _, k2 = momenta(nk, a); k2 = k2[: nk // 2]      # +k and -k are equal
    mu = np.arange(mmax + 1); lam, V = np.linalg.eigh(np.array([latitude(nth, u) for u in mu]))
    A, B = np.arange(nth // 2), np.arange(nth // 2, nth); wt = np.where(mu == 0, 1, 2) * 2; out = []
    for q in evolve(k2[None, :, None], np.maximum(lam, 0)[:, None, :], m, ys, heat):
        G = cov(*((V[:, None] * z[..., None, :]) @ np.swapaxes(V, -1, -2)[:, None] for z in q))
        out.append([(e.sum(1) * wt).sum() for e in entangle(G, A, B)])
    N, I = np.array(out).T
    return dict(r=r, neg=N, mi=I)


def flat_sphere(R, N=None):
    """Srednicki's calculation: field around an ordinary point, sphere of R sites.
    Returns (negativity, entropy) with l up to R, the same rule as inside the hole."""
    N = N or max(60, 3 * R); j = np.arange(1, N + 1.); out = np.zeros(2)
    for l in range(R + 1):
        d = ((j + .5) ** 2 + (j - .5) ** 2 + l * (l + 1)) / j ** 2; d[0] = (1.5 ** 2 + l * (l + 1))
        o = -(j[:-1] + .5) ** 2 / (j[:-1] * j[1:])
        w2, v = np.linalg.eigh(np.diag(d) + np.diag(o, 1) + np.diag(o, -1)); w = np.sqrt(w2)
        X, P = (v / (2 * w)) @ v.T, (v * w / 2) @ v.T
        G = cov(X, P, np.zeros_like(X)); i = np.arange(N)
        nu = np.maximum(symplectic(np.linalg.cholesky(pick(G, i[:R]))), .5)
        out += (2 * l + 1) * np.array([2 * np.log(np.sqrt(nu + .5) + np.sqrt(nu - .5)).sum(), entropy(nu)])
    return out


def bh3(ruler=.01, n=64, block=16):
    rows = []
    for r in (.9, .8, .65, .5, .35, .25, .16, .1, .06, .04, .02, .01):
        f = 1 / r - 1; k, k2 = momenta(n, ruler / np.sqrt(f)); l = np.arange(int(round(r / ruler)) + 1)
        X = next(evolve(k2[None, :], (l * (l + 1.))[:, None], 0., [np.log(f)]))
        G = cov(*(pick2(ring(q, k, n), 2 * block) for q in X))
        N, I = entangle(G, np.arange(block), np.arange(block, 2 * block)); w = 2 * l + 1
        fl = flat_sphere(len(l) - 1)
        rows.append([r, float(N @ w), float(I @ w), float(fl[0]), float(fl[1])])
    return np.array(rows)


def verdict(r, N):
    end, top = N[-1], N.max(); i = np.argmin(abs(np.log(r / (r[-1] * 1e3))))
    left, drift = end / top, abs(end - N[i]) / max(end, 1e-300)
    v = "PASS" if left < .01 else "FAIL" if drift < .01 else "UNRESOLVED"
    return dict(verdict=v, left=float(left), drift=float(drift), start=float(N[0]), peak=float(top), end=float(end))


# ---------- known answers ----------
def check():
    s = .7; ch, sh = np.cosh(2 * s) / 2, np.sinh(2 * s) / 2
    G = cov(np.array([[ch, sh], [sh, ch]]), np.array([[ch, -sh], [-sh, ch]]), np.zeros((2, 2)))
    n, i = entangle(G, [0], [1]); c = np.cosh(s) ** 2; d = np.sinh(s) ** 2
    print("two-mode squeezed state: negativity", n, "exact", 2 * s, "| mutual information", i, "exact", 2 * (c * np.log(c) - d * np.log(d)))
    from scipy.integrate import solve_ivp
    k2, L, m = np.array([.3, 40.]), np.array([6., 90.]), 2.; y1 = 8.
    q = next(evolve(k2, L, m, [y1])); y0 = np.log(1e-6 * k2.min() / (L.max() + m * m))
    for j in (0, 1):
        g = lambda y, z: [z[1], -stiffness(y, k2[j], L[j], m) * z[0], z[3], -stiffness(y, k2[j], L[j], m) * z[2]]
        z = solve_ivp(g, (y0, y1), [1, 0, 0, 1], method="DOP853", rtol=1e-12, atol=1e-13).y[:, -1]
        w = np.sqrt(k2[j]); t = 1 / np.tanh(2 * np.pi * w); X = (z[0] ** 2 / w + z[2] ** 2 * w) * t / 2
        print("evolution against an independent solver: relative error", abs(q[0][j] / X - 1), "| purity", q[0][j] * q[1][j] - q[2][j] ** 2, "exact", t * t / 4)
    def half(n):
        w2, v = np.linalg.eigh(2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)); w = np.sqrt(w2)
        G = cov((v / (2 * w)) @ v.T, (v * w / 2) @ v.T, np.zeros((n, n)))
        return entropy(symplectic(np.linalg.cholesky(pick(G, np.arange(n // 2)))))
    print("massless chain, doubled: entropy grows", half(400) - half(200), "conformal field theory", np.log(2) / 6)
    x = np.linalg.eigvalsh(latitude(200, 0))[1:4], np.linalg.eigvalsh(latitude(200, 2))[:2]
    print("sphere: l(l+1) =", x[0], "exact 2 6 12; m = 2:", x[1], "exact 6 12")


def main():
    res = {}
    reps = dict(primary={}, half_spacing=dict(a=.25), double_spacing=dict(a=1.), massive=dict(m=5.),
                cold=dict(heat=0.), hot=dict(heat=5.))
    curves = {}
    for name, fn in (("BH1", bh1), ("BH2", bh2)):
        runs = {}
        for lab, kw in reps.items():
            o = fn(**kw); runs[lab] = dict(verdict(o["r"], o["neg"]), mutual_information=verdict(o["r"], o["mi"]))
            print(name, lab, {a: b if isinstance(b, str) else round(b, 5) for a, b in runs[lab].items() if a != "mutual_information"}, flush=True)
            if lab == "primary": curves[name] = {q: np.asarray(o[q]).tolist() for q in ("r", "neg", "mi")}
        vs = {q["verdict"] for q in runs.values()}
        res[name] = dict(verdict=vs.pop() if len(vs) == 1 else "UNRESOLVED", runs=runs)
    t = bh3(); hole, flat = t[-1, 1] / t[:, 1].max(), t[-1, 3] / t[:, 3].max()
    res["BH3"] = dict(verdict="PASS" if hole < .01 <= flat else "FAIL", left_hole=float(hole), left_flat=float(flat),
                      columns=["r", "hole_negativity", "hole_mutual_information", "flat_negativity", "flat_entropy"], rows=t.tolist())
    print("BH3", hole, flat); print(np.round(t, 4))
    ok = all(res[q]["verdict"] == "PASS" for q in ("BH1", "BH2", "BH3"))
    res["conjecture"] = "SUPPORTED" if ok else "NOT SUPPORTED"
    print({q: v if isinstance(v, str) else v["verdict"] for q, v in res.items()})
    res["curves"] = curves
    (OUT / "black_hole.json").write_text(json.dumps(res, indent=1))
    share = lambda q: np.round(np.array(curves[q]["neg"]) / max(curves[q]["neg"]), 4).tolist()
    web = dict(r=[float("%.4g" % x) for x in curves["BH1"]["r"]], tunnel=share("BH1"), sphere=share("BH2"))
    (OUT / "hole.js").write_text("window.HOLE=" + json.dumps(web, separators=(",", ":")) + ";\n")


if __name__ == "__main__":
    check() if "--check" in sys.argv else main()
