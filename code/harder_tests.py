"""Harder versions of the six tests that passed. The pass rules below were
written, and committed to the public repository, before the first run.

Six of the first twenty-one tests passed. Each was run in the setting that
suited it. Here each one is taken somewhere less comfortable, to learn where it
stops working and why. The original verdicts stand whatever happens here.

READING SPACE FROM ENTANGLEMENT (after T2 and D2). `dim` is the reader used
before: how many directions carry at least half as much as the largest.
 S1 NO GRID. The parts are scattered at random in 1, 2, 3 and 4 dimensions (64,
    100, 150, 256 parts), hopping falls off smoothly with distance, on-site
    energies are +1 or -1 at random, and every entanglement value has 20% noise.
    PASS if the unchanged reader is right in at least 90% of 40 runs in EVERY
    dimension.
 S2 FALSE ALARMS. Three systems that are not a space of any dimension: random links
    between all 100 parts, a random network with 3 links each, and a branching
    tree. PASS if the unchanged reader reports a space of 1 to 4 dimensions in
    at most 10% of 40 runs of EVERY one.
 S3 PARTS THAT INTERACT. Everything so far used particles that ignore one
    another. Here 16 quantum spins push on each other (XXZ model, couplings
    varied by 20%, anisotropy drawn from 0.5 to 1.5), as a chain and as a 4 x 4
    sheet, solved exactly. PASS if the unchanged reader is right in at least 90%
    of 20 runs of BOTH and the average shape correlation is at least 0.9 in BOTH.
 S4 WORLDS WITHOUT EDGES. A ring (60), a doughnut (12 x 12), a sphere (144) and
    a closed 3-D world (6 x 6 x 6). The old reader is known to misread these: it
    calls a ring 2-dimensional, because a ring needs a page to be drawn on. The
    new reader looks only at each part's 16 nearest neighbours, applies `dim`
    there, and takes the commonest answer. The number 16 was chosen on plain
    geometry, with no quantum system involved. PASS if it is right in at least
    90% of 20 runs of EVERY world.

DO SINGLE CHOICES MATTER TO THE END? (after T6: Rule 110, 121 cells, 96 rows)
 C1 A LONGER STORY. 1001 cells, 10,000 rows, 20 random first rows, 50 single
    changes each. PASS if at least half of the changes alter the final row.
 C2 OTHER LAWS. All 88 essentially different rules of this kind, 5 random first
    rows, every single change, on the original page size. PASS if in at least
    half of the rules at least half of the changes alter the final row.
 C3 A WORLD WITH CHANCE. Rule 110 on 12 cells, where every cell also flips by
    accident 1% of the time. All 4,096 states are followed exactly. The mark of
    a choice is the total variation distance between the two sets of odds for
    the final row: 1 is certain to tell, 0 is no difference. 50 random first
    rows, all 12 changes. PASS if the average mark at row 96 is at least 0.1.
 Exact result behind C3: if from every state every state can be reached in one
 step with probability at least d, and there are N states, the mark after t
 steps is at most (1 - N d)^t. Checked numerically.

CAN REALITY HIDE FROM US? (after P3)
 H1 THREE LIGHTS AT ONCE. The old twins hid in daylight only, and a lamp exposed
    99.4% of them. PASS if at least 95% of 1269 real surfaces have a possible
    twin that differs by less than 1 (just noticeable) in daylight (D65), a
    lamp (A) AND a white LED (LED_B3), differs in reflectance by at least 0.1
    rms, and is no more jagged than 0.02 per 5 nm or than the surface itself,
    whichever is larger. The old limit was 0.05.
    Reported, no verdict: how the share falls as more lights are added.
 H2 TWINS THAT EXIST. The old twins were computed. PASS if at least 10% of 3965
    measured surfaces (2696 objects and 1269 paint chips) have another measured
    surface that looks the same in daylight (difference < 1) and differs in
    reflectance by at least 0.05 rms.

IS TIME A DIMENSION? (after D1)
 K1 MORE KINDS OF WITNESS. D1 used flowing water, circling muons and ions. Add
    light emitted by moving particles (Alvager 1964: velocity addition, not a
    clock), muons falling through the air (Frisch & Smith 1963, taking speed
    0.992 +- 0.004 c, the range between mountain and sea), and pions in
    flight (Ayres 1971). PASS if all six give K c^2 above 0 by 5 standard errors
    AND one common value fits all six (chi-squared p >= 0.01).
    Left out, and said here in advance: spinning-rotor Mossbauer experiments,
    whose results are disputed. Kholmetskii and colleagues report values that
    correspond to K c^2 of about 1.2 to 1.4. If they are right, K1 is wrong.

CAN TIME BE READ FROM QUANTUM CORRELATIONS? (after D3; same reader unless said)
 M1 MORE NOISE. 30% noise in place of 10%.
 M2 THE READER IS NOT TOLD THE DIMENSION. D3's formula, 1/W, quietly assumes four
    dimensions. In D dimensions W falls as separation^-(D-2). Now the reader
    tries D = 3, 4, 5, 6, takes Re W^(-2/(D-2)), counts directions, and keeps the D
    for which directions of space plus time add up to D (if several, the one
    with the smallest share left over; if none, no answer). Fields that live in
    2+1 and in 3+1 dimensions, 10% noise.
 M3 AN EXPANDING UNIVERSE. The same field in a space that doubles in size while
    the events happen (de Sitter, conformally coupled), 10% noise.
 M4 HEAVY MATTER. A field with mass 0.1, so the box of 16 is wider than the
    field's own wavelength (10), 10% noise.
    Each PASSES if at least 90% of 40 runs read the right directions of space
    and time (3+1, and in M2 also 2+1 for the smaller world).

Expected in advance: K1 to pass, since relativity is so well tested. C3 to fail
in the long run, because of the exact result; whether it fails by row 96 was not
known. The rest were not known.
"""
import json, pathlib, sys
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh
from scipy.stats import chi2
import fourth_dimension as F
from space_from_entanglement import align, distances, ground_correlations, lattice, mds, mutual_information
from tests import dim

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets/data"


# ---------- S: space ----------
def scattered(rng, d, n):
    """Evenly scattered points in a unit cube: each new point is the farthest of 10 tries."""
    X = [rng.random(d)]
    for _ in range(n - 1):
        c = rng.random((10, d)); X.append(c[np.argmax(((c[:, None] - np.array(X)[None]) ** 2).sum(-1).min(1))])
    return np.array(X)


def hopping(rng, R, a):
    """Links that fade smoothly with distance R (in units of the typical spacing a)."""
    n = len(R); t = np.where(R < 3 * a, np.exp(-2 * (R / a - 1)), 0)
    H = -t; H[np.arange(n), np.arange(n)] = rng.permutation(np.r_[np.ones(n // 2), -np.ones(n - n // 2)]); return H


def noisy(rng, I, s=.2):
    return I * np.exp(s * F.sym(rng, len(I)))


def share(v): return float(np.mean(v))


def s1(n=40):
    rng = np.random.default_rng(51); out = {}
    for d, m in ((1, 64), (2, 100), (3, 150), (4, 256)):
        got = []
        for _ in range(n):
            X = scattered(rng, d, m); R = np.sqrt(((X[:, None] - X[None]) ** 2).sum(-1))
            got.append(dim(distances(noisy(rng, mutual_information(ground_correlations(hopping(rng, R, m ** (-1 / d))))))))
        out[d] = dict(right=share(np.array(got) == d), readings={str(k): got.count(k) for k in sorted(set(got))})
    return out, min(o["right"] for o in out.values()) >= .9


def network(rng, kind):
    if kind == "all_linked":
        A = rng.normal(size=(100, 100)) / 10; return (A + A.T) / np.sqrt(2)
    n = 100 if kind == "three_links" else 127; A = np.zeros((n, n))
    if kind == "tree":
        i = np.arange(1, n); A[i, (i - 1) // 2] = 1
    else:
        while True:                                   # random pairing of link ends, redrawn until clean and connected
            e = rng.permutation(np.repeat(np.arange(n), 3)).reshape(-1, 2); A[:] = 0; A[e[:, 0], e[:, 1]] = 1; B = A + A.T
            if np.all(np.diag(B) == 0) and B.max() == 1 and np.all(B.sum(0) == 3) and sparse.csgraph.connected_components(B)[0] == 1: break
    H = -(A + A.T) * (lambda J: np.triu(J, 1) + np.triu(J, 1).T)(rng.uniform(.8, 1.2, (n, n)))
    H[np.arange(n), np.arange(n)] = rng.permutation(np.r_[np.ones(n // 2), -np.ones(n - n // 2)]); return H


def s2(n=40):
    rng = np.random.default_rng(52); out = {}
    for k in ("all_linked", "three_links", "tree"):
        got = [dim(distances(mutual_information(ground_correlations(network(rng, k))))) for _ in range(n)]
        out[k] = dict(false_alarms=share(np.array(got) <= 4), readings={str(j): got.count(j) for j in sorted(set(got))})
    return out, max(o["false_alarms"] for o in out.values()) <= .1


def spins(rng, shape):
    """Exact ground state of an XXZ magnet; mutual information of every pair of spins."""
    pts = np.array(list(np.ndindex(*shape))); n = len(pts); delta = rng.uniform(.5, 1.5)
    states = np.array([s for s in range(1 << n) if bin(s).count("1") == n // 2]); pos = np.full(1 << n, -1); pos[states] = np.arange(len(states))
    m = len(states); diag = np.zeros(m); rows, cols, vals = [], [], []; b = (states[:, None] >> np.arange(n)) & 1
    for i in range(n):
        for j in range(i):
            if np.abs(pts[i] - pts[j]).sum() != 1: continue
            J = rng.uniform(.8, 1.2); d = b[:, i] != b[:, j]; diag += J * delta * np.where(d, -.25, .25)
            k = np.where(d)[0]; rows.append(k); cols.append(pos[states[k] ^ (1 << i) ^ (1 << j)]); vals.append(np.full(len(k), J / 2))
    H = sparse.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(m, m)) + sparse.diags(diag)
    v = eigsh(H, k=1, which="SA")[1][:, 0]; p = v * v; I = np.zeros((n, n)); ent = lambda q: float(-sum(x * np.log(x) for x in q if x > 1e-15))
    for i in range(n):
        for j in range(i):
            c = b[:, i] * 2 + b[:, j]; q = [p[c == s].sum() for s in range(4)]; k = np.where(b[:, i] != b[:, j])[0]
            f = (v[k] * v[pos[states[k] ^ (1 << i) ^ (1 << j)]]).sum() / 2
            a, z = (q[1] + q[2]) / 2, np.hypot((q[1] - q[2]) / 2, f)
            I[i, j] = I[j, i] = max(0, ent([q[2] + q[3], q[0] + q[1]]) + ent([q[1] + q[3], q[0] + q[2]]) - ent([q[0], q[3], a + z, a - z]))
    return I, pts.astype(float)


def s3(n=20):
    rng = np.random.default_rng(53); out = {}
    for name, shape in (("chain", (16,)), ("sheet", (4, 4))):
        got, r = [], []
        for _ in range(n):
            I, pts = spins(rng, shape); p = rng.permutation(16); D = distances(I[np.ix_(p, p)]); got.append(dim(D))
            r.append(align(mds(D, 2)[0], np.c_[pts, np.zeros(16)][p][:, :2])[2])
        out[name] = dict(right=share(np.array(got) == len(shape)), shape_r=share(r), readings={str(k): got.count(k) for k in sorted(set(got))})
    return out, min(o["right"] for o in out.values()) >= .9 and min(o["shape_r"] for o in out.values()) >= .9


def local_dim(D, k=16):
    r = [dim(D[np.ix_(q, q)]) for q in (np.argsort(D[i])[:k + 1] for i in range(len(D)))]; return int(np.bincount(r).argmax())


def s4(n=20):
    rng = np.random.default_rng(54); out = {}
    for name, d in (("ring", 1), ("doughnut", 2), ("sphere", 2), ("closed_3d", 3)):
        new, old = [], []
        for _ in range(n):
            if name == "sphere":
                i = np.arange(144) + .5; z = 1 - i / 72; f = np.pi * (1 + 5 ** .5) * i; s = np.sqrt(1 - z * z); X = np.c_[s * np.cos(f), s * np.sin(f), z]
                H = hopping(rng, np.arccos(np.clip(X @ X.T, -1, 1)), np.sqrt(4 * np.pi / 144))
            else:
                H = lattice(dict(ring=(60,), doughnut=(12, 12), closed_3d=(6, 6, 6))[name], periodic=True)[0]
            J = rng.uniform(.8, 1.2, H.shape); H = H * (np.triu(J, 1) + np.triu(J, 1).T + np.eye(len(H))); p = rng.permutation(len(H))
            D = distances(mutual_information(ground_correlations(H[np.ix_(p, p)]))); new.append(local_dim(D)); old.append(dim(D))
        out[name] = dict(true=d, right=share(np.array(new) == d), readings={str(k): new.count(k) for k in sorted(set(new))}, old_reader={str(k): old.count(k) for k in sorted(set(old))})
    return out, min(o["right"] for o in out.values()) >= .9


# ---------- C: choices ----------
def step(a, rule):
    return ((rule >> (np.roll(a, 1, -1) * 4 + a * 2 + np.roll(a, -1, -1))) & 1).astype(np.uint8)


def c1(pages=20, changes=50, w=1001, rows=10000):
    rng = np.random.default_rng(61); base = rng.integers(0, 2, (pages, w), dtype=np.uint8); A = np.repeat(base[:, None], changes + 1, 1)
    for p in range(pages): A[p, np.arange(1, changes + 1), rng.choice(w, changes, replace=False)] ^= 1
    curve = []; marks = {1, 10, 30, 100, 300, 1000, 3000, 10000}; T = np.array([(110 >> k) & 1 for k in range(8)], np.uint8)
    for t in range(1, rows + 1):
        A = T[(np.roll(A, 1, -1) << 2) | (A << 1) | np.roll(A, -1, -1)]
        if t in marks: x = A[:, 1:] != A[:, :1]; curve.append([t, share(x.any(-1)), share(x)])
    return dict(share_that_matter=curve[-1][1], columns=["rows", "share_still_different", "share_of_page_changed"], curve=curve), curve[-1][1] >= .5


def classes():
    out = set()
    for r in range(256):
        b = [(r >> k) & 1 for k in range(8)]; m = [b[(k & 2) | ((k & 1) << 2) | (k >> 2)] for k in range(8)]
        val = lambda q: sum(x << k for k, x in enumerate(q)); neg = lambda q: [1 - q[7 - k] for k in range(8)]
        out.add(min(val(q) for q in (b, m, neg(b), neg(m))))
    return sorted(out)


def c2(w=121, rows=95, pages=5):
    rng = np.random.default_rng(62); base = rng.integers(0, 2, (pages, w), dtype=np.uint8); res = {}
    start = np.repeat(base[:, None], w + 1, 1); i = np.arange(w); start[:, i + 1, i] ^= 1
    for r in classes():
        A = start
        for _ in range(rows): A = step(A, r)
        res[r] = share((A[:, 1:] != A[:, :1]).any(-1))
    good = share(np.array(list(res.values())) >= .5)
    return dict(rules=len(res), share_of_rules=good, by_rule={str(k): round(v, 3) for k, v in res.items()}), good >= .5


def forget(w, eps, rows, rng, pages=50, rule=110):
    """Exact odds of every page, started from pages that differ in one cell. Returns the mean mark at each row."""
    N = 1 << w; s = np.arange(N); b = ((s[:, None] >> np.arange(w)) & 1).astype(np.uint8); nxt = (step(b, rule).astype(np.int64) << np.arange(w)).sum(1)
    st = rng.integers(0, N, pages); D = np.zeros((N, pages * w))              # difference of the two distributions
    for p in range(pages):
        for j in range(w): D[st[p], p * w + j] += 1; D[st[p] ^ (1 << j), p * w + j] -= 1
    M = sparse.csr_matrix((np.ones(N), (nxt, s)), shape=(N, N)); out = [1.]
    for _ in range(rows):
        D = M @ D
        for j in range(w):
            E = D.reshape(-1, 2, 1 << j, D.shape[1]); D = ((1 - eps) * E + eps * E[:, ::-1]).reshape(N, -1)
        out.append(float(np.abs(D).sum(0).mean() / 2))
    return out


def c3():
    rng = np.random.default_rng(63); m = forget(12, .01, 96, rng); bound = 0
    for _ in range(200):                                 # exact result: mark <= (1 - N d)^t
        N = rng.integers(2, 9); P = rng.dirichlet(np.ones(N) * .7, N); g = 1 - N * P.min(); u, v = np.eye(N)[:2]
        for t in range(1, 13): u, v = u @ P, v @ P; bound = max(bound, np.abs(u - v).sum() / 2 - g ** t)
    return dict(mark_at_96=m[95], mark_by_row=[round(x, 5) for x in m], worst_excess_over_bound=float(bound)), m[95] >= .1      # row 1 is the start


# ---------- H: hidden reality ----------
LIGHTS = ["D65", "A", "LED_B3", "F11", "F2", "HP1", "LED_RGB1", "F7", "LED_V1", "F12"]


def hidden():
    import private_worlds as W, luxpy as lx
    from luxpy.toolboxes import indvcmf as iv
    from scipy.optimize import linprog
    rng = np.random.default_rng(71); WL = W.WL; n = len(WL); eye = np.asarray(iv.cie2006cmfsEx(age=32, fieldsize=10, wl=WL, out="xyz"))[1:]
    munsell = W.table("Munsell1269.dat"); o = lx._IESTM3015["R"]["2696"]["1nm"]; objects = np.array([np.interp(WL, o[0], r) for r in o[1:]])
    lights = {k: W.light(k) for k in LIGHTS if k in lx._CIE_ILLUMINANTS}; diff = np.diff(np.eye(n), axis=0)
    look = lambda R, L: W.lab(R * L @ eye.T, eye @ L)
    def twin(r, use, tries):
        A = np.concatenate([eye * lights[k] for k in use]); A = A / A.sum(1)[:, None]; lim = max(.02, np.abs(np.diff(r)).max()); best = r
        for _ in range(tries):
            c = np.cos(np.linspace(0, 2 * np.pi * rng.uniform(1.5, 6), n) + rng.uniform(0, 2 * np.pi))
            s = linprog(-c, A_ub=np.r_[diff, -diff], b_ub=np.full(2 * n - 2, lim), A_eq=A, b_eq=A @ r, bounds=(0, 1), method="highs")
            if s.success and np.mean((s.x - r) ** 2) > np.mean((best - r) ** 2): best = s.x
        return best
    use = LIGHTS[:3]; T = np.array([twin(r, use, 8) for r in munsell]); rms = np.sqrt(np.mean((T - munsell) ** 2, 1))
    seen = np.max([W.de2000(look(munsell, lights[k]), look(T, lights[k])) for k in use], 0); ok = (seen < 1) & (rms >= .1)
    pick = rng.choice(len(munsell), 200, replace=False); sweep = []
    for m in range(1, len(lights) + 1):
        q = list(lights)[:m]; t = np.array([twin(munsell[i], q, 8) for i in pick]); e = np.sqrt(np.mean((t - munsell[pick]) ** 2, 1))
        sweep.append([m, 3 * m, share(e >= .1), float(np.median(e))])
    h1 = dict(share=share(ok), median_rms=float(np.median(rms)), largest_visible_difference=float(seen.max()), lights=use,
              sweep_columns=["lights", "signals", "share_with_twin", "median_rms"], sweep=sweep, sweep_lights=list(lights))
    allR = np.r_[objects, munsell]; LAB = look(allR, lights["D65"]); has, best = [], []
    for i in range(len(allR)):
        near = np.where(np.abs(LAB - LAB[i]).max(1) < 6)[0]; near = near[near != i]
        near = near[W.de2000(np.broadcast_to(LAB[i], (len(near), 3)), LAB[near]) < 1] if len(near) else near
        e = np.sqrt(np.mean((allR[near] - allR[i]) ** 2, 1)) if len(near) else np.array([0.])
        has.append(len(near) > 0); best.append(e.max())
    best = np.array(best); has = np.array(has); j = int(np.argmax(best))
    h2 = dict(share=share(best >= .05), surfaces=len(allR), share_with_any_lookalike=share(has), share_of_those_that_differ=share(best[has] >= .05), largest_rms=float(best.max()))
    return (h1, share(ok) >= .95), (h2, h2["share"] >= .1)


# ---------- K: is time a dimension? ----------
def k1():
    e = {k: v for k, v in F.d1()[0].items() if isinstance(v, dict)}
    # Alvager 1964: light sent forward by particles at v = 0.99975 c travelled at 2.9977 +- 0.0004 (10^10 cm/s).
    # Velocity addition w = (c + v)/(1 + kappa v/c).
    b, w, s = .99975, 2.9977 / 2.99792458, .0004 / 2.99792458; kap = lambda b, w: ((1 + b) / w - 1) / b
    e["light_from_pions_1964"] = dict(speed="0.99975 c", kappa=kap(b, w), se=float(np.hypot(kap(b, w - s) - kap(b, w), kap(b - .00025, w) - kap(b, w))))
    # Frisch & Smith 1963: muons falling through the air lived 8.8 +- 0.8 times longer.
    k = lambda b, g: (1 - g ** -2) / b ** 2; b, g = .992, 8.8
    e["mountain_muons_1963"] = dict(speed="0.992 c", kappa=k(b, g), se=float(np.hypot(k(b - .004, g) - k(b, g), k(b, g + .8) - k(b, g))))
    # Ayres 1971: lifetime at rest worked out from flight with Einstein's factor at 0.92 c, 26.02 +- 0.04 ns; measured at rest, 26.033.
    b, r = .92, 26.033 / 26.02; s = .04 / 26.02                          # clock rate in flight = sqrt(1-b^2) * r
    e["pions_1971"] = dict(speed="0.92 c", kappa=(1 - (1 - b * b) * r * r) / b ** 2, se=(1 - b * b) / b ** 2 * 2 * s)
    v = np.array([[o["kappa"], o["se"]] for o in e.values()]); w = v[:, 1] ** -2.; m = (v[:, 0] * w).sum() / w.sum(); c = (((v[:, 0] - m) / v[:, 1]) ** 2).sum()
    p = float(chi2.sf(c, len(v) - 1))
    return dict(experiments=e, common=float(m), chi2=float(c), p=p), bool((v[:, 0] / v[:, 1] >= 5).all() and p >= .01)


# ---------- M: reading time ----------
def tally(q, n, want):
    return dict(right=q.count(want) / n, readings={("none" if x is None else f"{x[0]}+{x[1]}"): q.count(x) for x in sorted(set(q), key=str)})


def m1(W, n=40):
    rng = np.random.default_rng(81); o = tally([F.read(F.events(rng, W, noise=.3)[1]) for _ in range(n)], n, (3, 1)); return o, o["right"] >= .9


def field_2d(L=1024):
    """The same field with two directions of space. Returns W(t, x, y)."""
    s = 4 * np.sin(np.pi * np.fft.fftfreq(L)) ** 2; om = np.sqrt(s[:, None] + s[None]); z = om == 0; om[z] = 1
    damp = np.exp(-F.EPS * om) / (2 * om); damp[z] = 0
    return np.array([np.fft.ifft2(damp * np.exp(-1j * om * t))[:F.BOX + 1, :F.BOX + 1] for t in range(F.BOX + 1)])


def guess(w):
    """Try each number of dimensions; keep the one whose own answer adds up."""
    best = None
    for D in (3, 4, 5, 6):
        with np.errstate(divide="ignore", invalid="ignore"): S = np.real(w ** (-2 / (D - 2)))
        np.fill_diagonal(S, 0); e = np.abs(F.gram(S)[0]); r = F.read(S); left = e[e < e.max() / 4].sum() / e.sum()
        if sum(r) == D and (best is None or left < best[0]): best = (left, r)
    return best and best[1]


def m2(W, n=40):
    rng = np.random.default_rng(82); out = {}; W2 = field_2d()
    for name, k, want in (("world_2+1", 2, (2, 1)), ("world_3+1", 3, (3, 1))):
        q = []
        for _ in range(n):
            X = np.unique(rng.integers(0, F.BOX + 1, (F.EVENTS, k + 1)), axis=0); X = X[rng.permutation(len(X))]; d = np.abs(X[:, None] - X[None])
            w = (W2 if k == 2 else W)[tuple(np.moveaxis(d, -1, 0))] * np.exp(.1 * F.sym(rng, len(X))); q.append(guess(w))
        out[name] = tally(q, n, want)
    return out, min(o["right"] for o in out.values()) >= .9


def m3(W, n=40):
    rng = np.random.default_rng(83); q = []
    for _ in range(n):
        X, S = F.events(rng, W); a = 1 / (1 - X[:, 0] / (2 * F.BOX)); q.append(F.read(S * np.outer(a, a)))     # W -> W/(a a')
    o = tally(q, n, (3, 1)); return o, o["right"] >= .9


def m4(n=40, mass=.1):
    keep = F.OM; F.OM = np.sqrt(np.where(np.isfinite(keep), keep, 0) ** 2 + mass ** 2); W = F.correlations(); F.OM = keep
    rng = np.random.default_rng(84); o = tally([F.read(F.events(rng, W)[1]) for _ in range(n)], n, (3, 1)); return dict(mass=mass, **o), o["right"] >= .9


def main():
    res = {}
    def put(k, r): res[k] = dict(verdict="PASS" if r[1] else "FAIL", **{str(a): b for a, b in r[0].items()}); print(k, json.dumps(res[k])[:1500], flush=True)
    put("K1", k1())
    for k, f in dict(S1=s1, S2=s2, S3=s3, S4=s4, C1=c1, C2=c2, C3=c3).items(): put(k, f())
    a, b = hidden(); put("H1", a); put("H2", b)
    W = F.correlations(); put("M1", m1(W)); put("M2", m2(W)); put("M3", m3(W)); del W; put("M4", m4())
    (OUT / "harder.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
