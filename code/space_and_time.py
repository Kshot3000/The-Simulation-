"""Do space and time end together? Pass rules, committed before the first run.

Setting: a still and uniform universe. A clock AND a ruler (readings t and x) are
entangled with a system whose levels carry energy E and momentum k. Someone who
holds the system guesses when, where, or both. Advantage = best chance of being
right / chance of a blind guess. For a pure state with weights p(E,k):
  both:             A_tx = (sum over (E,k) of sqrt p(E,k))^2 = 2^(log negativity)
  when, place known: A_t = (sum over E of sqrt p(E))^2
  where, time known: A_x = (sum over k of sqrt p(k))^2

Derived by hand beforehand, so S1 only checks algebra and code:
  max(A_t, A_x) <= A_tx, so with no entanglement space and time end together.
  Either can end alone: two momenta with one energy give space without time, and
  two energies with one momentum give time without space.
  A_tx can exceed A_t * A_x for specially chosen weights.

S1 PASS if an independent optimiser matches all three formulas to 1e-4 in 60
   random universes on a 4 x 4 grid of readings.
Not known beforehand:
S2 PASS if A_tx <= A_t * A_x in at least 95% of 20,000 random weightings
   (Dirichlet, random concentration, grids from 2 x 2 to 8 x 8).
S3 The same rule for 5,000 random states of a relativistic field: zero to three
   particles on a ring, momenta -3..3, random mass, energies rounded to a grid.
S4 SPACE FIRST? For those field states, PASS if A_x >= A_t in at least 95%.
"""
