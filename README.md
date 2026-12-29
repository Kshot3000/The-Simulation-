# The Inner Simulation

You live in a simulation, and you are running it. Not on an alien computer: in your head. This repository holds the paper, the animated website, and the code behind both.

![One hundred quantum parts settle into a flat sheet of space, using only how strongly they are entangled](assets/space-from-entanglement.gif)

*Computed, not drawn by hand: space recovered from quantum entanglement alone.*

- **Website:** https://kshot3000.github.io/The-Simulation-/
- **Paper with animated figures:** [on the site](https://kshot3000.github.io/The-Simulation-/paper.html)
- **Paper as PDF:** [paper/the-inner-simulation.pdf](paper/the-inner-simulation.pdf)

## The theory in five claims

| Claim | Standing |
|:--|:--|
| 1. Every observer experiences a rendering, not reality itself | Established for perception |
| 2. Reality is there, and it limits every rendering | Supported |
| 3. Space and time belong to the rendering | Speculative, actively researched |
| 4. A complete universe can still be written partly by the choices inside it | Philosophical position |
| 5. Something beyond the brain may do the experiencing | Open; not favored by current evidence |

Six tests with pass rules fixed in advance gave three passes and three failures, and one of the passes was later judged unresolved. The theory was revised to fit. A second round asked whether entanglement runs out toward the center of a black hole; it freezes instead, so that conjecture is not supported. The theory is not proven. The paper lists what would refute each claim. It has not been peer reviewed.

## Run it yourself

```sh
python3 code/space_from_entanglement.py   # the experiment; needs numpy and scipy
python3 code/black_hole_clocks.py         # what hovering and falling observers see
python3 code/exact_results.py             # the four exact results
python3 code/tests.py                     # the six tests
python3 code/null_comparison.py           # baseline for unrelated sources
python3 code/black_hole_entanglement.py   # round 2: entanglement inside a black hole (about 3 minutes)
python3 code/black_hole_follow_up.py      # checks made after seeing round 2
python3 code/build_paper.py --pdf         # rebuild the paper; needs pandoc, Playwright and Chrome
```

Edit the paper in `paper/paper.md`, then rebuild.

## Reference check

References 3, 4, 8, 11, 12, 14, 17, 18, 19, 22, 23, 29 to 34, 41, 43 and 44 were matched against online records while the paper was being written. The others were cited from memory, and their details should be checked before the paper is submitted anywhere.

## Credits

By Kyle Cox. Fonts are used under the SIL Open Font License; see `assets/fonts`.
