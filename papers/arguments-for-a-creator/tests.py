"""Can small unguided steps build a system that needs all its parts? Rules in rules.md, fixed first.
Run: python3 papers/arguments-for-a-creator/tests.py   (needs numpy; under a minute)"""
import json, pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
G, RUNS, GENS, KIDS = 16, 200, 20000, 4
A, B, C = 0b11110000, 0b11001100, 0b10101010           # truth tables of the three signals
P = [(A, B), (A, C), (B, C)]
CREDIT = np.zeros(256, int)
for x, y in P: CREDIT[x & y] = 1; CREDIT[x | y] = 2; CREDIT[x ^ y] = 4
TARGET = A ^ B ^ C; CREDIT[TARGET] = 8
ONLY = np.zeros(256, int); ONLY[TARGET] = 8

def wires(g):                                          # g: (..., G, 2) -> (..., G + 3) truth tables
    w = np.zeros(g.shape[:-2] + (G + 3,), np.uint8); w[..., 0], w[..., 1], w[..., 2] = A, B, C
    f = w.reshape(-1, G + 3); h = g.reshape(-1, G, 2); r = np.arange(len(f))
    for i in range(G): f[:, 3 + i] = ~(f[r, h[:, i, 0]] & f[r, h[:, i, 1]])
    return w
def score(w, credit):                                  # credit once for each kind of circuit present
    c = credit[w]; return sum(((c == v).any(-1)) * v for v in (1, 2, 4, 8))
def cone(g, k):                                        # gates that wire k depends on
    need, todo = set(), [k]
    while todo:
        j = todo.pop()
        if j >= 3 and j not in need: need.add(j); todo += [int(g[j - 3, 0]), int(g[j - 3, 1])]
    return sorted(need)
def run_one(g, stuck=None, value=0):
    w = [A, B, C]
    for i in range(G): w.append(value if stuck == i + 3 else 255 & ~(w[g[i, 0]] & w[g[i, 1]]))
    return w
def smallest(g, table):
    return min((cone(g, k) for k, v in enumerate(run_one(g)) if v == table and k > 2), key=len, default=None)
def irreducible(g):
    c = smallest(g, TARGET); k = c[-1]
    return all(run_one(g, j, v)[k] != TARGET for j in c for v in (0, 255)), len(c)
def evolve(credit, seed, log=False):
    rng = np.random.default_rng(seed); top = np.arange(3, G + 3)[None, None, :, None]
    draw = lambda n: (rng.random((RUNS, n, G, 2)) * top).astype(int)
    g = draw(1)[:, 0]; s = score(wires(g), credit); when = np.where(s >= 8, 0, -1); r = np.arange(RUNS); hist = [g.copy()] if log else None; at = [0]
    for t in range(1, GENS + 1):
        kids = np.where(rng.random((RUNS, KIDS, G, 2)) < 1 / 16, draw(KIDS), g[:, None])
        k = score(wires(kids), credit); b = k.argmax(1); better = k[r, b] >= s
        g = np.where(better[:, None, None], kids[r, b], g); new = np.where(better, k[r, b], s)
        if log and (new > s).any(): hist.append(g.copy()); at.append(t)
        s = new; when = np.where((when < 0) & (s >= 8), t, when)
        if (when >= 0).all(): break
    return g, when, hist, at
def report(name, credit, seed, log=False):
    g, when, hist, at = evolve(credit, seed, log); ok = np.where(when >= 0)[0]; ir = [irreducible(g[i]) for i in ok]
    return dict(reached=int(len(ok)), of=RUNS, median_generation=int(np.median(when[ok])) if len(ok) else None,
                irreducible=int(sum(a for a, _ in ir)), parts=[min(n for _, n in ir), int(np.median([n for _, n in ir])), max(n for _, n in ir)] if ir else None), g, when, hist, at, ir

if __name__ == "__main__":
    a, g, when, hist, at, ir = report("steps", CREDIT, 1, True); b = report("none", ONLY, 2)[0]
    out = dict(steps_help=a, no_steps=b,
               test1="argument fails in this model" if a["reached"] >= RUNS / 2 and a["irreducible"] >= a["reached"] / 2 else "argument stands",
               test2="useful steps matter" if b["reached"] < a["reached"] / 2 else "useful steps not shown to matter")
    # history of one irreducible run, for the animation: the best circuit each time its score rose
    ok = np.where(when >= 0)[0]; pick = next(i for i, (z, n) in zip(ok, ir) if z and n <= 9); show = []
    for h, t in zip(hist, at):
        sc = int(score(wires(h[pick][None]), CREDIT)[0]); best = max(int(CREDIT[v]) for v in run_one(h[pick]))
        if best and (not show or best > show[-1]["best"]):
            table = next(v for v in run_one(h[pick]) if CREDIT[v] == best); c = smallest(h[pick], table)
            show.append(dict(t=int(t), best=best, table=int(table), gates=[[j, int(h[pick][j - 3, 0]), int(h[pick][j - 3, 1])] for j in c]))
    (HERE / "results.json").write_text(json.dumps(out, indent=1)); (HERE / "data.js").write_text("window.PARTS=" + json.dumps(show) + ";")
    print(json.dumps(out, indent=1)); print(show)
