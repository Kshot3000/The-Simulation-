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
