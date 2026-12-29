"""Data for the figures: one universe, observers with 1 to 64 even records."""
import json, pathlib
import numpy as np
from tests import best

rng = np.random.default_rng(12); M = 24; W = rng.normal(size=(64, M)); G = []
for d in (1, 2, 4, 8, 16, 32, 64):
    x = W[:d] / np.linalg.norm(W[:d], axis=0); w, v = np.linalg.eigh(x @ x.T); k = w > 1e-10; y = (v[:, k] / np.sqrt(w[k])) @ v[:, k].T @ x      # the "pretty good" guess
    G.append(np.round((y.T @ x) ** 2, 3).T.tolist())                                                            # row: true moment, column: answer
P = []
for d in (8, 16, 32, 64):
    P.append([d, [[m, round(float(np.mean([best(rng.normal(size=(d, m)))[0] for _ in range(20 if m < 200 else 3)])), 2)] for m in (2, 4, 8, 16, 32, 64, 128, 256, 512, 1024)]])
H = []   # share of the smaller size that is reached, for sizes that differ by a factor 2^k (rule one)
for k in range(11):
    D = 1024 >> k; H.append(round(float(np.mean([np.linalg.svd(rng.normal(size=(1024, D)), compute_uv=False).sum() for _ in range(2 if k < 3 else 20)]) ** 2 / 1024 / D / D), 4))
pathlib.Path(__file__).with_name("data.js").write_text("window.GUESS=" + json.dumps(G) + ";\nwindow.GROW=" + json.dumps(P) + ";\nwindow.SHARE=" + json.dumps(H) + ";\n")
print([round(sum(g[i][i] for i in range(M)), 2) for g in G]); print(P)
