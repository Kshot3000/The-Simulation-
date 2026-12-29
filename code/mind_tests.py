"""Round 2 tests of The Inner Simulation: consciousness and meaning. The pass
rules were written, and committed to the repository, before the first run.

EXACT RESULTS (theorems, only checked here; not counted as tests)
E1 BEHAVIOR CANNOT SETTLE EXPERIENCE. A looped machine and a loop-free one give
   identical outputs for every input, though one is integrated and one is not.
E2 A SOUL THAT MATTERS LEAVES A GAP. If behavior depends on a signal Z beyond
   the brain state X, then I(behavior; Z | X) > 0, and about 28.4/I trials (I in
   bits) reveal it at five sigma with 90% power. If the information is 0, no
   experiment on brain and behavior can ever show it.
E3 BLIND SPOT FOR THE SELF. A part cannot hold a distinct record of every state
   of the whole that contains it.
E4 FACTS DO NOT FIX A PURPOSE. In one fixed world, every way of living is the
   single best one for some goal.

TESTS (outcome not known in advance)
M1 IS THE RENDERER THE EXPERIENCER? Claim: systems that render the world better
   are more integrated ("integration" = information lost at the weakest one-way
   cut, a simplified version of the quantity in integrated information theory).
   300 random 5-part noisy networks watch a hidden 2-bit world.
   PASS if the rank correlation of rendering and integration is >= 0.5.
M2 DOES A CHOICE LEAVE A MARK THAT LASTS? Flip one of 12 quantum parts, then
   let a chaotic chain run. The mark is how well the two histories can be told
   apart (trace distance: 1 = perfectly, 0 = not at all). 20 random starts.
   (a) PASS if the whole chain keeps the mark >= 0.99 at all times.
   (b) PASS if at late times (t = 20 to 40) the best single part still shows a
       mark >= 0.1 on average.

Expectations, stated in advance: M2(a) must pass, because closed quantum systems
lose nothing; it checks the code. M1 and M2(b) could go either way.
"""
import itertools, json, pathlib
import numpy as np
from scipy.sparse import csr_matrix, identity, kron
from scipy.sparse.linalg import expm_multiply
from scipy.stats import norm, spearmanr
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets/data"
LOG = lambda x: np.log2(np.clip(x, 1e-300, None))


def bern_kl(p, q):
    return p * (LOG(p) - LOG(q)) + (1 - p) * (LOG(1 - p) - LOG(1 - q))


def integration(P):
    """P[x, i] = chance part i is on next, given present state x (all states
    equally likely). Smallest information lost, in bits, by cutting A -> B."""
    n = P.shape[1]; idx = np.arange(2 ** n); best = np.inf
    for a in range(1, 2 ** n - 1):
        rest = idx & ~a; B = [i for i in range(n) if not a >> i & 1]
        cut = np.array([np.bincount(rest, P[:, i], 2 ** n) for i in B]) / np.bincount(rest, minlength=2 ** n).clip(1)
        best = min(best, sum(bern_kl(P[:, i], cut[k][rest]).mean() for k, i in enumerate(B)))
    return float(best)


# ---------- exact results ----------
def e1(T=12):
    """Three-part loop x1' = u xor x3, x2' = x1, x3' = x2, read at x3, against a
    delay line that never feeds back."""
    P = np.zeros((8, 3)); outs = []
    for x in range(8):
        b = [x >> i & 1 for i in range(3)]
        P[x] = [b[2], b[0], b[1]]                 # input held at 0
    same = 0
    for u in itertools.product((0, 1), repeat=T):
        x = [0, 0, 0]; loop = []; line = [0] * T; free = []
        for ut in u:
            x = [ut ^ x[2], x[0], x[1]]; loop.append(x[2])
            line = [ut] + line[:-1]; free.append(sum(line[2::3]) % 2)
        same += loop == free
    # Loop-free: the read-out feeds nothing, so cutting read-out -> rest loses 0.
    return dict(input_sequences=2 ** T, identical=same, integration_loop=integration(P), integration_loop_free=0.0)


def e2(reps=4000):
    rng = np.random.default_rng(2); h = lambda p: -(p * LOG(p) + (1 - p) * LOG(1 - p)); rows = []
    lam = (5 + norm.ppf(.9)) ** 2
    for eps in (.05, .02, .01):                   # signal shifts a coin-flip choice by eps
        I = float(1 - h(.5 + eps)); n = int(np.ceil(lam / (2 * np.log(2) * I)))
        k0 = rng.binomial(n // 2, .5 + eps, reps); k1 = rng.binomial(n // 2, .5 - eps, reps); m = n // 2
        p = (k0 + k1) / (2 * m); z = (k0 - k1) / m / np.sqrt(2 * p * (1 - p) / m)
        rows.append(dict(shift=eps, bits=I, trials=n, power=float(np.mean(z > 5))))
    return dict(constant=float(lam / (2 * np.log(2))), rows=rows)


def e3():
    """Every map from 4 states of a whole to 2 states of a part: none is one-to-one."""
    whole, part = 4, 2
    good = sum(len(set(m)) == whole for m in itertools.product(range(part), repeat=whole))
    return dict(maps=part ** whole, complete_self_records=good)


def e4(S=4, A=3, g=.9):
    rng = np.random.default_rng(4); T = rng.dirichlet(np.ones(S), (S, A)); ok = 0; margin = []
    for pol in itertools.product(range(A), repeat=S):
        r = np.zeros((S, A)); r[np.arange(S), pol] = 1; V = np.zeros(S)
        for _ in range(600): V = (r + g * T @ V).max(1)
        Q = np.sort(r + g * T @ V, 1); gap = float((Q[:, -1] - Q[:, -2]).min())
        ok += tuple((r + g * T @ V).argmax(1)) == pol and gap > 1e-6; margin.append(gap)
    return dict(ways_of_living=A ** S, uniquely_best_for_some_goal=ok, smallest_margin=min(margin))


# ---------- M1 ----------
SPIN = np.array([[(x >> i & 1) * 2 - 1 for i in range(5)] for x in range(32)], float)
USP = np.array([[(u >> i & 1) * 2 - 1 for i in range(2)] for u in range(4)], float)


def network(rng):
    J = rng.normal(size=(5, 5)) * (rng.random((5, 5)) < rng.uniform(.2, 1)) * rng.uniform(0, 2)
    return J, rng.normal(size=(5, 2)), rng.normal(size=5) * .5


def measure(net, flip=.1, noise=.2):
    J, K, b = net
    p = 1 / (1 + np.exp(-1.5 * (SPIN @ J.T + b)[:, None, :] - 1.5 * (USP @ K.T)[None]))   # x, u, part
    phi = integration_u(p)
    f = np.array([[1 - flip, flip], [flip, 1 - flip]]); W = np.kron(f, f)
    e = np.array([[1 - noise, noise], [noise, 1 - noise]]); E = np.kron(e, e)
    bits = (SPIN + 1) / 2
    X = np.prod(np.where(bits[None, None] > 0, p[:, :, None], 1 - p[:, :, None]), -1)      # x, u, x'
    M = np.einsum("wv,vu,xuy->wxvy", W, E, X).reshape(128, 128)
    pi = np.full(128, 1 / 128)
    A = np.vstack([M.T - np.eye(128), np.ones(128)]); pi = np.linalg.lstsq(A, np.r_[np.zeros(128), 1], rcond=None)[0]
    q = pi.reshape(4, 32).clip(0); q /= q.sum(); return float(np.sum(q * (LOG(q) - LOG(q.sum(1, keepdims=True) * q.sum(0))))), phi


def integration_u(p):
    """As integration(), averaged over the four inputs before taking the weakest cut."""
    idx = np.arange(32); best = np.inf
    for a in range(1, 31):
        rest = idx & ~a; B = [i for i in range(5) if not a >> i & 1]; loss = 0
        cnt = np.bincount(rest, minlength=32).clip(1)
        for u in range(4):
            for i in B:
                loss += bern_kl(p[:, u, i], (np.bincount(rest, p[:, u, i], 32) / cnt)[rest]).mean() / 4
        best = min(best, loss)
    return float(best)


def m1(n=300):
    rng = np.random.default_rng(1); r = np.array([measure(network(rng)) for _ in range(n)])
    rho, p = spearmanr(r[:, 0], r[:, 1])
    boot = [spearmanr(*r[rng.integers(0, n, n)].T)[0] for _ in range(1000)]
    return dict(networks=n, rank_correlation=float(rho), p_value=float(p), interval95=np.percentile(boot, [2.5, 97.5]).tolist(),
                points=np.round(r, 4).tolist()), bool(rho >= .5)


# ---------- M2 ----------
def chain(n, g=(5 ** .5 + 5) / 8, h=(5 ** .5 + 1) / 4):
    """Mixed-field Ising chain, a standard chaotic model (Kim & Huse 2013)."""
    X, Z = csr_matrix([[0, 1.], [1, 0]]), csr_matrix([[1., 0], [0, -1]])
    op = lambda o, i: kron(kron(identity(2 ** i), o), identity(2 ** (n - i - 1)), "csr")
    z = [op(Z, i) for i in range(n)]
    return sum(g * op(X, i) + h * z[i] for i in range(n)) + sum(z[i] @ z[i + 1] for i in range(n - 1))


def distinct(a, b, n, i, k):
    """Trace distance between two pure states seen only on parts i..i+k-1."""
    f = lambda v: np.moveaxis(v.reshape(2 ** i, 2 ** k, -1), 1, 0).reshape(2 ** k, -1)
    A, B = f(a), f(b)
    if k <= n - k: w = np.linalg.eigvalsh(A @ A.conj().T - B @ B.conj().T)
    else:
        M = np.hstack([A, B]); G = M.conj().T @ M; G[A.shape[1]:] *= -1; w = np.linalg.eigvals(G)
    return float(np.abs(w).sum() / 2)


def m2(n=12, runs=20, site=5):
    rng = np.random.default_rng(12); H = -1j * chain(n).astype(complex)
    early, late = np.arange(0, 20, .5), np.arange(20, 41, 2.); times = np.r_[early, late]
    heat = np.zeros((len(times), n)); size = np.zeros(n); whole = []; best = []; first = None
    for r in range(runs):
        s = rng.normal(size=(n, 2)) + 1j * rng.normal(size=(n, 2)); s /= np.linalg.norm(s, axis=1, keepdims=True)
        t = s.copy(); t[site] = [-s[site][1].conj(), s[site][0].conj()]
        V = np.zeros((2 ** n, 2), complex)
        for c, q in enumerate((s, t)):
            v = np.ones(1, complex)
            for x in q: v = np.kron(v, x)
            V[:, c] = v
        now = 0.; mine = np.zeros((len(times), n))
        for j, tm in enumerate(times):
            if tm > now: V = expm_multiply(H * (tm - now), V); now = tm
            a, b = V[:, 0], V[:, 1]
            whole.append(float(np.sqrt(max(0, 1 - abs(np.vdot(a, b)) ** 2))))
            mine[j] = [distinct(a, b, n, i, 1) for i in range(n)]
            if tm in (20, 30, 40):
                for k in range(1, n + 1):
                    size[k - 1] += np.mean([distinct(a, b, n, i, k) for i in range(n - k + 1)]) / (3 * runs)
        heat += mine / runs; best.append(mine[times >= 20].max(1).mean())
        if first is None: first = mine
    return dict(parts=n, runs=runs, whole_min=min(whole), best_single_part_late=float(np.mean(best)), best_single_part_sd=float(np.std(best)),
                mean_single_part_late=float(heat[times >= 20].mean()), by_piece_size=size.tolist(),
                times=times.tolist(), heat=np.round(heat, 4).tolist()), (min(whole) >= .99, bool(np.mean(best) >= .1))


if __name__ == "__main__":
    res = dict(E1=e1(), E2=e2(), E3=e3(), E4=e4())
    for k, v in res.items(): print(k, v)
    d, ok = m1(); res["M1"] = dict(verdict="PASS" if ok else "FAIL", **d); print("M1", res["M1"]["verdict"], d["rank_correlation"], d["interval95"])
    d, (a, b) = m2(); res["M2"] = dict(verdict_a="PASS" if a else "FAIL", verdict_b="PASS" if b else "FAIL", **d)
    print("M2", res["M2"]["verdict_a"], res["M2"]["verdict_b"], {k: v for k, v in d.items() if k not in ("heat", "times")})
    (OUT / "mind.json").write_text(json.dumps(res, indent=1))
    keep = [i for i, t in enumerate(d["times"]) if t < 20]
    (OUT / "mind.js").write_text("window.MIND=" + json.dumps(dict(heat=[d["heat"][i] for i in keep], dt=.5, size=[round(x, 4) for x in d["by_piece_size"]],
        nets=res["M1"]["points"]), separators=(",", ":")) + ";\n")
