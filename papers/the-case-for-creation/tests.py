"""Tests for "The Case for Creation". Rules are in rules.md, fixed first.
Run: python3 papers/the-case-for-creation/tests.py   (needs numpy, scipy)
Writes results.json and data.js."""
import json, math, pathlib
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.special import erfc
from scipy.stats import norm
HERE = pathlib.Path(__file__).resolve().parent
OUT = {}

# ---------- Tests 1 and 2: every moon with a measured size ----------
AU, SUN = 149597870.7, 696340.0                       # km
PLANET = dict(Earth=(1.0, 6378.1), Mars=(1.5237, 3396.2), Jupiter=(5.2029, 71492), Saturn=(9.5367, 60268),
              Uranus=(19.189, 25559), Neptune=(30.070, 24764), Pluto=(39.482, 1188.3))   # distance (au), radius (km)
# mean orbit radius (km): Univ. of Maryland table; mean radius (km): JPL table, or Maryland where JPL's copy has none.
# Dione's orbit is from OpenStax Astronomy, appendix G: the Maryland page repeats Tethys's value for it.
MOONS = """Moon Earth 384400 1737.4;Phobos Mars 9378 11.08;Deimos Mars 23459 6.2;Metis Jupiter 128000 21.5
Adrastea Jupiter 129000 8.2;Amalthea Jupiter 181000 83.5;Thebe Jupiter 222000 49.3;Io Jupiter 422000 1821.49
Europa Jupiter 671000 1560.8;Ganymede Jupiter 1070000 2631.2;Callisto Jupiter 1883000 2410.3;Leda Jupiter 11094000 8
Himalia Jupiter 11480000 85;Lysithea Jupiter 11720000 18;Elara Jupiter 11737000 38;Ananke Jupiter 21200000 15
Carme Jupiter 22600000 20;Pasiphae Jupiter 23500000 25;Sinope Jupiter 23700000 18;Pan Saturn 133583 14
Atlas Saturn 137670 15.1;Prometheus Saturn 139353 43.1;Pandora Saturn 141700 40.6;Epimetheus Saturn 151422 58.2
Janus Saturn 151472 89.2;Mimas Saturn 185520 198.2;Enceladus Saturn 238020 252.1;Tethys Saturn 294660 531.1
Telesto Saturn 294660 11;Calypso Saturn 294660 11;Dione Saturn 377400 561.4;Helene Saturn 377400 18
Rhea Saturn 527040 763.5;Titan Saturn 1221830 2574.76;Hyperion Saturn 1481100 135;Iapetus Saturn 3561300 734.3
Phoebe Saturn 12952000 106.5;Cordelia Uranus 49770 13;Ophelia Uranus 53790 16;Bianca Uranus 59170 22
Cressida Uranus 61780 33;Desdemona Uranus 62680 29;Juliet Uranus 64350 42;Portia Uranus 66090 55
Rosalind Uranus 69940 29;Belinda Uranus 75260 34;Puck Uranus 86010 77;Miranda Uranus 129390 235.8
Ariel Uranus 191020 578.9;Umbriel Uranus 266300 584.7;Titania Uranus 435910 788.9;Oberon Uranus 583520 761.4
Caliban Uranus 7168900 60;Sycorax Uranus 12213600 120;Prospero Uranus 16458150 30;Setebos Uranus 17914845 30
Stephano Uranus 7928070 20;Naiad Neptune 48230 29;Thalassa Neptune 50070 40;Despina Neptune 52530 74
Galatea Neptune 61950 79;Larissa Neptune 73550 96;Proteus Neptune 117650 208;Triton Neptune 354760 1352.6
Nereid Neptune 5513400 170;Charon Pluto 19700 606;Styx Pluto 42000 5.2;Nix Pluto 48000 18
Kerberos Pluto 58000 6;Hydra Pluto 65000 18.5"""
rows = []
for r in MOONS.replace("\n", ";").split(";"):
    name, planet, a, R = r.split(); a, R = float(a), float(R); d, Rp = PLANET[planet]
    s = math.asin(R / (a - Rp)) / math.asin(SUN / (d * AU - Rp))
    rows.append(dict(moon=name, planet=planet, s=s, score=abs(math.log(s))))
rows.sort(key=lambda r: r["score"])
others = np.array([math.log(r["s"]) for r in rows if r["moon"] != "Moon"])
band = math.log(1.1)
share = float(np.mean(np.abs(others) < band)); mu, sd = others.mean(), others.std(ddof=1)
smooth = float(norm.cdf(band, mu, sd) - norm.cdf(-band, mu, sd))
OUT["moons"] = dict(count=len(rows), best=[{k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()} for r in rows[:8]],
                    test1="pass" if rows[0]["moon"] == "Moon" else "fail", share=round(share, 4), smooth=round(smooth, 4),
                    n_in_band=int(np.sum(np.abs(others) < band)), test2="pass" if max(share, smooth) < .05 else "fail",
                    some_moon_of_69=round(1 - (1 - smooth) ** len(rows), 3))

# ---------- Test 3: is our dark energy typical? ----------
h, Om, OL, ns, s8 = .674, .315, .685, .965, .811
def T(k):                                              # BBKS with Sugiyama's shape, k in h/Mpc
    q = k / (Om * h * math.exp(-.0493 * (1 + math.sqrt(2 * h) / Om)))
    return math.log(1 + 2.34 * q) / (2.34 * q) * (1 + 3.89 * q + (16.1 * q) ** 2 + (5.46 * q) ** 3 + (6.71 * q) ** 4) ** -.25
def var(R):
    def f(lk):
        k = math.exp(lk); x = k * R; W = 3 * (math.sin(x) - x * math.cos(x)) / x ** 3 if x > 1e-3 else 1.
        return k ** (3 + ns) * T(k) ** 2 * W * W
    return quad(f, math.log(1e-5), math.log(60 / R), limit=400)[0]
rho = 2.775e11 * Om * h * h                             # solar masses per Mpc^3
def sigma0(M): return s8 * math.sqrt(var((3 * M / (4 * math.pi * rho)) ** (1 / 3) * h) / var(8.))
E = lambda a, L=1.: math.sqrt(Om / a ** 3 + OL * L)
def D(a, L=1.): return 2.5 * Om * E(a, L) * quad(lambda x: 1 / (x * E(x, L)) ** 3, 1e-8, a, limit=200)[0]
growth_left = D(3e3) / D(1.)                            # growth from today to the far future, our universe
# second way: integrate the growth equation itself
def ode(L):
    f = lambda N, y: [y[1], -(2 - 1.5 * Om * math.exp(-3 * N) / E(math.exp(N), L) ** 2) * y[1] + 1.5 * Om * math.exp(-3 * N) / E(math.exp(N), L) ** 2 * y[0]]
    N0 = math.log(1e-4); return solve_ivp(f, (N0, 9), [1e-4, 1e-4], rtol=1e-9, atol=1e-13).y[0, -1]
scale_check = ode(100.) / ode(1.) * 100 ** (1 / 3)       # should be 1: final growth goes as Lambda^(-1/3)
def chance(M, dc=1.686):
    s = sigma0(M) * growth_left
    f = lambda L: erfc(dc / (math.sqrt(2) * s) * L ** (1 / 3))
    tot = quad(f, 0, 1)[0] + quad(lambda u: f(math.exp(u)) * math.exp(u), 0, 25, limit=400)[0]
    c = lambda x: (quad(f, 0, min(x, 1))[0] + (quad(lambda u: f(math.exp(u)) * math.exp(u), 0, math.log(x), limit=400)[0] if x > 1 else 0)) / tot
    lo, hi = 0., 20.
    for _ in range(60):
        m = (lo + hi) / 2; lo, hi = (m, hi) if c(math.exp(m)) < .5 else (lo, m)
    return dict(sigma_today=round(sigma0(M), 3), chance=round(c(1.), 5), median=round(math.exp(lo), 1), f=f, tot=tot)
res = {k: chance(M) for k, M in (("1e11", 1e11), ("1e12", 1e12), ("1e13", 1e13))}
curve = [[round(u, 3), round(math.exp(u * math.log(10)) * float(res["1e12"]["f"](10 ** u)), 6)] for u in np.linspace(-2, 4, 121)]
OUT["dark"] = dict({k: {a: b for a, b in v.items() if a not in "f tot"} for k, v in res.items()}, growth_left=round(growth_left, 4),
                   scale_check=round(scale_check, 6), test3="multiverse passes" if res["1e12"]["chance"] >= .05 else "multiverse fails")

# ---------- Test 4: how long do perfect eclipses last? ----------
RM, near, far, a0, Rp = 1737.4, 356400., 406700., 384400., 6378.1     # Moon's nearest and farthest center distances
sun = lambda d: math.asin(SUN / d)
# total eclipses possible while the Moon at its nearest is wider than the Sun at its farthest or nearest view
last_total = (RM / math.sin(sun(152.10e6)) + Rp) / near * a0
first_ring = (RM / math.sin(sun(147.10e6)) + Rp) / far * a0
past, future = (a0 - first_ring) / 2.5e-5 / 1e9, (last_total - a0) / 3.8e-5 / 1e9
OUT["time"] = dict(first_ring_km=round(first_ring), last_total_km=round(last_total), past_Gyr=round(past, 2), future_Gyr=round(future, 2),
                   share=round((past + min(future, 1)) / 5, 3), test4="special" if (past + min(future, 1)) / 5 < .1 else "not special",
                   width_now=[round(math.asin(RM / (far - Rp)) / sun(147.10e6), 3), round(math.asin(RM / (near - Rp)) / sun(152.10e6), 3)])
(HERE / "results.json").write_text(json.dumps(OUT, indent=1))
(HERE / "data.js").write_text("window.CREATION=" + json.dumps(dict(moons=[[r["moon"], r["planet"], round(r["s"], 4)] for r in rows], dark=curve)) + ";")
print(json.dumps(OUT, indent=1))
