"""Round two: the claim corrected after round one failed. Rules committed before the first run.

Corrections, derived by hand after round one:
  mistakes: ((M-1)/4) e^{-S_2}, not (M/4): a moment is never confused with itself.
  long history: A -> e^{S_1/2} needs every single weight p_a to be small, and a history
  that is not exponentially long in 1/max p. If the history is longer than that, every
  direction gets visited and A creeps up towards d, the number of possible records.

P1 PASS if for the even, linear and thermal (scale 12 d/64) records at M = 16 d the excess
   |A / e^{S_1/2} - 1| is below 3% at d = 512, and for linear and thermal it falls at every
   doubling d = 64, 128, 256, 512 (5 draws each).
P2 PASS if the corrected formula for mistakes is within 10% for all four records at d = 512,
   M = 8 (400 draws each).
P3 PASS if for the thermal record with d = 4 (scale d/5) and M = 20,000 A exceeds 0.9 d,
   while e^{S_1/2} is below 0.65 d (4 draws).
"""
