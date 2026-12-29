"""Pass rules for "What time costs", committed before the first run.

Setting: a still universe |Psi> = N^-1/2 sum_t |t>|psi_t>. An observer inside
holds the system, not the clock, and guesses the clock reading.
  advantage  A   = (best chance of guessing right) / (chance with no information)
  entanglement   2^EN, with EN the logarithmic negativity between clock and system

Derived by hand BEFORE these tests, so T1 and T2 only check algebra and code:
  Ceiling: steady clock, leaky or not, any set of readings: A <= 2^EN.
  Exact:   steady clock, nothing leaked, full cycle:        A  = 2^EN.
  Floor:   any history at all, nothing leaked:              A >= 2^EN.
Also known beforehand: the same law with ordinary entanglement entropy is false
(energy weights 0.9, 0.1 and two readings give A = 1.6 and 2^entropy = 1.38).

T1 PASS if in 200 random steady universes an independent optimiser gives
   |A / 2^EN - 1| < 1e-4 when nothing leaks, and A <= 2^EN (1 + 1e-4) for random
   subsets of readings.
T2 PASS if in 200 random unsteady histories A >= 2^EN (1 - 1e-4).

Not known beforehand. These can really fail:
T3 SLICE. Watch only an unbroken stretch of the clock's cycle, and use the
   entanglement of that stretch. PASS if A is within 5% of 2^EN in at least 90%
   of 300 random cases.
T4 LEAK. Part of the universe is out of reach, so the system starts mixed, with
   3 to 6 levels. PASS if A is within 5% of 2^EN in at least 90% of 300 cases.
"""
import json, pathlib, warnings
import cvxpy as cp
import numpy as np

OUT = pathlib.Path(__file__).with_name("results.json")
rng = np.random.default_rng(1983)


def root(x, power):
    w, v = np.linalg.eigh((x + x.conj().T) / 2)
    return (v * np.maximum(w, 1e-13 * w[-1]) ** power) @ v.conj().T


def best_guess(states):
    """Optimal chance of naming which state you hold. The answer is bracketed:
    each solver run is repaired into a valid measurement (a floor) and a valid
    dual matrix (a ceiling), and the two must meet to 1 part in 10,000."""
    d, m = len(states[0]), len(states)
    low, high = 0, 1
    for tol in (1e-8, 1e-10, 1e-12, 1e-6):
        Y = cp.Variable((d, d), hermitian=True)
        cons = [Y - r / m >> 0 for r in states]
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            try:
                cp.Problem(cp.Minimize(cp.real(cp.trace(Y))), cons).solve(
                    solver=cp.CLARABEL, tol_gap_abs=tol, tol_gap_rel=tol, tol_feas=tol, max_iter=500)
            except cp.SolverError:
                continue
        if Y.value is None:
            continue
        for eps in (0, 1e-10, 1e-8, 1e-6):     # ceiling: scale Y until it dominates every state
            y = Y.value + eps * np.eye(d); R = root(y, -.5)
            if np.linalg.eigvalsh(y)[0] > 0:
                high = min(high, np.trace(y).real * max(np.linalg.eigvalsh(R @ r @ R)[-1] for r in states) / m)
        for flip in (False, True):             # floor: normalise the duals into a measurement
            M = [c.dual_value.conj() if flip else c.dual_value for c in cons]
            M = [root(x, 1) for x in M]
            R = root(sum(M), -.5)
            low = max(low, sum(np.trace(R @ x @ R @ r).real for x, r in zip(M, states)) / m)
        if high - low < 1e-6 * low:
            break
    assert -1e-7 < high - low < 1e-4 * low, (high, low)
    return (high + low) / 2


def two_to_EN(joint, m, d):
    """||rho^(T_system)||_1 for a clock (m) x system (d) state."""
    r = joint.reshape(m, d, m, d).transpose(0, 3, 2, 1).reshape(m * d, m * d)
    return float(np.abs(np.linalg.eigvalsh(r)).sum())


def pure_joint(psis):
    v = np.concatenate(psis) / np.sqrt(len(psis))
    return np.outer(v, v.conj())


def steady(rho0, E, N, ts):
    """Joint clock-system state and the list of system states at readings ts."""
    U = [np.diag(np.exp(-2j * np.pi * E * t / N)) for t in ts]
    m, d = len(ts), len(E)
    J = np.zeros((m * d, m * d), complex)
    for a in range(m):
        for b in range(m):
            J[a*d:a*d+d, b*d:b*d+d] = U[a] @ rho0 @ U[b].conj().T / m
    return J, [u @ rho0 @ u.conj().T for u in U]


def ket(p):
    a = np.sqrt(p) * np.exp(2j * np.pi * rng.random(len(p)))
    return np.outer(a, a.conj())


def weights(d):
    return rng.dirichlet(np.ones(d) * rng.uniform(.2, 3))


def mixed(d):
    k = int(rng.integers(2, d + 1))
    g = rng.normal(size=(d, k)) + 1j * rng.normal(size=(d, k))
    r = g @ g.conj().T
    return r / np.trace(r).real


def summary(x):
    x = np.array(x)
    return dict(n=len(x), min=float(x.min()), median=float(np.median(x)), max=float(x.max()),
                within_5pct=float(np.mean(np.abs(x - 1) <= .05)))


def main():
    res = {}
    full, sub = [], []
    for _ in range(200):
        d, N = int(rng.integers(2, 6)), 12
        E = rng.choice(N, d, replace=False); r0 = ket(weights(d))
        J, S = steady(r0, E, N, range(N)); e = two_to_EN(J, N, d)
        full.append(N * best_guess(S) / e)
        ts = rng.choice(N, int(rng.integers(2, N)), replace=False)
        sub.append(len(ts) * best_guess([S[t] for t in ts]) / e)
    res["T1"] = dict(full=summary(full), subsets=summary(sub),
                     passed=bool(max(abs(np.array(full) - 1)) < 1e-4 and max(sub) <= 1 + 1e-4))
    fl = []
    for _ in range(200):
        d, m = int(rng.integers(2, 6)), int(rng.integers(2, 13))
        psis = []
        for _ in range(m):
            v = rng.normal(size=d) + 1j * rng.normal(size=d) + rng.uniform(0, 4) * np.eye(d)[0]
            psis.append(v / np.linalg.norm(v))
        fl.append(m * best_guess([np.outer(v, v.conj()) for v in psis]) / two_to_EN(pure_joint(psis), m, d))
    res["T2"] = dict(floor=summary(fl), passed=bool(min(fl) >= 1 - 1e-4))
    sl, rows = [], []
    for _ in range(300):
        d, N = int(rng.integers(2, 7)), 64
        E = rng.choice(N, d, replace=False); L = int(rng.integers(4, 33))
        J, S = steady(ket(weights(d)), E, N, range(L)); e = two_to_EN(J, L, d); a = L * best_guess(S)
        sl.append(a / e); rows.append([round(e, 4), round(a, 4), L, d])
    res["T3"] = dict(slice=summary(sl), passed=bool(np.mean(np.abs(np.array(sl) - 1) <= .05) >= .9), rows=rows)
    lk, rows = [], []
    for _ in range(300):
        d, N = int(rng.integers(3, 7)), 8
        E = rng.choice(N, d, replace=False)
        J, S = steady(mixed(d), E, N, range(N)); e = two_to_EN(J, N, d); a = N * best_guess(S)
        lk.append(a / e); rows.append([round(e, 4), round(a, 4), d])
    res["T4"] = dict(leak=summary(lk), passed=bool(np.mean(np.abs(np.array(lk) - 1) <= .05) >= .9), rows=rows)
    OUT.write_text(json.dumps(res))
    for k, v in res.items():
        print(k, "PASS" if v["passed"] else "FAIL", {a: b for a, b in v.items() if a not in ("rows", "passed")})


if __name__ == "__main__":
    main()
