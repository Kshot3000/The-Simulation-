"""
Numerical experiment for "The Inner Simulation".

Question: if you are handed only the entanglement between the parts of a quantum
system, with no positions and with the labels shuffled, can you draw a map of
"space"? And do different observers, each with partial and distorted access, end
up with maps that agree on anything?

System: free fermions at half filling on a small lattice with a staggered mass.
The ground state is Gaussian, so entropies follow exactly from the two-point
correlation matrix. No approximation is made beyond floating-point arithmetic.

This is a small variation on Cao, Carroll & Michalakis, Phys. Rev. D 95, 024031
(2017). It illustrates an idea. It is not evidence that our universe works so.
The Hamiltonian used to prepare the state is local, so geometry goes in; the
point is that it can be read back out of the entanglement alone.

Run:  python3 code/space_from_entanglement.py
"""
import json, pathlib
import numpy as np
from scipy.sparse.csgraph import shortest_path
from scipy.spatial import procrustes
from scipy.stats import spearmanr

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "data"
MASS = 1.0


def h2(p):
    p = np.clip(p, 1e-15, 1 - 1e-15)
    return -(p * np.log(p) + (1 - p) * np.log(1 - p))


def ground_correlations(H):
    """C_ij = <c_i^dag c_j> in the half-filled ground state of hopping matrix H."""
    _, v = np.linalg.eigh(H)
    occ = v[:, : len(H) // 2]
    return occ @ occ.conj().T


def mutual_information(C):
    """Exact I(i:j) = S_i + S_j - S_ij for every pair of sites, in nats."""
    n = len(C)
    s1 = h2(np.real(np.diag(C)))
    a, b, c = np.real(np.diag(C))[:, None], np.real(np.diag(C))[None, :], np.abs(C) ** 2
    mean, disc = (a + b) / 2, np.sqrt(((a - b) / 2) ** 2 + c)
    I = s1[:, None] + s1[None, :] - h2(mean + disc) - h2(mean - disc)
    I[np.arange(n), np.arange(n)] = 0
    return np.maximum(I, 0)


def distances(I, i0=None):
    """More entangled = closer. Link length -ln(I/I0) + 1, then shortest paths."""
    i0 = I.max() if i0 is None else i0
    with np.errstate(divide="ignore"):
        w = 1 - np.log(I / i0)
    w[I < 1e-13] = np.inf
    np.fill_diagonal(w, 0)
    w = np.where(np.isfinite(w), np.maximum(w, 1e-9), 0)
    np.fill_diagonal(w, 0)
    return shortest_path((w + w.T) / 2, directed=False)


def mds(D, k=2):
    """Classical multidimensional scaling: coordinates that best fit distances."""
    n = len(D)
    J = np.eye(n) - 1 / n
    B = -J @ (D ** 2) @ J / 2
    w, v = np.linalg.eigh((B + B.T) / 2)
    o = np.argsort(w)[::-1]
    w, v = w[o], v[:, o]
    pos = np.maximum(w, 0)
    return v[:, :k] * np.sqrt(pos[:k]), pos / pos.sum()


def lattice(shape, periodic=False, weak=None):
    """Staggered-mass hopping matrix. weak = strength of bonds across the middle."""
    pts = np.array(list(np.ndindex(*shape)))
    n = len(pts)
    H = np.diag(MASS * (-1.0) ** pts.sum(1))
    for i in range(n):
        for ax in range(len(shape)):
            q = pts[i].copy()
            q[ax] += 1
            if q[ax] == shape[ax]:
                if not periodic:
                    continue
                q[ax] = 0
            j = int(np.ravel_multi_index(q, shape))
            t = 1.0
            if weak is not None and ax == 0 and pts[i][0] == shape[0] // 2 - 1:
                t = weak
            H[i, j] = H[j, i] = -t
    return H, pts.astype(float)


def align(P, Q):
    """Rotate/scale P onto Q; return aligned copy of P and shape correlation."""
    a, b, disp = procrustes(Q, P)
    return a, b, float(np.sqrt(max(0, 1 - disp)))


def main():
    rng = np.random.default_rng(2026)
    res = {}

    # 1. Space from entanglement: 10 x 10 sheet, labels shuffled.
    H, pts = lattice((10, 10))
    perm = rng.permutation(100)
    I = mutual_information(ground_correlations(H[np.ix_(perm, perm)]))
    truth = pts[perm]
    D = distances(I)
    X, spec = mds(D)
    _, _, r = align(X, truth)
    res["sheet"] = dict(shape_r=r, spec=spec[:8].tolist())
    np.save("/tmp/sheet_D.npy", D)

    # ring: entanglement knows the space is one-dimensional and closed
    Hr, _ = lattice((60,), periodic=True)
    p = rng.permutation(60)
    Xr, sr = mds(distances(mutual_information(ground_correlations(Hr[np.ix_(p, p)]))))
    rad = np.hypot(*Xr.T)
    res["ring"] = dict(spec=sr[:8].tolist(), radius_spread=float(rad.std() / rad.mean()))

    # 2. Control: same number of parts, random all-to-all couplings.
    specs = []
    for _ in range(20):
        A = rng.normal(size=(100, 100)) / 10
        A = (A + A.T) / np.sqrt(2)
        _, s = mds(distances(mutual_information(ground_correlations(A))))
        specs.append(s[:8])
    res["random"] = dict(spec=np.mean(specs, 0).tolist(),
                         top2_mean=float(np.sum(np.mean(specs, 0)[:2])),
                         top2_sd=float(np.std([s[:2].sum() for s in specs])))

    # 3. Tearing: weaken the couplings across the middle of the sheet.
    I0 = I.max()
    tear, frames = [], []
    for t in [1, .7, .5, .35, .25, .15, .1, .05, .02, .01]:
        Ht, pt = lattice((10, 10), weak=t)
        It = mutual_information(ground_correlations(Ht))
        left = pt[:, 0] < 5
        Dt = distances(It, I0)
        Xt, _ = mds(Dt)
        a, b, _ = align(Xt, pt)
        # keep true size: undo procrustes scaling
        b = b / np.linalg.norm(b) * np.linalg.norm(Xt - Xt.mean(0))
        tear.append(dict(t=t, mi=float(It[np.ix_(left, ~left)].sum()),
                         gap=float(Dt[np.ix_(left, ~left)].min())))
        frames.append(np.round(b, 3).tolist())
    H0, pt = lattice((10, 10), weak=0.0)
    I00 = mutual_information(ground_correlations(H0))
    left = pt[:, 0] < 5
    res["tear"] = tear
    res["tear_zero_mi"] = float(I00[np.ix_(left, ~left)].sum())

    # 4. Many observers: each sees 70 of 100 parts, through its own nonlinear
    #    response (random power law) and with 20% multiplicative noise.
    maps = []
    for _ in range(40):
        keep = np.sort(rng.choice(100, 70, replace=False))
        g = rng.uniform(.6, 1.6)
        noise = np.exp(rng.normal(0, .2, (100, 100)))
        noise = np.sqrt(noise * noise.T)
        J = ((I / I.max()) ** g * noise)[np.ix_(keep, keep)]
        Dk = distances(J)
        Xk, _ = mds(Dk)
        # arbitrary private orientation and scale: the raw appearance
        th = rng.uniform(0, 2 * np.pi)
        R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
        maps.append((keep, (Xk @ R) * rng.uniform(.5, 2), Dk))
    raw, shp, rank = [], [], []
    for a in range(40):
        for b in range(a + 1, 40):
            ka, Xa, Da = maps[a]; kb, Xb, Db = maps[b]
            both, ia, ib = np.intersect1d(ka, kb, return_indices=True)
            A, B = Xa[ia], Xb[ib]
            raw.append(np.corrcoef(A.ravel(), B.ravel())[0, 1])
            shp.append(align(A, B)[2])
            iu = np.triu_indices(len(both), 1)
            rank.append(spearmanr(Da[np.ix_(ia, ia)][iu], Db[np.ix_(ib, ib)][iu])[0])
    ok = [align(X_, truth[k])[2] for k, X_, _ in maps]
    res["observers"] = dict(
        n=40, pairs=len(raw),
        raw_abs_mean=float(np.mean(np.abs(raw))), raw_mean=float(np.mean(raw)),
        shape_mean=float(np.mean(shp)), shape_min=float(np.min(shp)),
        rank_mean=float(np.mean(rank)), rank_min=float(np.min(rank)),
        to_source_mean=float(np.mean(ok)))

    # 5. CHSH: best local strategy vs quantum prediction, by sampling.
    a1, a2, b1, b2 = 0, np.pi / 2, np.pi / 4, 3 * np.pi / 4
    n = 200_000
    def E_q(x, y):
        same = rng.random(n) < (1 - np.cos(x - y)) / 2
        return np.mean(np.where(same, 1, -1))
    def E_l(x, y):
        lam = rng.uniform(0, 2 * np.pi, n)
        return np.mean(np.sign(np.cos(lam - x)) * -np.sign(np.cos(lam - y)))
    S = lambda E: float(abs(E(a1, b1) - E(a1, b2) + E(a2, b1) + E(a2, b2)))
    res["chsh"] = dict(quantum=S(E_q), local=S(E_l), n_per_setting=n)

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1))

    # data for the web animations
    _, b, _ = align(X, truth)
    order = np.argsort(perm)          # back to lattice order for drawing links
    links = [[int(perm.tolist().index(i)), int(perm.tolist().index(j))]
             for i in range(100) for j in range(i + 1, 100) if H[i, j] != 0]
    obs = [dict(k=k.tolist(), x=np.round((X_ - X_.mean(0)) / np.abs(X_ - X_.mean(0)).max(), 3).tolist())
           for k, X_, _ in maps[:6]]
    grid_links = [[i, j] for i in range(100) for j in range(i + 1, 100) if H[i, j] != 0]
    web = dict(emerged=np.round(b / np.abs(b).max(), 4).tolist(), links=links,
               hue=np.round(truth[:, 0] / 9, 3).tolist(), observers=obs,
               tear=[dict(t=q["t"], mi=round(q["mi"], 4), gap=round(q["gap"], 2), x=f)
                     for q, f in zip(tear, frames)], gridLinks=grid_links)
    (OUT / "sheet.js").write_text("window.SHEET=" + json.dumps(web, separators=(",", ":")) + ";\n")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
