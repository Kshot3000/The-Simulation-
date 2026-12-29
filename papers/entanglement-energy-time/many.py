"""Three or more moments: pass rules, committed before the first run.

Derived by hand beforehand. For k mutually distinct moments and small entanglement,
the cost C = (E ln 2)^2 dE T / hbar is at least 4 R^2, where R is the least value of
    sum_i sin(b_i) sqrt(w_i G(b_i)),   sum_i cos(b_i)^2 = 1,
    G(b) = F(b) - F(max(b - pi/4, 0)),  F(a) = a/2 - sin(2a)/4,
    w = 1 for the first and last moment and 2 for the others.
Two explicit histories give ceilings. "Star": go from one resting state out to each
moment and back by the shortest way. "Chain": go straight from moment to moment and
rest at the best point on the way.

W1 FLOOR. PASS if a search over paths through k = 3, 4, 5, 6 moments never finds a
   cost more than 0.5% below the floor (0.5% allows for the discretised path).
Not known beforehand:
W2 STAR OR CHAIN IS BEST. PASS if for every k the best path found is within 3% of
   the cheaper of the two explicit histories.
W3 THE FLOOR IS NEARLY REACHED. PASS if for every k the best path found is within
   10% of the floor.
"""
