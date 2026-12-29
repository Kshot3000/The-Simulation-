"""Clocks with a lowest energy: pass rules, committed before the first run.

A ring clock with period T whose energies n (2 pi hbar / T) + const are never below a
ground level: the history psi(t) = sum over n >= 0 of psi_n exp(-2 pi i n t / T).
All readings stay equally likely, |psi(t)|^2 = 1/T. s = spread, m = mean energy above
the ground level.

Derived by hand beforehand:
  (a) Theorem 3 still holds, since it never uses the sign of the energy. Raising the
      whole spectrum turns any smooth history into one with n >= 0 at no cost in s, so
      the floor for a closed loop (2.34 hbar when entanglement is scarce) is unchanged.
  (b) The mean energy obeys no such law. Two spikes of the form log(1-rz)/log(1-r) make
      two distinct moments, and as r -> 1 both E and m T / hbar should go to zero.
      This would also go below pi/2, the Margolus-Levitin value for a constant H.
Tests:
G1 PASS if histories with n >= 0 come within 3% of the exact floor for a closed loop at
   sT/hbar near 6 and are never below it.
G2 PASS if in family (b), with 1 - r = 4^-j for j = 4..10, E and m T both fall at every
   step, and at the last step m T / hbar < pi/2 and E ln2 * m T / hbar < 2.34 / 3.
G3 (guess) PASS if over the last three steps the product falls as 1/log(1/(1-r)) to a
   power within 15% of 2.
"""
import json, pathlib
import numpy as np
from scipy.ndimage import gaussian_filter1d
from clock import law


def measure(A):
    """A: 2 x M array, the history on M equal readings, normalised to |psi| = 1 at each."""
    M = A.shape[1]; f = np.fft.ifft(A, axis=1); n = np.fft.fftfreq(M, 1 / M); w = (abs(f) ** 2).sum(0)      # psi(t) = sum f_n exp(-2 pi i n t)
    mean = (w * n).sum(); s = np.sqrt((w * n ** 2).sum() - mean ** 2); r = A @ A.conj().T / M
    return dict(s=2 * np.pi * s, mean=2 * np.pi * mean, below=float(w[n < 0].sum()), twoE=np.sqrt(np.clip(np.linalg.eigvalsh(r), 0, None)).sum() ** 2)


def lifted(c, width, M=1 << 14, B=1 << 11):
    """A nearly best closed loop, smoothed, cut to 2B energies and raised to n >= 0."""
    a = np.linspace(-np.pi / 4, np.pi / 4, 200001); s = np.r_[0, np.cumsum(np.diff(a) / np.sqrt(np.sin((a[1:] + a[:-1]) / 2) ** 2 + c))]
    t = np.arange(M) / M; al = np.interp(np.where(t < .5, 2 * t, 2 - 2 * t) * s[-1], s, a); al = gaussian_filter1d(al, width * M, mode="wrap"); al *= np.pi / 4 / abs(al).max()
    f = np.fft.ifft(np.stack([np.cos(al), np.sin(al)]).astype(complex), axis=1); n = np.fft.fftfreq(M, 1 / M); lost = float((abs(f[:, abs(n) >= B]) ** 2).sum()); f[:, abs(n) >= B] = 0
    A = np.fft.fft(np.roll(f, B, axis=1), axis=1); p = (abs(A) ** 2).sum(0); i, j = int(np.argmin(al)), int(np.argmax(al))
    ov = abs(np.vdot(A[:, i], A[:, j])) / np.sqrt(p[i] * p[j]); m = measure(A / np.sqrt(p.mean()))
    return dict(m, uneven=float(abs(p / p.mean() - 1).max()), overlap=float(ov), cut=lost, ratio=float((m["twoE"] - 1) / (law(m["s"], trips=2) - 1)))


def spikes(j):
    """Family (b): two opposite logarithmic spikes, with the other component made energy-non-negative."""
    q = 4. ** -j; r = 1 - q; M = int(2 ** max(16, np.ceil(np.log2(16 / q)))); z = np.exp(-2j * np.pi * np.arange(M) / M)
    f = lambda u: np.log(1 - r * u) / np.log(1 - r)
    b = f(z) - f(-z); b *= np.sqrt(.5) / abs(b[0])
    u = np.fft.ifft(.5 * np.log(1 - abs(b) ** 2)); u[1:M // 2] *= 2; u[M // 2 + 1:] = 0; a = np.exp(np.fft.fft(u))            # size sqrt(1-|b|^2), only n >= 0
    A = np.stack([a, b]); h = M // 2
    return dict(j=j, L=float(np.log(1 / q)), **measure(A), uneven=float(abs((abs(A) ** 2).sum(0) - 1).max()), overlap=float(abs(np.vdot(A[:, 0], A[:, h]))))


if __name__ == "__main__":
    up = [lifted(np.exp(-12), w) for w in (.02, .01, .005, .0025, .00125)]
    fam = [spikes(j) for j in range(4, 11)]
    for f in fam: f["E"] = float(np.log(f["twoE"])); f["product"] = f["E"] * f["mean"]
    P = [f["product"] for f in fam[-3:]]; L = [f["L"] for f in fam[-3:]]; power = float(-np.polyfit(np.log(L), np.log(P), 1)[0]); last = fam[-1]
    out = dict(G1=min(u["ratio"] for u in up) >= 1 - 1e-6 and min(u["ratio"] for u in up) <= 1.03 and all(u["uneven"] < 1e-6 for u in up),
               G2=all(x["E"] > y["E"] and x["mean"] > y["mean"] for x, y in zip(fam, fam[1:])) and last["mean"] < np.pi / 2 and last["product"] < 2.34 / 3, G3=abs(power / 2 - 1) <= .15)
    pathlib.Path(__file__).with_name("ground.json").write_text(json.dumps(dict(passed=out, power=power, lifted=up, spikes=fam), default=lambda o: o.item()))
    print({k: bool(v) for k, v in out.items()}, "power", power)
    for u in up: print({k: float(f"{v:.6g}") for k, v in u.items()})
    for u in fam: print({k: float(f"{v:.4g}") for k, v in u.items()})
