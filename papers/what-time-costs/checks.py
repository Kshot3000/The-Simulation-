"""Two exact counterexamples quoted in "What time costs", checked numerically."""
import numpy as np
from tests import best_guess, pure_joint, steady, two_to_EN

# 1. Ordinary entanglement entropy is the wrong counter.
p = np.array([.9, .1])
J, S = steady(np.sqrt(np.outer(p, p)).astype(complex), np.array([0, 1]), 2, range(2))
print("weights .9/.1: A =", round(2 * best_guess(S), 4), " 2^EN =", round(two_to_EN(J, 2, 2), 4),
      " 2^entropy =", round(2 ** -(p * np.log2(p)).sum(), 4))

# 2. A universe whose clock reading has been copied elsewhere: time without
#    clock-system entanglement. Eight perfectly distinct moments.
n = 8
psis = [np.exp(-2j * np.pi * np.arange(n) * t / n) / np.sqrt(n) for t in range(n)]
J = pure_joint(psis)
copied = J * np.kron(np.eye(n), np.ones((n, n)))
S = [np.outer(v, v.conj()) for v in psis]
print("clock not copied: A =", round(n * best_guess(S), 4), " 2^EN =", round(two_to_EN(J, n, n), 4))
print("clock copied:     A =", round(n * best_guess(S), 4), " 2^EN =", round(two_to_EN(copied, n, n), 4))
