"""Round 1 tests of The Inner Simulation. The pass rules were written, and
committed to the repository, before the first run.

T1 END OF TIME. Hypothesis: unlimited clock slowdown CAUSES time to end.
   PASS if every spacetime tried that has unlimited slowdown also has a path
   that ends, and no spacetime ends without it. Otherwise FAIL.
T2 SPACE FROM RELATIONS. Shuffled 1-, 2- and 3-dimensional systems with random
   strengths. PASS if the dimension is read correctly in at least 90% of cases.
T3 IS SPACE AUTOMATIC? Claim: any entangled state gives a space.
   PASS if randomly excited states and random states keep shape r >= 0.5.
T4 AGREEMENT TEST. Claim: agreement between observers implies accuracy.
   PASS if, as shared bias grows, agreement >= 0.9 never comes with
   accuracy < 0.5.
T5 BRIDGE. Claim: the brain's visual map and entanglement distance follow the
   same law. The human map is logarithmic, 17.3 ln(1 + E/0.75) mm (Horton &
   Hoyt 1991). PASS if a log law beats a straight line for entanglement
   distance in BOTH kinds of quantum system tried (gapped and critical).
T6 SELF-WRITING. Claim: single choices matter to the end of the page.
   PASS if at least half of all single changes alter the final row.

Changes after the first run (the pass rules above are untouched):
 * T1's trip-time integral dropped its last piece; fixed. Verdict unchanged.
 * T3 used a perfectly symmetric grid, where scrambled states fold mirror-image
   sites together and push the score toward 0. follow_up_t3 repeats it with
   +-20% random bond strengths. Verdict unchanged; these are the figures quoted.
 * T5's rule proved too lenient: a log curve with a free offset can imitate a
   straight line. follow_up_T5 was added after seeing that result.
"""
import json, pathlib
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, curve_fit
from space_from_entanglement import (MASS, align, distances, ground_correlations,
                                     lattice, mds, mutual_information)
rng = np.random.default_rng(110)
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets/data/tests.json"


def t1():
    L2 = .04
    black = dict(schwarzschild=lambda r: 1 / r, regular=lambda r: r * r / (r ** 3 + L2))
    curv = dict(schwarzschild=lambda r: 12 / r ** 6)
    def K(r, h=1e-4):
        f = lambda x: 1 - black["regular"](x)
        d1, d2 = (f(r + h) - f(r - h)) / (2 * h), (f(r + h) - 2 * f(r) + f(r - h)) / h ** 2
        return d2 ** 2 + 4 * d1 ** 2 / r ** 2 + 4 * (1 - f(r)) ** 2 / r ** 4
    curv["regular"] = K
    out = {}
    for n, g in black.items():
        hz = brentq(lambda x: 1 - g(x), .8, 2)
        slow = [float(1 / np.sqrt(1 - g(hz * (1 + e)))) for e in (1e-2, 1e-4, 1e-6)]
        def trip(e):
            k = np.linspace(np.log(e), np.log(2), 60)
            return float(sum(quad(lambda u: np.exp(u) / np.sqrt(g(np.exp(u))), p, q)[0] for p, q in zip(k[:-1], k[1:])))
        tau = [trip(e) for e in (1e-2, 1e-4, 1e-8, 1e-16)]
        out[n] = dict(horizon=float(hz), slowdown=slow, trip_time=tau,
                      curvature=[float(curv[n](r)) for r in (.1, .03, .01)])
    # Flat space seen by accelerating observers: slowdown 1/x, zero curvature, nothing ends.
    out["flat_accelerating"] = dict(slowdown=[1e2, 1e4, 1e6], ends=False, curvature=0)
    # Closed dust universe: every comoving clock agrees, yet time ends in the crunch.
    out["big_crunch"] = dict(slowdown=1.0, ends=True)
    tt = out["regular"]["trip_time"]
    regular_ends = abs(tt[-1] - tt[-2]) < .01
    out["regular"]["ends"] = bool(regular_ends); out["schwarzschild"]["ends"] = True
    slow_no_end = [k for k, o in out.items() if o["ends"] is False]
    end_no_slow = [k for k, o in out.items() if o["ends"] and o["slowdown"] == 1.0]
    return out, not slow_no_end and not end_no_slow


def dim(D):
    s = mds(D)[1]
    return int(np.sum(s >= s[0] / 2))


def t2(n=40):
    hit = {}
    for d, shape in ((1, (64,)), (2, (8, 8)), (3, (4, 4, 4))):
        ok = 0
        for _ in range(n):
            H, _p = lattice(shape)
            H = H.copy(); i = np.arange(len(H)); H[i, i] *= rng.uniform(.5, 2)
            J = rng.uniform(.8, 1.2, H.shape); J = np.triu(J, 1) + np.triu(J, 1).T + np.eye(len(H))
            p = rng.permutation(len(H))
            ok += dim(distances(mutual_information(ground_correlations((H * J)[np.ix_(p, p)])))) == d
        hit[d] = ok / n
    return dict(correct=hit, runs_each=n), min(hit.values()) >= .9


def t3(n=40):
    H, pts = lattice((10, 10)); w, v = np.linalg.eigh(H)
    f = lambda C: align(mds(np.nan_to_num(distances(mutual_information(C)), posinf=99))[0], pts)[2]
    ex, ha, kick = [], [], []
    for _ in range(n):
        o = v[:, rng.choice(100, 50, replace=False)]; ex.append(f(o @ o.T))
        q = np.linalg.qr(rng.normal(size=(100, 50)))[0]; ha.append(f(q @ q.T))
    ks = [0, 1, 2, 5, 10, 15, 20, 25]
    for k in ks:
        r = []
        for _ in range(n):
            lo = rng.choice(50, 50 - k, replace=False); hi = 50 + rng.choice(50, k, replace=False)
            o = v[:, np.r_[lo, hi]]; r.append(f(o @ o.T))
        kick.append(float(np.mean(r)))
    return dict(ground=f(ground_correlations(H)), excited=float(np.mean(ex)), random=float(np.mean(ha)),
                kicked=dict(zip(map(str, ks), kick))), bool(min(np.mean(ex), np.mean(ha)) >= .5)


def rough_sheet(g):
    H, pts = lattice((10, 10)); J = np.triu(g.uniform(.8, 1.2, H.shape), 1)
    H = H * (J + J.T + np.eye(100)); return np.linalg.eigh(H)[1], pts


def follow_up_t3(n=200):
    g = np.random.default_rng(33); out = {}
    for k in (0, 1, 2, 5, 10, 25):
        rs = []
        for _ in range(n):
            v, pts = rough_sheet(g)
            o = v[:, np.r_[g.choice(50, 50 - k, replace=False), 50 + g.choice(50, k, replace=False)]]
            rs.append(align(mds(distances(mutual_information(o @ o.T)))[0], pts)[2])
        out[str(k)] = float(np.mean(rs))
    return out


def t4(n=12):
    H, pts = lattice((10, 10)); I = mutual_information(ground_correlations(H)); I = I / I.max()
    rows, bad = [], False
    for b in np.linspace(0, 1, 11):
        maps, acc = [], []
        for _ in range(n):                      # every observer looks at a DIFFERENT source
            p = rng.permutation(100); own = I[np.ix_(p, p)]
            X = mds(distances((1 - b) * own + b * I))[0]     # and shares one bias
            maps.append(X); acc.append(align(X, pts[p])[2])
        ag = np.mean([align(maps[i], maps[j])[2] for i in range(n) for j in range(i)])
        rows.append([round(float(b), 1), float(ag), float(np.mean(acc))])
        bad |= ag >= .9 and np.mean(acc) < .5
    return dict(columns=["shared_bias", "agreement", "accuracy"], rows=rows), not bad


def t5():
    n = 1002; r = np.arange(1, 62, 2); out = {}
    for name, m in (("gapped", .5), ("critical", 0.)):
        H = np.zeros((n, n)); i = np.arange(n); H[i, i] = m * (-1.) ** i
        H[i, (i + 1) % n] = H[(i + 1) % n, i] = -1
        I = mutual_information(ground_correlations(H))[0]
        ok = I[r] > 1e-13; x = r[ok].astype(float); d = 1 - np.log(I[r][ok] / I[1])
        ss = np.sum((d - d.mean()) ** 2)
        R2 = lambda y: float(1 - np.sum((d - y) ** 2) / ss)
        lin = np.polyval(np.polyfit(x, d, 1), x)
        g = lambda x, a, b, c: c + a * np.log(1 + x / b)
        try:
            q, _ = curve_fit(g, x, d, p0=(2, 1, 0), bounds=([0, 1e-3, -50], [1e3, 100, 50]), maxfev=20000); lg = R2(g(x, *q))
        except Exception:
            lg = float("nan"); q = [np.nan] * 3
        out[name] = dict(points=int(ok.sum()), linear_R2=R2(lin), log_R2=lg, log_fit=[float(z) for z in q], r=x.tolist(), d=d.tolist())
    return out, all(o["log_R2"] > o["linear_R2"] for o in out.values())


def follow_up_t5(t5_out):
    """Fit each law on the nearer half of the distances, then predict the rest."""
    out = {}
    g = lambda x, a, b, c: c + a * np.log(1 + x / b)
    for name, o in t5_out.items():
        x, d = np.array(o["r"]), np.array(o["d"]); h = len(x) // 2
        q, _ = curve_fit(g, x[:h], d[:h], p0=(2, 1, 0), bounds=([0, 1e-3, -50], [1e3, 100, 50]), maxfev=20000)
        e = lambda y: float(np.sqrt(np.mean((d[h:] - y) ** 2)))
        out[name] = dict(log_error=e(g(x[h:], *q)), line_error=e(np.polyval(np.polyfit(x[:h], d[:h], 1), x[h:])),
                         local_slope_far=float((d[-1] - d[-6]) / (x[-1] - x[-6])), local_slope_mid=float((d[h + 2] - d[h - 3]) / (x[h + 2] - x[h - 3])))
    return out


def t6():
    n, R = 121, 96; s = []; x = 2026
    for _ in range(n):
        x = (x * 1103515245 + 12345) % 2147483648; s.append(int(x / 2147483648 > .5))
    def run(a):
        a = np.array(a)
        for _ in range(R - 1):
            c = np.roll(a, 1) * 4 + a * 2 + np.roll(a, -1); a = (110 >> c) & 1
        return a
    base = run(s); ch = []
    for j in range(n):
        t = s.copy(); t[j] ^= 1; ch.append(float(np.mean(run(t) != base)))
    ch = np.array(ch)
    return dict(share_that_matter=float(np.mean(ch > 0)), mean_change_final_row=float(ch.mean()), max_change=float(ch.max())), bool(np.mean(ch > 0) >= .5)


if __name__ == "__main__":
    res = {}
    for k, f in dict(T1=t1, T2=t2, T3=t3, T4=t4, T5=t5, T6=t6).items():
        d, ok = f(); res[k] = dict(verdict="PASS" if ok else "FAIL", **d); print(k, res[k]["verdict"])
    res["T3"]["follow_up"] = follow_up_t3()
    res["T5"]["follow_up"] = follow_up_t5({k: res["T5"][k] for k in ("gapped", "critical")})
    # frames for the web figure: one sheet, more and more excitations
    r2 = np.random.default_rng(5); v, pts = rough_sheet(r2)
    lo, hi = r2.permutation(50), 50 + r2.permutation(50); fr = []
    for k in (0, 1, 2, 3, 5, 8, 12, 18, 25):
        o = v[:, np.r_[lo[k:], hi[:k]]]; _, b, r = align(mds(distances(mutual_information(o @ o.T)))[0], pts)
        fr.append(dict(k=k, r=round(r, 3), x=np.round(b / np.abs(b).max(), 3).tolist()))
    (OUT.parent / "tests.js").write_text("window.TESTS=" + json.dumps(dict(excite=fr, bias=res["T4"]["rows"]), separators=(",", ":")) + ";\n")
    OUT.write_text(json.dumps(res, indent=1))
