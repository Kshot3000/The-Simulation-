"""Fourth-dimension tests of The Inner Simulation. The pass rules below were
written, and committed to the public repository, before the first run.

"The fourth dimension" can mean two things, and they are tested separately:
  (i)  TIME as a fourth dimension, joined to space (Minkowski). D1, D3, D4.
  (ii) a fourth dimension of SPACE. D2, D5.

D1 IS TIME JOINED TO SPACE IN OUR UNIVERSE? The relativity principle plus
   uniform, direction-free space and time leave one unknown constant K (exact
   result A). K = 0: time is separate and universal. K > 0: time mixes with
   space as a fourth dimension. kappa = K c^2 is worked out from three published
   experiments without assuming Einstein's value of 1.
   PASS if every kappa is above 0 by at least 5 standard errors AND every pair
   agrees within 3 combined standard errors.
D2 WOULD THE METHOD NOTICE A FOURTH DIMENSION OF SPACE? Repeat test T2 unchanged
   on shuffled 4 x 4 x 4 x 4 systems with random strengths, 40 runs.
   PASS if the dimension is read as 4 in at least 90% of runs.
D3 CAN TIME BE READ OUT OF QUANTUM CORRELATIONS, AS A FOURTH DIMENSION?
   60 events scattered in 3 space directions and time in the vacuum of a quantum
   field on a 128^3 lattice. Labels shuffled, 10% noise on every correlation.
   Input: only the correlation W of each pair. Each pair gets a squared
   separation Re[1/(4 pi^2 W)]; multidimensional scaling gives directions of
   positive (space-like) or negative (time-like) kind; a direction counts if its
   eigenvalue is at least 1/4 of the largest in size.
   PASS if at least 90% of 40 runs read exactly 3 space + 1 time, AND at most
   10% of controls (same numbers dealt to the wrong pairs) do, AND at least 90%
   of runs with all events at one moment read 3 space + 0 time.
D4 DO SPACE AND TIME END TOGETHER? The project's claim is that both end where
   entanglement ends. Heat the field of D3, which destroys vacuum entanglement.
   Space score: mean R^2 of the true x, y, z on the 3 most positive directions.
   Time score: R^2 of the true t on the most negative one. Each score's end is
   the temperature at which its 20-run mean first drops below 0.5, between 0.005
   and 5 lattice units.
   PASS if both scores end in that range and the two temperatures are within a
   factor of 2 of each other. Otherwise FAIL.
D5 IS THERE A FOURTH LARGE DIMENSION OF SPACE? In n space dimensions gravity
   falls as 1/r^(n-1). PASS if n = 4 at everyday-to-cosmic scales is within 5
   standard errors of either Mercury's orbit or the gravitational waves of
   GW170817, or if a slightly nudged planet orbit in n = 4 stays between half and
   twice its starting radius for 100 orbits. Otherwise FAIL.

What was already known when these rules were written: relativity is among the
best-tested theories in physics, so D1 was expected to pass and D5 to fail. The
continuum formula behind D3 is a known result (Saravani, Aslanbeigi & Kempf
2016; Kempf 2021), so D3 tests whether it survives a lattice, noise and
shuffling. D2 and D4 were not known in advance.

Changes after the first run (the rules above and all verdicts are untouched):
 * The check of exact result A used the wrong invariant (K t^2 - x^2, which
   fails at K = 0). The right one is t^2 - K x^2. Fixed.
 * follow_up_d4 was added after seeing D4 fail, to ask whether the failure
   depends on arbitrary choices, and whether entanglement was really gone.
"""
import json, pathlib
import numpy as np
from scipy.integrate import solve_ivp
from space_from_entanglement import distances, ground_correlations, lattice, mds, mutual_information
from tests import dim

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets/data"
L, EPS, BOX, EVENTS = 128, 2.0, 16, 60


# ---------- exact results A, B, C ----------
def exact():
    rng = np.random.default_rng(41); out = {}
    # A. Boosts with constant K close into a group and compose with
    #    w = (u+v)/(1+Kuv); they preserve t^2 - K x^2 (at K = 0, time alone).
    B = lambda v, K: np.array([[1, -v], [-K * v, 1]]) / np.sqrt(1 - K * v * v)      # acts on (x, t)
    err = 0
    for K in (0, .3, 1.):
        for _ in range(200):
            u, v = rng.uniform(-.9, .9, 2); w = (u + v) / (1 + K * u * v)
            err = max(err, np.abs(B(u, K) @ B(v, K) - B(w, K)).max())
            g = np.diag([-K, 1.]); err = max(err, np.abs(B(v, K).T @ g @ B(v, K) - g).max())
    out["A_group_and_interval_error"] = float(err)
    # B. The table of intervals alone fixes the number of space and time directions.
    ok, frame = 0, 0
    for _ in range(300):
        s, t = rng.integers(1, 5), rng.integers(0, 3); g = np.r_[np.ones(s), -np.ones(t)]
        X = rng.normal(size=(12, s + t)); d = X[:, None] - X[None]; I = (d * d * g).sum(-1)
        w = gram(I)[0]; tol = 1e-9 * np.abs(w).max()
        ok += (int((w > tol).sum()), int((w < -tol).sum())) == (s, t)
        if t == 1:
            M = np.eye(s + t); M[np.ix_([0, s], [0, s])] = B(rng.uniform(-.9, .9), 1.)
            Y = X @ M.T; e = Y[:, None] - Y[None]; frame = max(frame, np.abs((e * e * g).sum(-1) - I).max())
    out["B_signature_correct"] = f"{ok}/300"; out["B_interval_change_between_observers"] = float(frame)
    # C. Length of time inside a timeless universe = energy spread x clock range,
    #    zero exactly when clock and system are unentangled.
    worst, zero = 0, 0
    for i in range(300):
        d = 6; p = rng.dirichlet(np.ones(d) * rng.uniform(.05, 2)); E = np.arange(d)
        if i % 10 == 0: p = np.eye(d)[rng.integers(d)]
        N = 200000; dt = 2 * np.pi / N                       # one full clock cycle
        step = np.arccos(min(1, abs((p * np.exp(-1j * E * dt)).sum())))
        spread = np.sqrt((p * E * E).sum() - (p * E).sum() ** 2)
        if p.max() == 1: zero = max(zero, step * N)
        elif spread > .05: worst = max(worst, abs(step * N / (spread * 2 * np.pi) - 1))
    out["C_length_formula_relative_error"] = float(worst); out["C_length_when_unentangled"] = float(zero)
    return out


def gram(S2):
    n = len(S2); J = np.eye(n) - 1 / n; w, v = np.linalg.eigh(-J @ ((S2 + S2.T) / 2) @ J / 2)
    return w, v


# ---------- D1: published numbers ----------
def d1():
    out = {}
    # Michelson & Morley 1886, light in flowing water: drag f = 0.434 +- 0.02, n = 1.333.
    # Composition law gives f = 1 - kappa/n^2 + D, D = 0.453 - 0.437 (Doppler dispersion term).
    n = 1.333; out["water_1886"] = dict(speed="about 8 m/s", kappa=n * n * (1 + (.453 - .437) - .434), se=n * n * .02)
    # Bailey et al. 1977, muons in a ring: 64.378 +- 0.026 us (weighted), 2.197 us at rest.
    # Speed taken only as "light speed to within 0.1%", not from Einstein's formula.
    r = 2.197 / 64.378; b, sb = 1., .001
    out["muons_1977"] = dict(speed="about 0.999 c", kappa=(1 - r * r) / b ** 2, se=float(np.hypot(2 * sb, 2 * r * r * .026 / 64.378)))
    # Botermann et al. 2014, lithium ions. Speed comes from the ratio of the two laser
    # frequencies, which contains no kappa; clock rate comes from their product.
    na, np_, n1, n2 = 384225534.98, 777210326.98, 546455143.0, 546474960.7
    q = np_ / na * n1 / n2; b = (q - 1) / (q + 1)
    k = (1 - (1 - b * b) * na * np_ / (n1 * n2)) / b ** 2
    out["ions_2014"] = dict(speed=f"{b:.4f} c", kappa=k, se=(1 - b * b) / b ** 2 * 2 * 2.3e-9)
    v = list(out.values())
    pos = all(o["kappa"] / o["se"] >= 5 for o in v)
    agree = [abs(a["kappa"] - c["kappa"]) / np.hypot(a["se"], c["se"]) for i, a in enumerate(v) for c in v[:i]]
    out["largest_disagreement_in_se"] = float(max(agree))
    return out, bool(pos and max(agree) <= 3)


# ---------- D2 ----------
def d2(n=40):
    rng = np.random.default_rng(42); got = []
    H0, _ = lattice((4, 4, 4, 4)); m = len(H0); i = np.arange(m)
    for _ in range(n):
        H = H0.copy(); H[i, i] *= rng.uniform(.5, 2)
        J = rng.uniform(.8, 1.2, H.shape); J = np.triu(J, 1) + np.triu(J, 1).T + np.eye(m); p = rng.permutation(m)
        got.append(dim(distances(mutual_information(ground_correlations((H * J)[np.ix_(p, p)])))))
    return dict(readings={str(k): got.count(k) for k in sorted(set(got))}, runs=n), got.count(4) / n >= .9


# ---------- D3, D4: a quantum field on a lattice ----------
_k = 2 * np.pi * np.fft.fftfreq(L); _s = 4 * np.sin(_k / 2) ** 2
OM = np.sqrt(_s[:, None, None] + _s[None, :, None] + _s[None, None, :]); OM[0, 0, 0] = np.inf   # drop the zero mode


def correlations(T=0.):
    """W(t, x) for t = 0..BOX, |x_i| <= BOX. Energy cutoff exp(-EPS*omega): clocks of finite sharpness."""
    with np.errstate(over="ignore", divide="ignore"):
        occ = np.zeros_like(OM) if T == 0 else 1 / np.expm1(OM / T)
    damp = np.where(np.isfinite(OM), np.exp(-EPS * np.where(np.isfinite(OM), OM, 0)), 0) / (2 * OM)
    om = np.where(np.isfinite(OM), OM, 0); W = []
    for t in range(BOX + 1):
        ph = np.exp(-1j * om * t); W.append(np.fft.ifftn(damp * ((1 + occ) * ph + occ * ph.conj()))[:BOX + 1, :BOX + 1, :BOX + 1])
    return np.array(W)


def events(rng, W, flat=False, noise=.1):
    X = rng.integers(0, BOX + 1, (EVENTS, 4)); X = np.unique(X, axis=0) if not flat else np.unique(X * [0, 1, 1, 1], axis=0)
    X = X[rng.permutation(len(X))]; d = np.abs(X[:, None] - X[None])
    w = W[d[..., 0], d[..., 1], d[..., 2], d[..., 3]] * np.exp(noise * sym(rng, len(X)))
    S2 = np.real(1 / (4 * np.pi ** 2 * w)); np.fill_diagonal(S2, 0)
    return X.astype(float), S2


def sym(rng, n):
    a = np.triu(rng.normal(size=(n, n)), 1); return a + a.T


def read(S2):
    w = gram(S2)[0]; c = np.abs(w).max() / 4
    return int((w >= c).sum()), int((w <= -c).sum())


def d3(W, n=40):
    rng = np.random.default_rng(43); a, b, c = [], [], []
    for _ in range(n):
        X, S = events(rng, W); a.append(read(S))
        iu = np.triu_indices(len(S), 1); R = np.zeros_like(S); R[iu] = rng.permutation(S[iu]); b.append(read(R + R.T))
        c.append(read(events(rng, W, flat=True)[1]))
    cnt = lambda q: {f"{s}+{t}": q.count((s, t)) for s, t in sorted(set(q))}
    ok = a.count((3, 1)) / n >= .9 and b.count((3, 1)) / n <= .1 and c.count((3, 0)) / n >= .9
    return dict(space_plus_time=cnt(a), control_wrong_pairs=cnt(b), one_moment=cnt(c), runs=n), bool(ok)


def r2(y, V):
    A = np.c_[np.ones(len(y)), V]; e = y - A @ np.linalg.lstsq(A, y, rcond=None)[0]
    return float(1 - e @ e / ((y - y.mean()) @ (y - y.mean())))


def scores(X, S2):
    w, v = gram(S2)                                     # ascending
    return np.mean([r2(X[:, i], v[:, -3:]) for i in (1, 2, 3)]), r2(X[:, 0], v[:, :1])


def negativity(T, m=6):
    """Entanglement (log negativity) between two halves of a small m^3 block of the same field."""
    pts = np.array(list(np.ndindex(m, m, m))); D = np.abs(pts[:, None] - pts[None]).sum(-1)
    w2, U = np.linalg.eigh(6. * np.eye(m ** 3) - (D == 1)); w = np.sqrt(w2)
    c = np.ones_like(w) if T == 0 else 1 / np.tanh(w / (2 * T))
    Q, P = (U * (c / (2 * w))) @ U.T, (U * (c * w / 2)) @ U.T
    f = np.where(pts[:, 0] < m // 2, 1., -1.)
    nu = np.sqrt(np.abs(np.linalg.eigvals(Q @ (P * np.outer(f, f))).real))
    return float(np.sum(np.maximum(0, -np.log(2 * nu))))


def d4(n=20):
    Ts = [0.] + np.geomspace(.005, 5, 16).tolist(); rows = []
    for T in Ts:
        W = correlations(T); rng = np.random.default_rng(44)
        q = np.array([scores(*events(rng, W)) for _ in range(n)]).mean(0)
        rows.append([T, float(q[0]), float(q[1]), negativity(T)])
    def end(k):
        for a, b in zip(rows[1:], rows[2:]):
            if a[k] >= .5 > b[k]: return float(np.exp(np.interp(a[k] - .5, [0, a[k] - b[k]], np.log([a[0], b[0]]))))
        return None
    s, t = end(1), end(2)
    return dict(columns=["temperature", "space", "time", "half_to_half_entanglement"], rows=rows, space_ends=s, time_ends=t), \
        bool(s and t and .5 <= s / t <= 2)


def follow_up_d4(rows, n=20):
    global EPS, EVENTS
    out = {}
    def end(rs, k, c=.5):
        for a, b in zip(rs, rs[1:]):
            if a[k] >= c > b[k]: return round(float(np.exp(np.interp(a[k] - c, [0, a[k] - b[k]], np.log([a[0], b[0]])))), 3)
    # 1. other cut-offs for "ended"
    out["ends_by_cutoff"] = {str(c): dict(space=end(rows[1:], 1, c), time=end(rows[1:], 2, c)) for c in (.3, .4, .5, .6, .7)}
    # 2. other clock sharpness and number of events
    keep, var = (EPS, EVENTS), {}
    for e, m in ((1.5, 60), (3., 60), (2., 120)):
        EPS, EVENTS = e, m; rs = []
        for T in np.geomspace(.2, 5, 11):
            W = correlations(T); g = np.random.default_rng(45)
            rs.append([T, *np.array([scores(*events(g, W)) for _ in range(n)]).mean(0)])
        var[f"sharpness {e}, {m} events"] = dict(space=end(rs, 1), time=end(rs, 2))
    EPS, EVENTS = keep; out["ends_by_setup"] = var
    # 3. Above this temperature the whole field provably has no entanglement between any of its
    #    sites: its covariance is at least that of a product of equally squeezed single sites,
    #    which needs coth(w/2T) >= w/2T for every mode, w <= sqrt(12).
    x = 1.1996786402577338                               # coth x = x
    T0 = np.sqrt(12) / (2 * x); w = np.linspace(1e-6, np.sqrt(12), 100001); c = 1 / np.tanh(w / (2 * T0 * (1 + 1e-9))); s = 2 * T0
    assert (w * c >= s * (1 - 1e-6)).all() and (c / w >= (1 - 1e-6) / s).all()
    W = correlations(T0 * 1.001); g = np.random.default_rng(46)
    q = np.array([scores(*events(g, W)) for _ in range(100)])
    # 4. A reader who allows for heat (equal-time W ~ T/(4 pi r)) and looks at one moment
    a = []
    for _ in range(100):
        X, S = events(g, W, flat=True); a.append(np.mean([r2(X[:, i], gram(S * S)[1][:, -3:]) for i in (1, 2, 3)]))
    # 5. chance level: right numbers, wrong pairs
    z = []
    for _ in range(100):
        X, S = events(g, W); iu = np.triu_indices(len(S), 1); R = np.zeros_like(S); R[iu] = g.permutation(S[iu]); z.append(scores(X, R + R.T))
    out["no_entanglement_above"] = float(T0)
    out["there"] = dict(space=float(q[:, 0].mean()), time=float(q[:, 1].mean()), space_if_heat_allowed_for=float(np.mean(a)),
                        chance_space=float(np.mean(z, 0)[0]), chance_time=float(np.mean(z, 0)[1]))
    return out


# ---------- D5 ----------
def orbit(n, nudge=.01, orbits=100):
    """Circular orbit at r = 1 under force 1/r^(n-1), pushed 1% sideways-slow."""
    f = lambda t, y: [y[2], y[3], *(-np.array(y[:2]) / np.hypot(*y[:2]) ** n)]
    out = lambda t, y: (np.hypot(y[0], y[1]) - .5) * (2 - np.hypot(y[0], y[1])); out.terminal = True
    s = solve_ivp(f, (0, 2 * np.pi * orbits), [1, 0, 0, 1 - nudge], rtol=1e-10, atol=1e-12, events=out, max_step=.05)
    r = np.hypot(s.y[0], s.y[1]); return s, r


def d5():
    out = {}
    # Mercury: a force 1/r^(2+d) turns the orbit by about pi*d per lap. Total rate 575.3100 +- 0.0015
    # arcsec/century (Park et al. 2017) is explained by n = 3 with relativity, so |d| is below about one error bar.
    laps = 36525 / 87.969; se = .0015 / 3600 * np.pi / 180 / laps / np.pi
    out["mercury"] = dict(n=3., se=float(se), sigmas_from_4=float(1 / se))
    # Gravitational waves (Pardo et al. 2018): spacetime dimensions 4.02 +0.07 -0.10 and 3.98 +0.07 -0.09
    out["gw170817"] = [dict(n=D - 1, se_up=u, sigmas_from_4=(5 - D) / u) for D, u in ((4.02, .07), (3.98, .07))]
    st = {}
    for n in (3, 4):
        s, r = orbit(n); st[n] = bool(s.status == 0)
        out[f"orbit_{n}d"] = dict(survived=st[n], laps=float(s.t[-1] / 2 / np.pi), r_min=float(r.min()), r_max=float(r.max()))
    near = out["mercury"]["sigmas_from_4"] < 5 or any(g["sigmas_from_4"] < 5 for g in out["gw170817"])
    return out, bool(near or st[4])


if __name__ == "__main__":
    res = dict(exact=exact()); print(json.dumps(res["exact"], indent=1))
    W0 = correlations()
    for k, f in dict(D1=d1, D2=d2, D3=lambda: d3(W0), D4=d4, D5=d5).items():
        d, ok = f(); res[k] = dict(verdict="PASS" if ok else "FAIL", **d); print(k, json.dumps(res[k]), flush=True)
    res["D4"]["follow_up"] = follow_up_d4(res["D4"]["rows"]); print(json.dumps(res["D4"]["follow_up"], indent=1))
    # frames for the web figure: one set of events in one space direction and time, read at each temperature
    rng = np.random.default_rng(47); X = np.array([(t, x, 0, 0) for t in range(0, 17, 2) for x in range(0, 17, 2)]); fr = []
    for T in (0., .1, .2, .35, .5, .8, 1.2, 1.44, 2., 3., 5.):
        W = correlations(T); d = np.abs(X[:, None] - X[None]); S = np.real(1 / (4 * np.pi ** 2 * W[d[..., 0], d[..., 1], 0, 0])); np.fill_diagonal(S, 0)
        w, v = gram(S); P = np.c_[v[:, -1] * np.sqrt(max(w[-1], 0)), v[:, 0] * np.sqrt(max(-w[0], 0))]
        for j, y in ((0, X[:, 1]), (1, X[:, 0])): P[:, j] *= np.sign(P[:, j] @ (y - y.mean())) or 1
        fr.append(dict(T=T, x=np.round(P, 2).tolist()))
    (OUT / "fourth.js").write_text("window.FOURTH=" + json.dumps(dict(frames=fr, rows=[[round(z, 4) for z in r] for r in res["D4"]["rows"]], T0=round(res["D4"]["follow_up"]["no_entanglement_above"], 3)), separators=(",", ":")) + ";\n")
    (OUT / "fourth.json").write_text(json.dumps(res, indent=1))
