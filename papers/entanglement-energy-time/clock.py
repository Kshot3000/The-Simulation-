"""The clock's own energy bill: pass rules, committed before the first run.

The universe obeys one fixed law, H Psi = 0 with H = H_C + V. H_C = -i hbar d/dt moves
the clock and V = integral |t><t| (x) H_S(t) dt lets the clock drive the system. Then
H_C Psi = -V Psi, so clock and system have the same energy spread s in the still state,
and s is at least the root mean square of the system's spread along its history.

Derived by hand beforehand, with y = s T / hbar and g_c(a) = sqrt(sin(a)^2 + c):
  two moments an angle theta apart, first to last:
      2^E >= 1 + 2 sqrt(e(1-e)),  e = max over c >= 0 of [ (2 I_c / y)^2 - c ],
      I_c = integral of g_c from 0 to theta/2;
  so  E ln2 * s * T >= about 2 (2 - sqrt 2) hbar for small E, theta = pi/2.
  k distinct moments, small E:  E ln2 * y >= 2 Q_k, where Q_k is the least value of
      ( sum_i c_i^(2/3) )^(3/2),  sum_i cos(b_i)^2 = 1,
      c_i = w_i sin(b_i) ( cos(max(b_i - pi/4, 0)) - cos(b_i) ),  w = 1 at the ends, else 2.

C1 TWO MOMENTS. PASS if a search over histories (dimensions 2 and 3; y = 2, 3, 5, 10, 40)
   never gets more than 1% below the law in 2^E - 1 and gets within 3% of it in all 10 cases.
C2 MANY MOMENTS, FLOOR. PASS if the search for k = 3, 4, 5, 6 never finds a price more than
   1% below 2 Q_k.
C3 (not known beforehand) PASS if for every k = 3..6 the best price found is within 10% of 2 Q_k.
C4 ONE FIXED LAW. PASS if a fixed H built on a finite clock with 256 readings, for the best
   closed two-moment history, holds Psi still (|H Psi| below 1e-6 of the spread) and gives
   clock and system equal spreads to 1e-6.
"""
