# The Inner Simulation

You live in a simulation, and you are running it. Not on an alien computer: in your head. This repository holds the paper, the animated website, and the code behind both.

![One hundred quantum parts settle into a flat sheet of space, using only how strongly they are entangled](assets/space-from-entanglement.gif)

*Computed, not drawn by hand: space recovered from quantum entanglement alone.*

- **Website:** https://kshot3000.github.io/The-Simulation-/
- **Paper with animated figures:** [on the site](https://kshot3000.github.io/The-Simulation-/paper.html)
- **Paper as PDF:** [paper/the-inner-simulation.pdf](paper/the-inner-simulation.pdf)
- **Shorter papers, one question each:** [papers/](papers/), starting with [Memory That Never Miscorrects](papers/memory-that-never-miscorrects/memory-that-never-miscorrects.pdf), [What Time Costs](papers/what-time-costs/what-time-costs.pdf), [The Case for Creation](papers/the-case-for-creation/the-case-for-creation.pdf), [Chance or Creation?](papers/arguments-for-a-creator/chance-or-creation.pdf), [Entanglement, Energy and Time](papers/entanglement-energy-time/entanglement-energy-time.pdf), [An Observer's Time](papers/an-observers-time/an-observers-time.pdf), [Time Needs a Majority](papers/time-needs-a-majority/time-needs-a-majority.pdf) and [The Price of Telling Time](papers/the-price-of-telling-time/the-price-of-telling-time.pdf)

## The theory in five claims

| Claim | Standing |
|:--|:--|
| 1. Every observer experiences a rendering, not reality itself | Established for perception |
| 2. Reality is there, and it limits every rendering | Supported |
| 3. Space and time belong to the rendering | Speculative, actively researched |
| 4. A complete universe can still be written partly by the choices inside it | Philosophical position |
| 5. Something beyond the brain may do the experiencing | Open; not favored by current evidence |

Forty tests with pass rules fixed in advance gave sixteen passes, twenty-two failures and two unresolved results. Nineteen of them pushed the first six passes into harder settings. The theory was revised to fit. The proposal that space and time both end where entanglement ends went against the evidence twice and is no longer held as stated. A corrected version, that neither can outlast a system's entanglement with everything else, is proven inside a simple model in [What Time Costs](papers/what-time-costs/what-time-costs.pdf). The theory is not proven. The paper lists what would refute each claim. It has not been peer reviewed.

## Run it yourself

```sh
python3 code/space_from_entanglement.py   # the experiment; needs numpy and scipy
python3 code/black_hole_clocks.py         # what hovering and falling observers see
python3 code/exact_results.py             # exact results 1 to 4
python3 code/tests.py                     # the first six tests
python3 code/private_worlds.py            # is each of us in a private world? needs luxpy, numpy below 2.4
python3 code/fourth_dimension.py          # is there a fourth dimension? takes a few minutes
python3 code/black_hole_entanglement.py   # entanglement inside a black hole (about 3 minutes)
python3 code/black_hole_follow_up.py      # checks made after seeing that result
python3 code/mind_tests.py                # consciousness and meaning: exact results and tests
python3 code/mind_followups.py            # why those tests failed; takes a few minutes
python3 code/harder_tests.py              # the six passed tests, made harder; needs luxpy, a few minutes
python3 code/harder_followups.py          # five predictions drawn from the failures
python3 code/harder_exploration.py        # the runs that suggested them
python3 code/null_comparison.py           # baseline for unrelated sources
python3 code/build_paper.py --pdf         # rebuild the paper; needs pandoc, Playwright and Chrome
python3 code/build_papers.py --pdf        # rebuild the shorter papers
python3 papers/what-time-costs/tests.py   # its first tests; also needs cvxpy, about 2.5 minutes
python3 papers/the-price-of-telling-time/tests.py  # energy to keep time and to tell it, seconds; mistakes.py takes 5 minutes
python3 papers/time-needs-a-majority/tests.py      # what several observers can tell alone and together, about 1 minute; round_two.py takes 7, shared.py half a minute
python3 papers/an-observers-time/tests.py          # moments an observer can tell apart in a closed universe, seconds; round_two.py takes 1.5 minutes
python3 papers/entanglement-energy-time/tests.py  # search for cheaper histories; also needs jax, about 2 minutes
python3 papers/entanglement-energy-time/check.py  # checks of the proof, about 1 minute
python3 papers/entanglement-energy-time/many.py   # three to six moments, under a minute; many_check.py is a second route
python3 papers/entanglement-energy-time/clock.py  # the clock's own bill, about 1.5 minutes; clock_check.py is a second route
python3 papers/entanglement-energy-time/ground.py  # clocks with a lowest energy, seconds; ground_check.py checks uneven readings
python3 papers/entanglement-energy-time/lab.py  # a small laboratory test, seconds; lab_check.py works out noise and run counts
python3 papers/memory-that-never-miscorrects/tests.py  # memory codes: checks every code, quick searches; --long reruns the 7-check-bit proof (needs gcc)
python3 papers/the-case-for-creation/tests.py   # eclipses and dark energy; seconds
python3 papers/the-case-for-creation/weigh.py   # how the judgements change the answer
python3 papers/arguments-for-a-creator/tests.py        # can small steps build a system that needs all its parts?
python3 papers/arguments-for-a-creator/longer.py       # the same, ten times longer; a few minutes
python3 papers/arguments-for-a-creator/probability.py  # chance, law, many universes or creation
python3 papers/arguments-for-a-creator/yardstick.py    # the same, with one yardstick
```

Edit the paper in `paper/paper.md`, then rebuild.

## Reference check

References 3, 4, 8, 11, 12, 14, 17, 18, 19, 22, 23, 29 to 34, 41 to 46, 49 to 56, 58, 59, 61 to 64 67 to 70, 72, 74, 76 and 77 were matched against online records while the paper was being written. The others were cited from memory, and their details should be checked before the paper is submitted anywhere.

## Credits

By Kyle Cox. Fonts are used under the SIL Open Font License; see `assets/fonts`.
