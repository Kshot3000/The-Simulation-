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

## Follow-up, written after the first run and before the second

The first run gave "argument stands" by the rule above: only 9 of 200 runs reached the target with steps, and 2 of 200 without. Yet 8 of those 9 circuits were irreducible, which is what the argument says cannot happen. That suggests the obstacle is time, not possibility. If the chance per generation stays constant, ten times as many generations should lift 4.5% to about 37%.

**Test 3.** The same model with new random numbers and 200,000 generations. *Time is the obstacle* if at least 25% of "steps help" runs reach the target and at least half of those are irreducible. Otherwise that explanation fails. The verdict of Test 1 is not changed by this.

## The probability estimate, fixed before the first run

`inputs.json` holds every judgement. Evidence is grouped into seven bundles so that related examples count once. Biology that evolution explains counts as neutral and is left out. For each starting point, 100,000 sets of inputs are drawn, each spread evenly on a log scale between its two limits. Reported for each: the middle answer, the span holding 90% of answers, and the two extremes (every input at its least and most favorable to creation). Also reported: chance against creation with nothing else allowed. The inputs will not be changed after the first run. The full range must be reported next to any single number.

## A second estimate with one yardstick, written after the first estimate was seen

The first estimate used a hand-set range for every entry. To limit bias, the second uses the same four grades for every explanation. All explanations start equal.

- **Predicted** (0.5 to 1): follows from the definition of the explanation and accepted science, with nothing added.
- **Allowed** (0.1 to 0.5): neither predicted nor surprising. This is the default.
- **Surprising** (0.01 to 0.1): a published figure or a test, corrected for looking in many places, gives a chance in this range, or the definition gives a reason to expect otherwise.
- **Nearly excluded** (0.000001 to 0.01): the same, for smaller chances.

Creation is scored twice. *A creator, nothing more:* a mind intended the universe, and we do not claim to know why. *A creator who cares:* a good mind that wanted life, minds, and to be understood. The second predicts more because it assumes more, and this must be said wherever its result appears. Both results are reported whichever way they come out.
