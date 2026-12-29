"""Do space and time end together? Pass rules, committed before the first run.

Setting: a still and uniform universe. A clock AND a ruler (readings t and x) are
entangled with a system whose levels carry energy E and momentum k. Someone who
holds the system guesses when, where, or both. Advantage = best chance of being
right / chance of a blind guess. For a pure state with weights p(E,k):
  both:             A_tx = (sum over (E,k) of sqrt p(E,k))^2 = 2^(log negativity)
  when, place known: A_t = (sum over E of sqrt p(E))^2
  where, time known: A_x = (sum over k of sqrt p(k))^2

Derived by hand beforehand, so S1 only checks algebra and code:
  max(A_t, A_x) <= A_tx, so with no entanglement space and time end together.
  Either can end alone: two momenta with one energy give space without time, and
  two energies with one momentum give time without space.
  A_tx can exceed A_t * A_x for specially chosen weights.

S1 PASS if an independent optimiser matches all three formulas to 1e-4 in 60
   random universes on a 4 x 4 grid of readings.
Not known beforehand:
S2 PASS if A_tx <= A_t * A_x in at least 95% of 20,000 random weightings
   (Dirichlet, random concentration, grids from 2 x 2 to 8 x 8).
S3 The same rule for 5,000 random states of a relativistic field: zero to three
   particles on a ring, momenta -3..3, random mass, energies rounded to a grid.
S4 SPACE FIRST? For those field states, PASS if A_x >= A_t in at least 95%.
"""
import itertools, json, pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
rng = np.random.default_rng(1908)


def advantages(p):
    """p[E, k] -> A_tx, A_t, A_x"""
    return tuple(float(np.sqrt(q).sum() ** 2) for q in (p, p.sum(1), p.sum(0)))


def s1(n=60, N=4):
    from tests import best_guess
    err = 0
    for _ in range(n):
        d = int(rng.integers(2, 6)); c = rng.choice(N * N, d, replace=False); E, k = c // N, c % N
        w = rng.dirichlet(np.ones(d)); a = np.sqrt(w) * np.exp(2j * np.pi * rng.random(d))
        p = np.zeros((N, N)); p[E, k] = w
        def run(readings):
            S = [a * np.exp(-2j * np.pi * (E * t - k * x) / N) for t, x in readings]
            return len(S) * best_guess([np.outer(v, v.conj()) for v in S])
        got = (run(list(itertools.product(range(N), repeat=2))), run([(t, 1) for t in range(N)]), run([(2, x) for x in range(N)]))
        err = max(err, max(abs(g / f - 1) for g, f in zip(got, advantages(p))))
    return dict(worst_error=err, passed=bool(err < 1e-4))


def s2(n=20000):
    r = []
    for _ in range(n):
        s = rng.integers(2, 9, 2)
        j, t, x = advantages(rng.dirichlet(np.ones(s.prod()) * 10 ** rng.uniform(-2, 1)).reshape(s))
        r.append(j / (t * x))
    return np.array(r)


def field(n=5000):
    modes, out = range(-3, 4), []
    for _ in range(n):
        m = rng.uniform(.2, 3); w = {k: int(round(4 * np.sqrt(k * k + m * m))) for k in modes}
        most = int(rng.integers(1, 4))
        states = [c for q in range(most + 1) for c in itertools.combinations_with_replacement(modes, q)]
        prob = rng.dirichlet(np.ones(len(states)) * 10 ** rng.uniform(-2, 1))
        Es, ks = [sum(w[k] for k in c) for c in states], [sum(c) + 9 for c in states]
        p = np.zeros((max(Es) + 1, 19)); np.add.at(p, (Es, ks), prob)
        out.append(advantages(p))
    return np.array(out)


def main():
    a, b, f = s1(), s2(), field()
    r = f[:, 0] / (f[:, 1] * f[:, 2])
    res = dict(S1=a,
        S2=dict(share=float(np.mean(b <= 1 + 1e-9)), max=float(b.max()), median=float(np.median(b))),
        S3=dict(share=float(np.mean(r <= 1 + 1e-9)), max=float(r.max()), median=float(np.median(r))),
        S4=dict(share=float(np.mean(f[:, 2] >= f[:, 1] - 1e-9)), median_ratio=float(np.median(f[:, 2] / f[:, 1]))))
    for k in ("S2", "S3", "S4"):
        res[k]["passed"] = res[k]["share"] >= .95
    n, e = 100, .01                               # the hand-made exception
    p = np.full((n, n), e / (n * n - 1)); p[0, 0] = 1 - e
    res["exception"] = advantages(p)
    res["space_without_time"] = advantages(np.array([[.5, .5]]))
    res["time_without_space"] = advantages(np.array([[.5], [.5]]))
    (HERE / "space_and_time.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
