"""The three-level family with one dial q, worked out after lab.py ran (not a pass/fail test).

c_0 = (sqrt(1-2q), 0), c_+1 = sqrt(q/2) (1, 1), c_-1 = sqrt(q/2) (-1, 1). q = 1/4 is the hand-made state."""
import json, pathlib
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import minimize_scalar
from lab import look, threshold, search, uneven

fam = lambda q: np.array([[-np.sqrt(q / 2), np.sqrt(q / 2)], [np.sqrt(1 - 2 * q), 0], [np.sqrt(q / 2), np.sqrt(q / 2)]], complex)
formula = lambda q: 4 * np.sqrt(q * (.5 - q)) - 2 * np.sqrt(q * (1 - q))


def more(job): return search(job)


if __name__ == "__main__":
    qs = np.linspace(.01, .25, 97)
    err = max(abs(look(fam(q), .5)[0] - formula(q)) + abs(uneven(fam(q))).max() for q in qs)
    a = minimize_scalar(lambda q: -formula(q), bounds=(.01, .25), method="bounded").x; b = minimize_scalar(lambda q: threshold(fam(q), .5), bounds=(.02, .25), method="bounded").x
    out = dict(formula_error=float(err), strongest=dict(q=float(a), W=float(formula(a)), vstar=threshold(fam(a), .5)), toughest=dict(q=float(b), W=float(formula(b)), vstar=threshold(fam(b), .5)))
    out["signal"] = {str(v): [float(x) for x in max((look(fam(q), .5, v) for q in qs), key=lambda r: r[0])] for v in (1., .995, .99, .985, .98, .95)}
    with ProcessPoolExecutor(4) as ex: rows = [r for r in ex.map(more, [(N, .985, s) for N in (3, 4, 5) for s in range(40)]) if r]
    out["wider_search_vstar"] = {N: min(r["vstar"] for r in rows if r["N"] == N) for N in (3, 4, 5)}
    # chance in one shot, and shots for a five-sigma signal, by simulating counts for the best q at v = 0.995
    c, v = fam(a), .995; r = v * c.conj() @ c.T + (1 - v) * np.eye(3) / 3; rng = np.random.default_rng(0); w, U = np.linalg.eigh(r); A = look(c, .5, v)[2]
    for shots in (1000, 3000, 10000, 30000, 100000):
        sim = []
        for _ in range(4000):                                   # half the shots read the clock in its eigenbasis, half guess the moment
            f = rng.multinomial(shots // 2, np.clip(w, 0, None) / w.clip(0).sum()) / (shots // 2); sim.append(2 * rng.binomial(shots // 2, A / 2) / (shots // 2) - np.sqrt(f).sum() ** 2)
        out.setdefault("shots", {})[shots] = [float(np.mean(sim)), float(np.std(sim))]
    print(json.dumps(out, indent=1)); pathlib.Path(__file__).with_name("lab_check.json").write_text(json.dumps(out))
