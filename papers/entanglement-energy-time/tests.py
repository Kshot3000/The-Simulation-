"""Entanglement, energy and time: pass rules, committed before the first run.

A clock shows a system moving through pure states psi(t) for a total time T. The
system's energy spread never exceeds dE, so psi moves at angular speed <= dE/hbar.
Somewhere in that time it shows two perfectly distinct (orthogonal) moments.
E is the logarithmic negativity between clock and system, x = dE T / hbar >= pi/2.

Derived by hand beforehand, for any dimension and any driving:
    2^E >= 1 + 2 sqrt(d (1 - d)),   d = (pi - 2) / (4 x),
reached by starting at one moment, resting half way, and ending at the other.
For small E, in natural units:  E^2 dE T >= (pi - 2) hbar.

U1 PASS if a numerical search over discretised paths (dimensions 2, 3, 4; six
   values of x from 2 to 40; 4 random starts each) never gets below the bound by
   more than the discretisation error, 1%, of 2^E - 1, and gets within 3% of it.
Not known beforehand:
U2 RESTING HALF WAY IS WHAT THE SEARCH FINDS. PASS if, in at least 90% of the
   18 cases, the best path found spends most of its time within 0.15 radians of
   one state that is equally far (to 0.15 radians) from both moments.
U3 THREE MOMENTS. Guess: for k distinct moments the least E^2 dE T at large x
   grows as (k-1)^2. PASS if the k = 3 value at x = 300 is within 10% of 4 times
   the k = 2 value.
"""
