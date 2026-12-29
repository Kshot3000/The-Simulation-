"""Two rules for putting an observer into a closed universe, compared. Pass rules, committed before the first run.

Built from the maps themselves (Akers et al., arXiv 2503.09681): blocks of random orthogonal
matrices, not independent normal numbers. D = e^(2 S0) is the size of the universe's own space.
  Rule 1 (Harlow, Usatyuk, Zhao): the record a = 1..d is copied, then everything is projected:
      x_m = sum_a sqrt(p_a) sum_b U_ab Y_bm |a>,  U a d x D block, Y a D x M block.
  Rule 2 (Abdalla, Antonini, Iliesiu, Levine): the observer is left alone and only matter is
      projected:  x_m = sum_a sqrt(p_a) |a> sum_b Y_b,(a,m) |b>  if the record is of the matter,
      and |o> sum_b Y_bm |b> if the observer has no record of it.
A = M x (best chance of naming the moment). Derived by hand beforehand, even records, long history:
  Rule 1: A -> N(d, D) = (mean sum of singular values of a d x D normal matrix)^2 / (d D).
      The same with d and D swapped. Near the smaller of the two if they differ a lot, 0.72 d if equal.
  Rule 2, with record: together d D; the record alone (1 + sqrt(d/D))^2.
  Rule 2, without record: D for every observer, and the observer alone 1.

Q1 PASS if for (d, D) = (32,128), (128,32), (64,64), M = 2048, low and high are within 5% of N.
Q2 PASS if for (d, D) = (16,64), (32,32), (64,16), M = 2048, the record alone has low and high
   within 15% of (1 + sqrt(d/D))^2.
Q3 PASS if for d = D = 16, M = 4096, low and high together are within 5% of d D = 256.
Q4 PASS if without a record, D = 64, M = 2048, low and high are within 5% of D.
"""
import json, pathlib
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from tests import best


def block(rng, rows, cols, N):
    """rows x cols corner of a random N x N orthogonal matrix, scaled to entries of average square 1."""
    q, r = np.linalg.qr(rng.normal(size=(N, rows))); return ((q * np.sign(np.diag(r)))[:cols]).T * np.sqrt(N)


def N(d, D, rng): return float(np.mean([np.linalg.svd(rng.normal(size=(d, D)), compute_uv=False).sum() for _ in range(200)]) ** 2 / d / D)


def job(a):
    name, d, D = a; rng = np.random.default_rng([7, ord(name[1]), d, D])
    if name == "Q1":
        v = [best(block(rng, D, d, 4096).T @ block(rng, D, 2048, 8192), tol=4e-3) for _ in range(3)]; return name, d, D, N(d, D, rng), *map(float, np.mean(v, 0))
    if name == "Q4": return name, d, D, float(D), *map(float, best(block(rng, D, 2048, 8192), tol=4e-3))
    M = 2048 if name == "Q2" else 4096; x = block(rng, D, d * M, 2 * d * M).reshape(D, d, M)
    if name == "Q3": return name, d, D, float(d * D), *map(float, best(x.reshape(d * D, M), tol=4e-3))
    import importlib.util as u; s = u.spec_from_file_location("maj", pathlib.Path(__file__).parent.parent / "time-needs-a-majority/tests.py"); m = u.module_from_spec(s); s.loader.exec_module(m)
    x = x.transpose(2, 1, 0); x = x / np.sqrt((x ** 2).sum((1, 2)))[:, None, None]; return name, d, D, (1 + np.sqrt(d / D)) ** 2, *m.alone(x, np.full(d, 1 / d))


def main():
    jobs = [("Q1", 32, 128), ("Q1", 128, 32), ("Q1", 64, 64), ("Q2", 16, 64), ("Q2", 32, 32), ("Q2", 64, 16), ("Q3", 16, 16), ("Q4", 1, 64)]
    with ProcessPoolExecutor(4) as ex: rows = list(ex.map(job, jobs))
    tol = dict(Q1=.05, Q2=.15, Q3=.05, Q4=.05); out = {q: all(abs(v / r[3] - 1) <= t for r in rows if r[0] == q for v in r[4:]) for q, t in tol.items()}
    pathlib.Path(__file__).with_name("rules.json").write_text(json.dumps(dict(passed={k: bool(v) for k, v in out.items()}, rows=rows), default=lambda o: o.item()))
    print({k: bool(v) for k, v in out.items()})
    for r in rows: print(*r[:3], [round(float(v), 3) for v in r[3:]])


if __name__ == "__main__":
    main()
