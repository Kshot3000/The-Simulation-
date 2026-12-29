"""Follow-ups to round 2, chosen AFTER seeing its results. They explain the
verdicts of black_hole_entanglement.py and do not change them.

F1  Why did the five-times-hotter start fall below 1%? Vary the starting heat.
F2  Do the leftovers survive finer detail on the sphere (more l, more rings)?
F3  How fast does the entanglement settle? Compare with the proof (Result 5).
F4  How far can a signal still travel before the center? (Result 6)
"""
import json, os
os.environ.setdefault("OMP_NUM_THREADS", "1")
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.integrate import quad
from black_hole_entanglement import OUT, bh1, bh2, verdict

JOBS = [("heat", h, bh1, dict(heat=h)) for h in (0., .5, 1., 2., 3., 5., 7., 10.)]
JOBS += [("l_max", l, bh1, dict(lmax=l)) for l in (2, 4, 16, 32)]
JOBS += [("rings", n, bh2, dict(nth=n, mmax=n // 2)) for n in (16, 24, 48)]


def run(job):
    kind, x, fn, kw = job; o = fn(**kw); v = verdict(o["r"], o["neg"]); v.pop("verdict")
    return kind, x, v, o["r"].tolist(), o["neg"].tolist()


def main():
    out = dict(heat={}, l_max={}, rings={}); keep = {}
    with ProcessPoolExecutor(4) as ex:
        for kind, x, v, r, N in ex.map(run, JOBS):
            out[kind][str(x)] = v; keep[kind, x] = np.array(r), np.array(N)
            print(kind, x, {a: float(f"{b:.4g}") for a, b in v.items()}, flush=True)
    r, N = keep["rings", 24]; gap = abs(N - N[-1]); ok = (r < 1e-3) & (r > 1e-8)
    x, s = np.log(1 / r[ok]), np.sqrt(gap[ok] / r[ok]); q = np.polyfit(x, s, 1)      # proof: gap ~ A r (ln(1/r) - c)^2
    out["settling"] = dict(r=r[ok].tolist(), gap=gap[ok].tolist(), offset=float(-q[1] / q[0]), fit_R2=float(np.corrcoef(x, s)[0, 1] ** 2))
    print("settling: offset, R2", out["settling"]["offset"], out["settling"]["fit_R2"])
    reach = {}
    for r in (1., .5, .1, .01, 1e-4):
        a = quad(lambda s: 2 / np.sqrt(1 - s * s), 0, np.sqrt(r))[0]     # dr/sqrt(r(1-r)), r = s^2
        t = quad(lambda q: q / (1 - q), 0, r)[0] if r < 1 else np.inf
        reach[str(r)] = dict(angle_degrees=float(np.degrees(a)), exact=float(np.degrees(2 * np.arcsin(np.sqrt(r)))),
                             tunnel=float(t), tunnel_exact=float(-r - np.log(1 - r)) if r < 1 else float("inf"))
        print(r, reach[str(r)])
    reach["1.0"]["tunnel"] = reach["1.0"]["tunnel_exact"] = None       # unlimited from the horizon itself
    out["reach"] = reach
    (OUT / "black_hole_follow_up.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
