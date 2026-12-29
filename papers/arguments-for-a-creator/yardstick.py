"""Second estimate: the same four grades for every explanation, equal start. Rules are in rules.md."""
import json, pathlib
import numpy as np
G = dict(P=(.5, 1), A=(.1, .5), S=(.01, .1), X=(1e-6, .01)); H = ["chance", "law", "worlds", "creator", "caring creator"]
SCORES = {                                              # chance, law, many worlds, creator (nothing more), creator who cares
 "laws that allow life": "XAPAP",                       # dark energy alone is far below 1%
 "laws that are orderly and mathematical": "APAAP",
 "a beginning in a highly ordered state": "XASAA",      # Penrose; cheaper ways to get order for life (Price)
 "life got started": "AAPAP",
 "conscious, reasoning, moral minds": "AAAAP",
 "extras: perfect eclipses, little dark energy": "AASAA",  # eclipse 22% after correction; dark energy 0.5% to 7% for many worlds
 "suffering, waste, a hidden creator": "PPPAS"}
rng = np.random.default_rng(31); lo, hi = (np.log([[G[c][k] for c in s] for s in SCORES.values()]) for k in (0, 1))
L = np.exp((lo + rng.random((100000,) + lo.shape) * (hi - lo)).sum(1)); out = {}
for name, cols in (("creator, nothing more", [0, 1, 2, 3]), ("creator who cares", [0, 1, 2, 4])):
    p = L[:, cols] / L[:, cols].sum(1, keepdims=True); two = L[:, cols[3]] / (L[:, cols[3]] + L[:, 0])
    out[name] = dict(creation_middle=round(float(np.median(p[:, 3])), 4), span90=[round(float(x), 4) for x in np.quantile(p[:, 3], [.05, .95])],
                     average={H[c]: round(float(p[:, i].mean()), 4) for i, c in enumerate(cols)}, against_chance_only=[round(float(x), 6) for x in np.quantile(two, [.05, .5, .95])])
print(json.dumps(out, indent=1)); pathlib.Path(__file__).with_name("yardstick.json").write_text(json.dumps(dict(scores=SCORES, results=out), indent=1))
