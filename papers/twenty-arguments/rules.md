# Rules fixed before the first run

Written and pushed on 29 December 2026, before `tests.py` was run. Lenski and colleagues published a related experiment in 2003 and found that complex functions can evolve, so the likely outcome was known.

**Question.** Argument 9 says a system that stops working when any one part is removed cannot be built step by step without guidance. Is that true in principle?

**Model.** A genome is a list of 16 NAND gates. Each takes two inputs from the three signals or from earlier gates. The target is a circuit that says whether an odd number of its three signals are on. Each generation makes four copies with random changes (each connection is redrawn with chance 1 in 16) and keeps the best, ties going to a changed copy. 200 separate runs, 20,000 generations each.

- *Steps help:* simpler circuits earn credit: AND of two signals (1), OR of two (2), odd-one-out of two (4), target (8).
- *No steps:* only the target earns credit.

**Irreducible** means: among the gates the target depends on, fixing any one of them permanently on, or permanently off, breaks the target.

**Test 1.** *The argument fails in this model* if at least half of the "steps help" runs reach the target and at least half of those are irreducible. Otherwise it stands.

**Test 2.** *Critics are right that useful steps matter* if "no steps" runs reach the target less than half as often as "steps help" runs.

**What this cannot show.** It cannot show that any real biological system arose this way. The rewards are chosen by the model's author.

**Ratings of the 20 arguments** are judgements, not tests. Strongest: the facts hold and no reply removes the argument. Fair: the facts mostly hold and the replies are serious. Weak: the facts hold at most in part, or a good natural explanation exists. Against the evidence: the main factual claim is contradicted by published findings.
