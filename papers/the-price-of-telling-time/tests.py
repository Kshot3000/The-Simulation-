"""What does it cost to tell others the time? Pass rules, committed before the first run.

A silent clock steps through k perfectly distinct states, one every tau, T = k tau. A clock that
announces its ticks sends one messenger at every tick. A messenger is any system with a lowest
energy, which travels on undisturbed; anyone who meets it must be able to tell with certainty
which of the k ticks it left at. Energies are above the lowest one. h = 1, tau = 1.

Derived by hand beforehand:
  one messenger, or the whole silent clock:  E >= (1/2)(1 - 1/k)          [h/tau]
  all k messengers, however they are entangled:  E >= (k - 1)/2, k times the silent clock.
  If the clock may be wrong: the chance that a guess is right is P. (No formula by hand.)

W1 PASS if the least energy of one messenger found by linear programming over all energy
   distributions (grid of 60 levels per 1/k, energies up to 3) is within 1% of the formula for k = 2..12.
W2 PASS if the sawtooth has a trigonometric floor of degree k - 1 (the proof's second half),
   found by a separate linear program, with average within 1% of (1/2)(1 - 1/k) for k = 2..12.
W3 PASS if in a full simulation of an ideal clock that drives messengers (k = 3), the messengers
   end up perfectly sorted (guess right at least 99% of the time) and the energy the clock loses equals
   the energy the messengers gain to 1%, and is at least the bound.
W4 (open) PASS if letting the guess be wrong 10% of the time still costs at least half of the
   perfect price at k = 8 (least energy at P = 0.9, for the k equally likely ticks).
"""
import json, pathlib
import numpy as np
from scipy.optimize import linprog


def least_energy(k):
    n = 60 * k; e = np.arange(3 * n) / n; m = np.arange(1, k)[:, None]
    A = np.vstack([np.cos(2 * np.pi * m * e), np.sin(2 * np.pi * m * e), np.ones(len(e))]); r = linprog(e, A_eq=A, b_eq=np.r_[np.zeros(2 * k - 2), 1], method="highs"); return r.fun


def floor(k):
    x = np.linspace(0, 1, 400 * k, endpoint=False); m = np.arange(1, k); F = np.hstack([np.ones((len(x), 1)), np.cos(2 * np.pi * np.outer(x, m)), np.sin(2 * np.pi * np.outer(x, m))])
    r = linprog(-np.r_[1, np.zeros(2 * k - 2)], A_ub=F, b_ub=x, bounds=(None, None), method="highs"); return -r.fun


def simulate(k=3):
    """Ideal clock (energy = speed x momentum) crossing k posts. At post j it turns messenger j from its lowest
    state into the cheapest state that marks a tick. A post acts at a point; the clock starts as a packet of width w."""
    # clock position x on a ring of length L; messenger levels n = 0..k (n = 0 rest, n >= 1 energies (n - 1)/k)
    n_x = 3 * 2 ** 9; L = 6.; dx = L / n_x; x = np.arange(n_x) * dx; w = .04
    psi = np.exp(-(x - .5) ** 2 / 4 / w ** 2).astype(complex); psi /= np.linalg.norm(psi)
    lev = np.r_[0, np.arange(k) / k]; tick = np.r_[0, np.ones(k) / np.sqrt(k)]; Q = np.eye(k + 1); v = np.r_[1, np.zeros(k)] - tick; Q -= 2 * np.outer(v, v) / (v @ v)   # swaps rest and tick
    st = np.zeros((n_x,) + (k + 1,) * k, complex); st[(slice(None),) + (0,) * k] = psi
    p = 2 * np.pi * np.fft.fftfreq(n_x, dx) / (2 * np.pi); posts = [int(round((1 + j) / dx)) for j in range(k)]
    def clock_energy(s): f = np.fft.fft(s, axis=0); q = (np.abs(f) ** 2).reshape(n_x, -1).sum(1); return (p * q).sum() / q.sum()
    e0 = clock_energy(st); ph = np.exp(-2j * np.pi * lev * dx)
    for step in range(int(round(4 / dx))):
        st = np.roll(st, 1, 0)
        for j in range(k): st = np.moveaxis(np.moveaxis(st, j + 1, -1) * ph, -1, j + 1)
        for j, q in enumerate(posts): row = st[q]; st[q] = np.moveaxis(np.tensordot(row, Q, (j, 0)), -1, j)
    e1 = clock_energy(st); gain = 0; right = []
    for j in range(k):
        r = np.moveaxis(st, j + 1, 0).reshape(k + 1, -1); rho = r @ r.conj().T; gain += (lev * np.diag(rho).real).sum()
        age = 4 + .5 - (1 + j)                                                     # time since tick j at the end of the run
        guess = [np.r_[0, np.exp(-2j * np.pi * np.arange(k) / k * (age + s)) / np.sqrt(k)] for s in range(k)]; right.append(float((guess[0].conj() @ rho @ guess[0]).real))
    return dict(lost=float(e0 - e1), gained=float(gain), right=right, bound=(k - 1) / 2)


def sloppy(k, P):
    """Least mean energy with a right guess at least P of the time. Best guesses for shifts by tau repeat after k ticks
    can use the k-fold Fourier measurement; energies e in [0,1) fold onto k classes at levels c/k, amplitude a_c."""
    # states sum a_c |c/k>, guess chance (sum a_c)^2 / k, energy sum a_c^2 c/k: smallest eigenvalue problem with a multiplier
    c = np.arange(k) / k; one = np.ones((k, k)) / k; best = np.inf
    for mu in np.geomspace(1e-3, 1e4, 4000):
        w, v = np.linalg.eigh(np.diag(c) - mu * one); a = v[:, 0]
        if (a.sum() ** 2) / k >= P: best = min(best, float(a ** 2 @ c))
    return best


def main():
    f = lambda k: .5 * (1 - 1 / k); ks = range(2, 13); a = [least_energy(k) for k in ks]; b = [floor(k) for k in ks]; s = simulate(); q = {str(P): sloppy(8, P) for P in (.99, .95, .9, .8, .5)}
    out = dict(W1=all(abs(v / f(k) - 1) < .01 for k, v in zip(ks, a)), W2=all(abs(v / f(k) - 1) < .01 for k, v in zip(ks, b)),
               W3=min(s["right"]) >= .99 and abs(s["lost"] / s["gained"] - 1) < .01 and s["gained"] >= .99 * s["bound"], W4=q["0.9"] >= .5 * f(8))
    pathlib.Path(__file__).with_name("results.json").write_text(json.dumps(dict(passed={k: bool(v) for k, v in out.items()}, least=a, floor=b, formula=[f(k) for k in ks], simulation=s, sloppy=q)))
    print({k: bool(v) for k, v in out.items()}); print(np.round(a, 4), np.round(b, 4), [round(f(k), 4) for k in ks]); print(s); print(q, f(8))


if __name__ == "__main__":
    main()
