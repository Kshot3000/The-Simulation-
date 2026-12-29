"""Looking for reasons after harder_tests.py. No pass rules: these runs suggested
the predictions in harder_followups.py, or explain a failure. Each prints its result."""
import numpy as np
from scipy.stats import spearmanr
import fourth_dimension as F, harder_tests as H
from space_from_entanglement import align, distances, ground_correlations, mds, mutual_information


def memory():
    """How fast one choice fades: width of the world, accident rate, law."""
    g = lambda: np.random.default_rng(901)
    for w in (4, 6, 8, 10, 12):
        m = H.forget(w, .01, 95, g(), pages=20); print("width", w, "first row below half:", next(i for i, x in enumerate(m) if x < .5) + 1, "mark at row 96:", round(m[95], 5))
    for e in (.0001, .001, .003, .01, .03): print("accident rate", e, "mark at row 96:", round(H.forget(10, e, 95, g(), pages=20)[95], 5))
    L = {r: H.forget(8, .01, 95, g(), pages=20, rule=r)[95] for r in H.classes()}
    print("laws that keep it longest:", sorted(((round(v, 3), k) for k, v in L.items()), reverse=True)[:12], "one untouched cell:", .98 ** 95)


def sheet_size():
    r = np.random.default_rng(900)
    for m in (100, 200, 300):
        q = []
        for _ in range(40):
            X = H.scattered(r, 2, m); R = np.sqrt(((X[:, None] - X[None]) ** 2).sum(-1)); q.append(H.dim(distances(H.noisy(r, mutual_information(ground_correlations(H.hopping(r, R, m ** -.5)))))))
        print("scattered 2-D world of", m, "parts, read correctly:", np.mean(np.array(q) == 2))


def chain():
    r = np.random.default_rng(903); o, s, z = [], [], []
    for _ in range(12):
        I, p = H.spins(r, (16,)); D = distances(I); x = mds(D, 2)[0]; P = np.c_[p, np.zeros(16)]; E = np.exp(D / 2); np.fill_diagonal(E, 0)
        o.append(abs(spearmanr(x[:, 0], p[:, 0])[0])); s.append(align(x, P)[2]); z.append(align(mds(E, 2)[0], P)[2])
    print("interacting chain: order", np.mean(o), "shape", np.mean(s), "shape with the logarithm undone", np.mean(z))


def look_alikes():
    """Pairs of measured surfaces that look the same in daylight."""
    import private_worlds as W, luxpy as lx
    from luxpy.toolboxes import indvcmf as iv
    eye = np.asarray(iv.cie2006cmfsEx(age=32, fieldsize=10, wl=W.WL, out="xyz"))[1:]; o = lx._IESTM3015["R"]["2696"]["1nm"]
    R = np.r_[np.array([np.interp(W.WL, o[0], r) for r in o[1:]]), W.table("Munsell1269.dat")]; look = lambda L: W.lab(R * L @ eye.T, eye @ L); A, B = look(W.D65), look(W.LAMP); P = []
    for i in range(len(R)):
        j = np.where(np.abs(A[i + 1:] - A[i]).max(1) < 6)[0] + i + 1
        if len(j): P += [(i, k) for k in j[W.de2000(np.broadcast_to(A[i], (len(j), 3)), A[j]) < 1]]
    P = np.array(P); e = np.sqrt(np.mean((R[P[:, 0]] - R[P[:, 1]]) ** 2, 1)); b = W.de2000(B[P[:, 0]], B[P[:, 1]]); d = e >= .05
    print("pairs", len(P), "differ in reflectance", d.sum(), d.mean(), "of those, split by a lamp", np.mean(b[d] > 1))


def noise():
    W = F.correlations()
    for s in (.3, .5):
        for n in (30, 60, 120, 240):
            F.EVENTS = n; r = np.random.default_rng(904); print("noise", s, "events", n, "right:", np.mean([F.read(F.events(r, W, noise=s)[1]) == (3, 1) for _ in range(40)]))


if __name__ == "__main__":
    memory(); sheet_size(); chain(); look_alikes(); noise()
