"""Pass rules for "What time costs", committed before the first run.

Setting: a still universe |Psi> = N^-1/2 sum_t |t>|psi_t>. An observer inside
holds the system, not the clock, and guesses the clock reading.
  advantage  A   = (best chance of guessing right) / (chance with no information)
  entanglement   2^EN, with EN the logarithmic negativity between clock and system

Derived by hand BEFORE these tests, so T1 and T2 only check algebra and code:
  Ceiling: steady clock, leaky or not, any set of readings: A <= 2^EN.
  Exact:   steady clock, nothing leaked, full cycle:        A  = 2^EN.
  Floor:   any history at all, nothing leaked:              A >= 2^EN.
Also known beforehand: the same law with ordinary entanglement entropy is false
(energy weights 0.9, 0.1 and two readings give A = 1.6 and 2^entropy = 1.38).

T1 PASS if in 200 random steady universes an independent optimiser gives
   |A / 2^EN - 1| < 1e-4 when nothing leaks, and A <= 2^EN (1 + 1e-4) for random
   subsets of readings.
T2 PASS if in 200 random unsteady histories A >= 2^EN (1 - 1e-4).

Not known beforehand. These can really fail:
T3 SLICE. Watch only an unbroken stretch of the clock's cycle, and use the
   entanglement of that stretch. PASS if A is within 5% of 2^EN in at least 90%
   of 300 random cases.
T4 LEAK. Part of the universe is out of reach, so the system starts mixed, with
   3 to 6 levels. PASS if A is within 5% of 2^EN in at least 90% of 300 cases.
"""
