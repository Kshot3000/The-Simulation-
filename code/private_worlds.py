"""Does each of us live in our own simulation, and is reality out of reach?
"Simulation" means a rendering made by one brain, not a computer simulation.

The question is split into claims that can fail. The pass rules below were
written, and committed to the repository, before the first run.

Exact results, checked numerically:
 E1 An observer that is part of a finite world cannot have a different
    experience for every state of that world.
 E2 One look at one quantum particle in an unknown pure state recovers it with
    average fidelity 2/3 at best (Massar & Popescu 1995).
 E3 Relabel every inner experience, and undo the relabelling before acting, and
    no behaviour changes. So behaviour alone cannot show what it is like inside.

Tests. Observers are drawn from the Asano, Fairchild & Blonde (2016) model of
people with normal colour vision, whose spread was fitted to 75 real people. All are aged
32 and see a 10 degree patch, so age adds nothing. Colour difference is
CIEDE2000, for which about 1 is a just noticeable difference.
 P1 DIFFERENT WORLDS. Claim: the same light gives two people different colours.
    Person A adjusts a screen until it matches 24 real surfaces in daylight.
    Person B then looks. PASS if the median over pairs of people of B's average
    mismatch exceeds 1 on BOTH a narrow-band and an ordinary screen.
 P2 EVERYONE UNIQUE. Claim: colour alone makes every private world one of a kind.
    PASS if, for at least 95% of 1000 people, even the closest other person
    has an average mismatch above 1 on the narrow-band screen.
 P3 INCOMPLETE. Claim: we cannot see reality completely.
    PASS if at least 95% of 1269 real (Munsell) surfaces have a physically
    possible twin that looks identical in daylight (difference < 0.01) and yet
    differs in reflectance by at least 0.1 rms. Twins must be smooth: they may
    change by at most 0.05 per 5 nm.
 P4 CUT OFF. Claim: experience tells us nothing about reality.
    PASS if the eye's three signals predict less than 10% of the variance in
    the reflectance of real objects never seen before (fit on half of 2696, test on
    the other half).
 P5 SEALED IN. Claim: what is hidden from us stays hidden.
    PASS if at least 90% of the P3 twins still look the same (difference < 1)
    when the light is changed to an incandescent lamp.
Robustness, reported but not used for verdicts: P1 and P2 with the spread
between people cut by 20%, because the model may overstate it by up to 22%.

Added after the first run (the rules above are untouched, no verdict uses these):
 * P4 follow-up: the same prediction after overall lightness is removed, since
   lightness alone could account for a high score.
 * export(): figure data for the website.

Needs numpy (below 2.4), scipy and luxpy.
"""
import json, pathlib
import numpy as np
from scipy.optimize import linprog
import luxpy as lx
from luxpy.toolboxes import indvcmf as iv

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets/data"
WL = np.arange(390, 711, 5.)
rng = np.random.default_rng(1781)
# Published spread between people (Asano et al. 2016, Table 5): percent, then nm.
# luxpy's defaults are up to twice as large and would flatter the claim.
SPREAD = dict(od_lens=18.7, od_macula=36.5, od_L=9., od_M=9., od_S=7.4, shft_L=2., shft_M=1.5, shft_S=1.3)
RFL = pathlib.Path(lx.__file__).parent / "data/rfls"


def table(name):
    """Rows of reflectance on WL. Files hold wavelength in column 0."""
    d = np.genfromtxt(RFL / name, delimiter=",")
    if d.shape[0] < d.shape[1] and np.all(np.diff(d[0]) > 0) and d[0, 0] >= 300: d = d.T
    return np.array([np.interp(WL, d[:, 0], c) for c in d[:, 1:].T])


def light(kind):
    s = lx._CIE_ILLUMINANTS[kind]; y = np.interp(WL, s[0], s[1]); return y / y.mean()


D65, LAMP = light("D65"), light("A")


def people(n, spread=1.):
    """n x 3 x wavelengths: each person's own colour matching functions."""
    np.random.seed(75)
    sd = {k: v * spread for k, v in SPREAD.items()}
    v = iv.getMonteCarloParam(n, sd)
    return np.array([iv.cie2006cmfsEx(age=32, fieldsize=10, wl=WL, out="xyz", var_od_lens=v["od_lens"][i],
        var_od_macula=v["od_macula"][i], var_od_L=v["od_L"][i], var_od_M=v["od_M"][i], var_od_S=v["od_S"][i],
        var_shft_L=v["shft_L"][i], var_shft_M=v["shft_M"][i], var_shft_S=v["shft_S"][i])[1:] for i in range(n)])


def lab(xyz, white):
    t = np.asarray(xyz) / white; f = np.where(t > (6 / 29) ** 3, np.cbrt(t), t / (3 * (6 / 29) ** 2) + 4 / 29)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def de2000(p, q):
    L1, a1, b1 = np.moveaxis(p, -1, 0); L2, a2, b2 = np.moveaxis(q, -1, 0)
    Cb = (np.hypot(a1, b1) + np.hypot(a2, b2)) / 2; G = .5 * (1 - np.sqrt(Cb ** 7 / (Cb ** 7 + 25. ** 7)))
    a1, a2 = a1 * (1 + G), a2 * (1 + G); C1, C2 = np.hypot(a1, b1), np.hypot(a2, b2)
    h1, h2 = np.degrees(np.arctan2(b1, a1)) % 360, np.degrees(np.arctan2(b2, a2)) % 360
    z = C1 * C2 == 0; dh = np.where(z, 0, (h2 - h1 + 180) % 360 - 180)
    dH = 2 * np.sqrt(C1 * C2) * np.sin(np.radians(dh / 2)); L, C = (L1 + L2) / 2, (C1 + C2) / 2
    h = np.where(z, h1 + h2, (h1 + dh / 2) % 360); r = lambda x: np.cos(np.radians(x))
    T = 1 - .17 * r(h - 30) + .24 * r(2 * h) + .32 * r(3 * h + 6) - .2 * r(4 * h - 63)
    SL = 1 + .015 * (L - 50) ** 2 / np.sqrt(20 + (L - 50) ** 2); SC, SH = 1 + .045 * C, 1 + .015 * C * T
    RT = -np.sin(np.radians(60 * np.exp(-((h - 275) / 25) ** 2))) * 2 * np.sqrt(C ** 7 / (C ** 7 + 25. ** 7))
    x, y, w = (L2 - L1) / SL, (C2 - C1) / SC, dH / SH
    return np.sqrt(np.maximum(0, x * x + y * y + w * w + RT * y * w))


def screen(kind):
    """Three primaries: laser-like (Rec. 2020 wavelengths) or ordinary broad ones."""
    peaks, width = ((630, 532, 467), 4) if kind == "narrow" else ((610, 540, 455), 30)
    return np.array([np.exp(-.5 * ((WL - p) / width) ** 2) for p in peaks])


def mismatch(P, surf, kind):
    """D[a, b]: average difference person b sees in the match person a made."""
    S, target = screen(kind), surf * D65
    eye_s, eye_t = np.einsum("nkw,pw->nkp", P, S), np.einsum("nkw,tw->ntk", P, target)
    white = np.einsum("nkw,w->nk", P, D65)
    mix = np.array([np.linalg.solve(eye_s[a], eye_t[a].T).T for a in range(len(P))])       # a, surface, primary
    out = np.empty((len(P), len(P)))
    for b in range(len(P)):
        seen = np.einsum("kp,atp->atk", eye_s[b], mix)
        out[:, b] = de2000(lab(np.broadcast_to(eye_t[b], seen.shape), white[b]), lab(seen, white[b])).mean(1)
    return out, mix


def exact():
    worst = []; collide = True
    for o in range(2, 8):
        for e in range(2, 8):
            for _ in range(50):
                g = rng.integers(0, o, (o, e))                       # any experience the observer's o states can hold
                collide &= len(np.unique(g)) < o * e
                worst.append(len(np.unique(g)) / (o * e) * e)        # best chance of naming the world, times e
    v = rng.normal(size=(400000, 3)); v /= np.linalg.norm(v, axis=1)[:, None]        # unknown states
    m = np.where(rng.random(len(v)) < (1 + v[:, 2]) / 2, 1, -1)                       # one look, then guess what was seen
    fid = float(np.mean((1 + m * v[:, 2]) / 2)); same = True
    for _ in range(1000):
        see, act = rng.integers(0, 12, 50), rng.integers(0, 6, 12); p = rng.permutation(12)
        same &= np.array_equal(act[see], act[np.argsort(p)][p[see]])
    return dict(E1=dict(always_collides=bool(collide), max_success_times_rest=float(max(worst))),
                E2=dict(fidelity=fid, exact=2 / 3), E3=dict(behaviour_unchanged=bool(same)))


def twins(surf, eye):
    """For each surface, a smooth physically possible twin with the same daylight colour."""
    n = len(WL); A = eye * D65; A = A / A.sum(1)[:, None]
    step = np.diff(np.eye(n), axis=0); out = []
    for r in surf:
        best = r
        for _ in range(4):
            c = np.cos(np.linspace(0, 2 * np.pi * rng.uniform(1.5, 4), n) + rng.uniform(0, 2 * np.pi))
            s = linprog(-c, A_ub=np.r_[step, -step], b_ub=np.full(2 * n - 2, .05), A_eq=A, b_eq=A @ r, bounds=(0, 1), method="highs")
            if s.success and np.mean((s.x - r) ** 2) > np.mean((best - r) ** 2): best = s.x
        out.append(best)
    return np.array(out)


def rgb(xyz, white):
    """Screen color for a signal, taking this person's own white as white."""
    x = np.asarray(xyz) / white * [.95047, 1, 1.08883]
    c = x @ np.array([[3.2406, -1.5372, -.4986], [-.9689, 1.8758, .0415], [.0557, -.204, 1.057]]).T
    c = np.clip(c, 0, 1); c = np.where(c > .0031308, 1.055 * c ** (1 / 2.4) - .055, 12.92 * c)
    return "#" + "".join(f"{int(round(v * 255)):02x}" for v in c)


def export(P, chart, munsell, T, dl, ok, eye):
    # Twins: colorful surfaces of six hues whose split is nearest the median, so they are typical.
    L = lab(munsell * D65 @ eye.T, eye @ D65); hue = np.degrees(np.arctan2(L[:, 2], L[:, 1])) % 360
    pick = []
    for h in range(0, 360, 60):
        c = np.where(ok & (hue >= h) & (hue < h + 60) & (np.hypot(L[:, 1], L[:, 2]) > 20) & (L[:, 0] > 45))[0]
        pick.append(int(c[np.argmin(np.abs(dl[c] - np.median(dl[ok])))]))
    tw = []
    for i in pick:
        steps = []
        for t in np.linspace(0, 1, 11):
            S = (1 - t) * D65 + t * LAMP; w = eye @ S; a, b = eye @ (munsell[i] * S), eye @ (T[i] * S)
            steps.append([rgb(a, w), rgb(b, w), round(float(de2000(lab(a, w), lab(b, w))), 1)])
        tw.append(dict(a=np.round(munsell[i], 3).tolist(), b=np.round(T[i], 3).tolist(), s=steps))
    # People: the first six drawn, none chosen. Person 1 sets the match.
    ppl = {}
    for kind in ("narrow", "ordinary"):
        S = screen(kind); rows = []
        for r in chart[[1, 2, 3, 6]]:
            m = np.linalg.solve(P[0] @ S.T, P[0] @ (r * D65)); row = []
            for q in P[:6]:
                w = q @ D65; a, b = q @ (r * D65), q @ S.T @ m
                row.append([rgb(a, w), rgb(b, w), round(float(de2000(lab(a, w), lab(b, w))), 1)])
            rows.append(row)
        ppl[kind] = rows
    (OUT / "private.js").write_text("window.PRIVATE=" + json.dumps(dict(twins=tw, people=ppl), separators=(",", ":")) + ";\n")


def main():
    res = dict(exact=exact()); chart = table("MacbethColorChecker.dat")[:24]; munsell = table("Munsell1269.dat")
    o = lx._IESTM3015["R"]["2696"]["1nm"]; objects = np.array([np.interp(WL, o[0], r) for r in o[1:]]); print(chart.shape, munsell.shape, objects.shape)
    off = lambda D: D[~np.eye(len(D), dtype=bool)]
    P = people(1000); N, mix = mismatch(P, chart, "narrow"); W, _ = mismatch(P, chart, "ordinary")
    P8 = people(1000, .8); N8, _ = mismatch(P8, chart, "narrow"); W8, _ = mismatch(P8, chart, "ordinary")
    def near(D): D = D + np.diag(np.full(len(D), np.inf)); return D.min(0)
    med = [float(np.median(off(D))) for D in (N, W, N8, W8)]
    res["P1"] = dict(verdict="PASS" if min(med[:2]) > 1 else "FAIL", narrow=med[0], ordinary=med[1], narrow_less_spread=med[2],
                     ordinary_less_spread=med[3], pairs_above_1=[float(np.mean(off(D) > 1)) for D in (N, W)], self_mismatch=float(np.diag(N).max()))
    u = float(np.mean(near(N) > 1))
    res["P2"] = dict(verdict="PASS" if u >= .95 else "FAIL", share_unique=u, median_nearest=float(np.median(near(N))), share_unique_less_spread=float(np.mean(near(N8) > 1)))
    eye = np.asarray(iv.cie2006cmfsEx(age=32, fieldsize=10, wl=WL, out="xyz"))[1:]
    look = lambda R, L: lab(R * L @ eye.T, eye @ L)
    T = twins(munsell, eye); d = de2000(look(munsell, D65), look(T, D65)); rms = np.sqrt(np.mean((T - munsell) ** 2, 1)); ok = (d < .01) & (rms >= .1)
    res["P3"] = dict(verdict="PASS" if ok.mean() >= .95 else "FAIL", share=float(ok.mean()), median_rms=float(np.median(rms)), max_difference_seen=float(d.max()),
                     hidden_dimensions=[len(WL) - 3, len(WL)], largest_step_in_real_surfaces=float(np.abs(np.diff(munsell)).max()))
    p = rng.permutation(len(objects)); tr, te = objects[p[::2]], objects[p[1::2]]
    X = lambda R: np.c_[np.ones(len(R)), R * D65 @ eye.T]; B = np.linalg.lstsq(X(tr), tr, rcond=None)[0]
    r2 = lambda y, m: float(1 - np.sum((te - y) ** 2) / np.sum((te - m) ** 2))
    v = r2(X(te) @ B, tr.mean(0))
    res["P4"] = dict(verdict="PASS" if v < .1 else "FAIL", variance_predicted=v)
    dl = de2000(look(munsell, LAMP), look(T, LAMP)); s = float(np.mean(dl[ok] < 1))
    res["P5"] = dict(verdict="PASS" if s >= .9 else "FAIL", share_still_hidden=s, median_difference=float(np.median(dl[ok])))
    flat = lambda R: R - R.mean(1)[:, None]
    res["P4"]["follow_up_shape_only"] = float(1 - np.sum((flat(te) - flat(X(te) @ B)) ** 2) / np.sum((flat(te) - flat(tr).mean(0)) ** 2))
    export(P, chart, munsell, T, dl, ok, eye)
    print(json.dumps(res, indent=1)); (OUT / "private.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
