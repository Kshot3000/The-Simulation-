"""How likely is creation, given stated judgements? Inputs are in inputs.json, fixed first. Needs numpy."""
import json, pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
I = json.loads((HERE / "inputs.json").read_text()); H = list(I["explanations"]); E = I["evidence"]; N = 100000
rng = np.random.default_rng(29); lo = np.log([[E[e][h][0] for h in H] for e in E]); hi = np.log([[E[e][h][1] for h in H] for e in E])
draws = np.exp((lo + rng.random((N,) + lo.shape) * (hi - lo)).sum(1))               # chance of all the evidence, by explanation
c = H.index("creation"); worst = np.exp(np.where(np.arange(4) == c, lo, hi).sum(0)); best = np.exp(np.where(np.arange(4) == c, hi, lo).sum(0))
post = lambda like, start: like * start / (like * start).sum(-1, keepdims=True)
out = {}
for name, s in I["starts"].items():
    s = np.array([s[h] for h in H]); p = post(draws, s); two = s * np.isin(np.arange(4), [0, c]); q = post(draws, two)[:, c]
    out[name] = dict(start=round(float(s[c]), 3), middle=round(float(np.median(p[:, c])), 4), span90=[round(float(x), 4) for x in np.quantile(p[:, c], [.05, .95])],
                     extremes=[float("%.3g" % post(worst, s)[c]), float("%.5g" % post(best, s)[c])],
                     average={h: round(float(p[:, i].mean()), 4) for i, h in enumerate(H)},
                     only_chance_or_creation=dict(middle=round(float(np.median(q)), 6), span90=[round(float(x), 6) for x in np.quantile(q, [.05, .95])]))
u = np.full(4, .25); mid = (lo + hi) / 2; base = post(np.exp(mid.sum(0)), u)[c]; swing = {}
for k, e in enumerate(E):                              # move creation's own chance for one bundle across its range
    r = []
    for v in (lo, hi):
        m = mid.copy(); m[k, c] = v[k, c]; r.append(round(float(post(np.exp(m.sum(0)), u)[c]), 3))
    swing[e] = r
out["undecided"]["swing"] = swing
hist = {n: np.histogram(post(draws, np.array([s[h] for h in H]))[:, c], 40, (0, 1))[0].tolist() for n, s in I["starts"].items()}
(HERE / "probability.json").write_text(json.dumps(out, indent=1)); (HERE / "odds.js").write_text("window.ODDS=" + json.dumps(dict(inputs=I, hist=hist)) + ";"); print(json.dumps(out, indent=1))
