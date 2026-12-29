"""Clocks that disturb what they time. Pass rules, committed before the first run.

An interacting clock can put the system through any history |psi_1>, ..., |psi_M>:
it may push, pause or scramble the system differently at each reading. E is the
logarithmic negativity between the system and everything else.

Derived by hand beforehand:
  Ceiling for any clock at all: A <= sqrt(M 2^E). (Steady clocks obey A <= 2^E.)
  Exact price of k perfectly distinct moments among M equally likely readings:
      2^E >= [ (k-1)/sqrt(M) + sqrt(1 - (k-1)/M) ]^2, reached by a clock that waits.
  So for fixed k the price falls toward zero as M grows, and is never zero.

I1 PASS if a numerical search over histories (60 random k <= 6, M <= 60, 4 starts
   each, mixed states allowed) never gets below the price by more than 1e-6 and
   always gets within 1e-3 of it.
I2 PASS if 2^E <= A <= sqrt(M 2^E) in all 200 universes of I3 (to 1e-4).
Not known beforehand:
I3 PASS if the steady law A = 2^E still holds within 5% in at least 90% of 200
   universes whose clock gives the system a random kick at every reading
   (2 to 5 levels, 12 readings, kick strength 0.01 to 3, spread evenly in log).
"""
