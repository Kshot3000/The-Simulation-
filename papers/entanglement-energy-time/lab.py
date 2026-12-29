"""A test someone could run: pass rules, committed before the first run.

Clock: N equally spaced levels n. System: a qubit. The prepared state is
|Psi> = sum_n |n> (x) c_n. Reading t of the clock is the measurement direction
|t> ~ sum_n exp(+2 pi i n t / T)|n>, so the system seen at t is psi(t) = sum_n c_n exp(-2 pi i n t / T).
Measured quantities:
  A   = 2 x the chance of telling two chosen moments apart by measuring the system;
  2^E = (Tr sqrt(rho_C))^2 from tomography of the clock alone. This counts the clock's
        entanglement with everything else, so noise can only be to the test's disadvantage.
A steady clock obeys A <= 2^E (What Time Costs, Theorem 5). A clock that waits need not.
So the witness is W = A - 2^E, and W > 0 rules out every steady clock.

Derived by hand beforehand: three levels, c_0 = (1,0)/sqrt 2, c_+1 = (1,1)/sqrt 8,
c_-1 = (-1,1)/sqrt 8 has equally likely readings, moments at 0 and T/2 that are perfectly
distinct, A = 2 and 2^E = 1 + sqrt(3)/2 = 1.866, so W = 0.134.

White noise: the state is v |Psi><Psi| + (1-v) I/(2N). v* = least v with W > 0.
L1 PASS if a search over all three-level states with equal readings finds no larger W than
   0.134 at v = 1 (within 0.001): the hand-made state is the best with three levels.
L2 (guess) PASS if some state with N <= 5 levels has v* below 0.95.
L3 (check) PASS if every state found obeys the closed-loop form of Theorem 3 (within 1e-3 in 2^E).
L4 (check) PASS if 20,000 random steady clocks with random noise never give W > 1e-9.
"""
import json, pathlib, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import minimize, brentq
from clock import law

sq = lambda r: np.sqrt(np.clip(np.linalg.eigvalsh(r), 0, None)).sum() ** 2


def look(c, tau, v=1.):
    """Witness, 2^E, A for the state c (N x 2), moments at 0 and tau (in turns), visibility v."""
    N = len(c); n = np.arange(N); a, b = c.sum(0), (c * np.exp(-2j * np.pi * n * tau)[:, None]).sum(0)
    ra, rb = (v * np.outer(p, p.conj()) + (1 - v) * np.eye(2) / 2 for p in (a / np.linalg.norm(a), b / np.linalg.norm(b)))
    A = 1 + abs(np.linalg.eigvalsh(ra - rb)).sum() / 2; E2 = sq(v * c.conj() @ c.T + (1 - v) * np.eye(N) / N)
    return A - E2, E2, A


def threshold(c, tau):
    f = lambda v: look(c, tau, v)[0]
    return brentq(f, .3, 1) if f(1.) > 0 > f(.3) else 1.


def unpack(x, N): c = (x[:2 * N] + 1j * x[2 * N:4 * N]).reshape(N, 2); return c / np.linalg.norm(c), x[-1]


def uneven(c): return np.array([(c[:-k].conj() * c[k:]).sum() for k in range(1, len(c))])     # zero when all readings are equally likely


def search(job):
    N, v, seed = job; rng = np.random.default_rng([N, int(1000 * v), seed]); x = np.r_[rng.normal(size=4 * N), rng.uniform(.2, .5)]
    cons = dict(type="eq", fun=lambda x: (lambda u: np.r_[u.real, u.imag])(uneven(unpack(x, N)[0])))
    f = lambda x: -look(*unpack(x, N), v)[0]
    for _ in range(3): o = minimize(f, x, method="SLSQP", constraints=[cons], options=dict(maxiter=400, ftol=1e-12)); x = o.x
    c, tau = unpack(x, N); bad = float(abs(uneven(c)).max())
    if bad > 1e-6: return None
    p = (abs(c) ** 2).sum(1); n = np.arange(N); y = 2 * np.pi * np.sqrt((p * n ** 2).sum() - (p * n).sum() ** 2); W, E2, A = look(c, tau)
    return dict(N=N, v=v, W=float(W), W_v=float(-f(x)), twoE=float(E2), A=float(A), tau=float(tau % 1), y=float(y), vstar=float(threshold(c, tau)), c=[[[float(z.real), float(z.imag)] for z in r] for r in c])


def steady(seed):
    rng = np.random.default_rng(seed); top = -np.inf
    for _ in range(5000):
        N = int(rng.integers(2, 7)); k = rng.permutation(N)[:2]; c = np.zeros((N, 2), complex); U = np.linalg.qr(rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))[0]
        q = rng.uniform(.02, .98); c[k[0]] = np.sqrt(q) * U[0]; c[k[1]] = np.sqrt(1 - q) * U[1]
        top = max(top, look(c, rng.uniform(0, 1), rng.uniform(0, 1))[0])
    return float(top)


if __name__ == "__main__":
    s8 = np.sqrt(8); hand = np.array([[-1 / s8, 1 / s8], [np.sqrt(.5), 0], [1 / s8, 1 / s8]], complex)
    jobs = [(N, v, s) for N in (3, 4, 5, 7) for v in (1., .92) for s in range(24 if N < 7 else 10)]
    with ProcessPoolExecutor(4) as ex: rows = [r for r in ex.map(search, jobs) if r]; top = max(ex.map(steady, range(4)))
    best = {N: max((r for r in rows if r["N"] == N and r["v"] == 1.), key=lambda r: r["W"]) for N in (3, 4, 5, 7)}
    tough = {N: min((r for r in rows if r["N"] == N), key=lambda r: r["vstar"]) for N in (3, 4, 5, 7)}
    # Theorem 3 needs perfectly distinct moments; for others use the angle reached
    slack = []
    for r in rows:
        th = np.arcsin(np.clip(r["A"] - 1, 0, 1))
        if r["W"] > 0: slack.append(r["twoE"] - law(r["y"], th=th, trips=2))
    h = look(hand, .5); out = dict(L1=best[3]["W"] <= h[0] + 1e-3, L2=min(tough[N]["vstar"] for N in (3, 4, 5)) < .95, L3=min(slack) > -1e-3, L4=top < 1e-9)
    pathlib.Path(__file__).with_name("lab.json").write_text(json.dumps(dict(passed={k: bool(v) for k, v in out.items()}, hand=dict(W=h[0], twoE=h[1], A=h[2], vstar=threshold(hand, .5)), steady_max=top, slack=float(min(slack)), best=best, tough=tough)))
    print({k: bool(v) for k, v in out.items()}, "hand", h, threshold(hand, .5), "steady", top, "slack", min(slack))
    for N in best: print(N, [{k: round(q[N][k], 4) for k in ("W", "twoE", "A", "tau", "y", "vstar")} for q in (best, tough)], round(law(best[N]["y"], trips=2), 4))
