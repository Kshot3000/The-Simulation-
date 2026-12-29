"""How fast does a far-away clock appear to run, seen from near a simple
(non-rotating) black hole? Light arrives from directly overhead.

  hovering at r:                    1 / sqrt(1 - rs/r)      -> infinity at rs
  falling freely from far away:     1 / (1 + sqrt(rs/r))    -> 1/2 at rs, 0 at r = 0

The second formula is checked here by tracing light rays numerically in
Gullstrand-Painleve (river) coordinates, which are regular at the horizon.
Units: rs = c = 1.
"""
import numpy as np
from scipy.integrate import solve_ivp

def arrival(T0, R=200.0):
    """Ray leaves r=R at time T0; the faller passes R at T=0. Return meeting r."""
    fall = lambda T: max(R ** 1.5 - 1.5 * T, 0) ** (2 / 3)
    ray = lambda T, r: [-1 - 1 / np.sqrt(max(r[0], 1e-9))]
    hit = lambda T, r: r[0] - fall(T)
    hit.terminal = True
    s = solve_ivp(ray, (T0, T0 + 5 * R), [R], events=hit, rtol=1e-10, atol=1e-12, max_step=.2)
    return s.t_events[0][0], s.y_events[0][0][0]

if __name__ == "__main__":
    R, end = 200.0, 200.0 ** 1.5 / 1.5
    lag = lambda r: (r - 2 * np.sqrt(r) + 2 * np.log(1 + np.sqrt(r)))   # integral of dr/(1+1/sqrt r)
    print("  r/rs   traced   formula")
    for r in (4, 2, 1, .5, .25):
        T = end - r ** 1.5 / 1.5
        T0 = T - (lag(R) - lag(r)); h = .004
        (a, ra), (b, rb) = arrival(T0 - h), arrival(T0 + h)
        print(f"{r:6.2f}  {2*h/(b-a):7.4f}  {1/(1+np.sqrt(1/r)):7.4f}")
    for x in (.01, 1e-4):
        print(f"hover at {1+x} rs: outside runs {1/np.sqrt(1-1/(1+x)):.1f}x")
