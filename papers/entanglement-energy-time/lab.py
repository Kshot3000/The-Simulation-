"""A test someone could run: pass rules, committed before the first run.

Clock: N equally spaced levels n. System: a qubit. The prepared state is
|Psi> = sum_n |n> (x) c_n. Reading t of the clock is the measurement direction
|t> ~ sum_n exp(+2 pi i n t / T)|n>, so the system seen at t is psi(t) = sum_n c_n exp(-2 pi i n t / T).
Measured quantities:
  A   = 2 x the chance of telling two chosen moments apart by measuring the system;
  2^E = (Tr sqrt(rho_C))^2 from tomography of the clock alone. This counts the clock's
        entanglement with everything else, so noise can only be to the test's disadvantage.
A steady clock obeys A <= 2^E (What Time Costs, Theorem 5). A clock that waits need not.
So the witness is W = A - 2^E, and W > 0 rules out every steady clock.

Derived by hand beforehand: three levels, c_0 = (1,0)/sqrt 2, c_+1 = (1,1)/sqrt 8,
c_-1 = (-1,1)/sqrt 8 has equally likely readings, moments at 0 and T/2 that are perfectly
distinct, A = 2 and 2^E = 1 + sqrt(3)/2 = 1.866, so W = 0.134.

White noise: the state is v |Psi><Psi| + (1-v) I/(2N). v* = least v with W > 0.
L1 PASS if a search over all three-level states with equal readings finds no larger W than
   0.134 at v = 1 (within 0.001): the hand-made state is the best with three levels.
L2 (guess) PASS if some state with N <= 5 levels has v* below 0.95.
L3 (check) PASS if every state found obeys the closed-loop form of Theorem 3 (within 1e-3 in 2^E).
L4 (check) PASS if 20,000 random steady clocks with random noise never give W > 1e-9.
"""
