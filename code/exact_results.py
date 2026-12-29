"""Exact results behind The Inner Simulation, each derived in the paper and
checked numerically here. These are known mathematics applied to the theory.

M1  No set of preset local answers beats CHSH = 2; quantum theory reaches 2 sqrt 2.
M2  In a Page-Wootters universe, visible change inside vanishes if and only if
    the clock-system entanglement vanishes.
M3  Entanglement distance in the 1D chain: d = 2 ln r + c when critical, and
    d = 2 r / xi + ln r + c with 1/xi = arcsinh(m/2) when gapped.
M4  Longest possible time from horizon to centre: (pi/2) r_s / c.
"""
import itertools, json, pathlib
import numpy as np
from scipy.integrate import quad
from space_from_entanglement import ground_correlations, h2, mutual_information
rng = np.random.default_rng(4)
res = {}

# M1: all 16 deterministic strategies, then the quantum operator's largest eigenvalue
best = max(abs(a*b - a*B + A*b + A*B) for a, A, b, B in itertools.product((1, -1), repeat=4))
X, Z = np.array([[0, 1], [1, 0]]), np.diag([1, -1])
b, B = (Z + X)/np.sqrt(2), (X - Z)/np.sqrt(2)
op = np.kron(Z, b) - np.kron(Z, B) + np.kron(X, b) + np.kron(X, B)
res["M1"] = dict(strategies=16, best_preset=int(best), quantum_max=float(np.linalg.eigvalsh(op)[-1]), two_root_two=2*2**.5)

# M2: |Psi> = N^-1/2 sum_t |t> U^t |phi>, integer energies so the clock closes exactly
def universe(p, N=64):
    d = len(p); E = np.arange(d); phi = np.sqrt(p)
    M = np.array([np.exp(-2j*np.pi*E*t/N)*phi for t in range(N)])/np.sqrt(N)   # rows: clock reading
    step = np.exp(2j*np.pi*E/N)
    outside = np.linalg.norm(np.roll(M, 1, 0)*step.conj() - M)                 # joint shift: nothing changes
    lam = np.linalg.svd(M, compute_uv=False)**2; lam = lam[lam > 1e-15]
    S = float(-(lam*np.log2(lam)).sum())
    c = M*np.sqrt(N); ov = np.abs(c.conj() @ c[0])**2
    return outside, S, float(1 - ov.min()), float(1 - ov.mean())
rows = [universe(np.array([1-q, q])) for q in np.linspace(0, .5, 11)]
q = np.linspace(0, .5, 11)
gen = [universe(rng.dirichlet(np.ones(6)*rng.uniform(.05, 2))) for _ in range(300)]
pur = []
for _ in range(300):
    p = rng.dirichlet(np.ones(6)*rng.uniform(.05, 2)); u = universe(p); pur.append(abs(u[3] - (1 - (p**2).sum())))
res["M2"] = dict(max_outside_change=float(max(r[0] for r in rows+gen)),
    formula_error=float(max(abs(r[2]-4*x*(1-x)) for r, x in zip(rows, q))),
    entropy_error=float(max(abs(r[1]-h2(x)/np.log(2)) for r, x in zip(rows, q))),
    mean_change_equals_linear_entropy_error=float(max(pur)),
    table=[[round(float(x), 2), round(r[1], 4), round(r[2], 4)] for x, r in zip(q, rows)])

# M3
m3 = {}
n = 2002; i = np.arange(n)
for m in (0., .1, .2, .3, .5):
    H = np.zeros((n, n)); H[i, i] = m*(-1.)**i; H[i, (i+1) % n] = H[(i+1) % n, i] = -1
    I = mutual_information(ground_correlations(H))[0]
    r = np.arange(1, 400, 2); ok = (I[r] > 1e-11) & (r >= 15); r = r[ok]; d = -np.log(I[r])
    if m == 0: r = n/np.pi*np.sin(np.pi*r/n)      # distance across the ring
    if m == 0: m3["critical"] = dict(predicted_log_coeff=2., measured=float(np.polyfit(np.log(r), d, 1)[0]))
    else: m3[str(m)] = dict(predicted_slope=float(2*np.arcsinh(m/2)), measured=float(np.polyfit(r, d - np.log(r), 1)[0]), r_max=int(r[-1]))
res["M3"] = m3

# M4: dtau = dr / sqrt(E^2 + 1/r - 1), longest for E = 0
t = {E: quad(lambda r: 1/np.sqrt(E*E + 1/r - 1), 0, 1)[0] for E in (0, .5, 1, 2)}
rs_over_c = 2*6.674e-11*4.3e6*1.989e30/2.998e8**3
res["M4"] = dict(times={str(k): v for k, v in t.items()}, bound=np.pi/2, galaxy_centre_seconds=np.pi/2*rs_over_c)
pathlib.Path("../assets/data/exact.json").write_text(json.dumps(res, indent=1)) if pathlib.Path("../assets/data").exists() else None
print(json.dumps(res, indent=1))
