## Abstract {.unnumbered}

Recent work on quantum gravity suggests that a closed universe with nobody in it has only one possible state. Nothing can happen in it, and there is no time. Harlow, Usatyuk and Zhao showed that an observer changes this: what can be told apart then depends on how much the observer records. This paper asks how many *moments* such an observer can tell apart. In their simplest model the answer is

$$A\;\to\;2^{E},$$

where $E$ is the entanglement between the observer's own record and its surroundings, measured by the logarithmic negativity. The result needs a long history and a record in which no single entry dominates. For short histories, the chance of mistaking one moment for another is set by a different measure of the same entanglement. So two observers in one and the same universe can have different amounts of time, and an observer entangled with nothing has none. There is a rival rule for how an observer enters. Under it the answer is different: the universe sets the number of moments, and an observer's own record shows almost none of them unless it is larger than the universe's own space. The proof is short and rests on a model, not on an accepted theory of quantum gravity. Of fourteen tests with rules fixed in advance, seven passed and seven failed as written. The failures corrected the first version of the claim. We found no earlier statement of the result.

## The question

[The Inner Simulation](../../paper.html) proposes that each of us lives in a version of reality of our own. [What Time Costs](../what-time-costs/index.html) showed that in a still universe moments are paid for with entanglement. Do those two ideas meet? Can the amount of time there is depend on who is looking?

There is a place in current physics where they may. When theorists count the states of a closed universe, one with no edge and nothing outside, several arguments give the answer *one* [@1; @2]. A single state leaves no room for anything to happen. In 2025 two groups proposed the same way out: include an observer in the count [@1; @2].

> **If an observer is what makes a closed universe more than a single state, how much time does an observer get?**

## The model

We use the simplest model of Harlow, Usatyuk and Zhao [@1]. The observer keeps a record, which reads $a=1,\dots,d$ with weights $p_a$. The record is copied into the surroundings, as any ordinary record is, by light and air and memory. The rest of the universe is in some state $|m\rangle$. The rules of gravity are replaced by one large random matrix. What is left of $|m\rangle$ is then a state of the record alone:

$$x_m=\sum_a\sqrt{p_a}\;w_{am}\,|a\rangle .$$

The numbers $w_{am}$ are real, independent and random, with average square 1.

Let $|1\rangle,\dots,|M\rangle$ be a history: $M$ moments of the rest of the universe that would be perfectly distinct if gravity were left out. The observer is in one of them, each equally likely, and guesses which. Let $A$ be $M$ times the best possible chance of being right. If $A=1$ all moments look the same. If $A=M$ they can all be told apart.

**Two measures of the observer.** The record and its copy are entangled. Their logarithmic negativity $E$ [@3] and their Rényi entropy $S_2$ are given by

$$2^E=\Big(\sum_a\sqrt{p_a}\Big)^2,$$

$$2^{-S_2}=\sum_ap_a^2 .$$

If the $d$ records are equally likely, both are $\log_2d$. Otherwise $E$ is larger.

::: {.fig data-fig="world" data-cap="**Figure 1. One universe, many observers.** Computed for one random universe with 24 moments. The gold hand is the true moment. The blue bars show how likely each answer is for the chosen observer. Only the observer changes when you move the slider."}
:::

## The result

**Theorem 1.** *Let $q$ be the largest of the weights $p_a$. As $q\to0$, for a history much longer than $d$ but much shorter than $e^{1/q}$,*

$$\frac{A}{2^E}\to1 .$$

*Proof.* Write $S=\sum_a\sqrt{p_a}$, so $2^E=S^2$, and let $\hat x_m$ be $x_m$ scaled to length one.

*Not less.* For any set of pure states, $A\ge(\operatorname{Tr}\sqrt{\bar\rho})^2$, where $\bar\rho$ is their average [@4]. When $M$ is much larger than $d$, the average settles down to the diagonal matrix with entries $p_a$, whose value is $S^2$.

*Not more.* Take any small $\delta$ and let $K$ be diagonal with entries $\frac{1+\delta}{1-\delta}S\sqrt{p_a}$. Its trace is $\frac{1+\delta}{1-\delta}S^2$. Call a moment *ordinary* if

$$\sum_a\frac{\sqrt{p_a}}S\,w_{am}^2\le1+\delta,$$

$$\sum_ap_a\,w_{am}^2\ge1-\delta .$$

For an ordinary moment $\langle\hat x_m|K^{-1}|\hat x_m\rangle\le1$, which means $|\hat x_m\rangle\langle\hat x_m|\le K$. Whatever measurement $\{\Pi_m\}$ is used to guess, the ordinary moments together contribute at most $\sum_m\operatorname{Tr}\Pi_mK=\operatorname{Tr}K$ to $A$. Each other moment contributes at most 1. In both sums the weights add up to one and none is larger than $q$, because $S\ge1/\sqrt q$. A standard bound on sums of random squares then says that a moment fails to be ordinary with probability at most $2e^{-\delta^2/8q}$. So on average

$$A\;\le\;\frac{1+\delta}{1-\delta}\,2^E+2M\,e^{-\delta^2/8q}.$$

If $M$ is much smaller than $e^{1/q}$ in the sense that $q\ln M\to0$, let $\delta$ go to zero slowly enough and the last term vanishes. $\blacksquare$

**Short histories.** Two random moments overlap by $2^{-S_2}$ on average. For small overlaps the "pretty good" measurement [@5] mistakes one moment for another with a chance of about

$$\frac{M-1}4\;2^{-S_2}.$$

So the same record is described by two numbers. $S_2$ says how long the history can be before mistakes begin. $E$ says how many moments there are in the end.

**Very long histories.** If the history is exponentially long, the count creeps above $2^E$ towards $d$, the number of possible records. For an ordinary observer that would take a history of absurd length.

::: {.fig data-fig="grow" data-cap="**Figure 2. Everyone has a limit.** Computed, for observers with 8, 16, 32 and 64 equally likely records. While the history is short all of its moments can be told apart. Then each observer reaches a limit of its own."}
:::

## Two rules for an observer

So far the universe itself was taken to be so large that it never sets a limit. Let its own space have size $D$. In the models $D=e^{2S_0}$, where $S_0$ is the entropy that sets how strong the effects of gravity are. There are also two published rules for how an observer enters. Akers and colleagues wrote both as maps [@7], and the counts can be worked out for each.

**Rule 1: the record is copied** [@1]. Everything, the observer included, is then pressed through the universe's space.

$$x_m=\sum_{a=1}^d\sum_{b=1}^D\sqrt{p_a}\,U_{ab}Y_{bm}|a\rangle .$$

**Rule 2: the observer is left alone** [@2]. Only the matter is pressed through that space. If the observer holds a record of the matter, a moment becomes

$$x_m=\sum_{a=1}^d\sum_{b=1}^D\sqrt{p_a}\,w_{abm}|a\rangle|b\rangle .$$

The numbers in $U$, $Y$ and $w$ behave as independent random numbers when the maps are wide. The records below are equally likely.

**Theorem 2.** *For large records and universes, and long but not exponentially long histories:*

- *Under rule 1, $A\to N(d,D)$, which is the same when $d$ and $D$ trade places. It is close to the smaller of the two when they differ a lot, and $0.72\,d$ when they are equal.*
- *Under rule 2, an observer with a record of the matter can tell apart $(1+\sqrt{d/D})^2$ moments from that record alone. With everything together the count is $dD$.*
- *Under rule 2, an observer with no record of the matter can tell nothing alone. Everything together tells $D$ moments apart, whoever the observer is.*

*Proof.* Rule 1: turn to the directions in which $U$ is diagonal, with singular values $s_i$. Then $x_m$ is a record of the first kind, with weights $s_i^2/\sum_ks_k^2$. Theorem 1 gives

$$N(d,D)=\frac{\big(\sum_is_i\big)^2}{\sum_is_i^2}.$$

A matrix and its transpose have the same singular values, so $d$ and $D$ can trade places. The values 0.72 and "the smaller of the two" come from the known spread of singular values of a random matrix.

Rule 2: with a record, this is the state studied in [Time Needs a Majority](../time-needs-a-majority/index.html), with the universe's own space in the role of everyone else. Its Theorem 1 gives the count for the record alone. Together the $dD$ entries form one even record. Without a record of the matter the observer's state is the same in every moment, and the rest is an even record of size $D$. $\blacksquare$

::: {.fig data-fig="rules" data-cap="**Figure 3. The rule decides.** A universe of 10 units, $D=2^{10}$. Under rule 1 a larger observer has more time, until it is as large as the universe. Under rule 2 its own record tells it almost nothing until it is larger than the universe."}
:::

So the claim that time depends on the observer is a claim about rule 1. Under rule 2 time belongs to the universe. The number of moments is the same for every observer without a record of the matter, and a record of the matter can show them to its holder only if it is larger than the universe's own space.

How large would that be? Nobody knows $S_0$ for our universe. As a guess, take the entropy of the cosmic horizon, about $10^{122}$. Everything inside the observable universe has an entropy of about $10^{104}$ [@8]. If those are the right numbers, no observer could ever hold a large enough record under rule 2. Neither rule is known to be right. The two differ in what they say about time, and that is a way to compare them.

## What it means

All of this is under rule 1.

**Time belongs to the observer, in this model.** The universe is the same for everyone. The number of moments that can be told apart in it is not. It is fixed by the entanglement between the observer's own record and what surrounds it. This is for one observer, with everything else treated as matter. A follow-up, [Time Needs a Majority](../time-needs-a-majority/index.html), finds that when several observers share a universe, time belongs to the group that holds most of the records.

**No entanglement, no time.** If $E=0$ the record can only read one thing, and $A=1$. An observer that leaves no trace has no time, and neither does a universe with nobody in it.

**This limit is far from daily life.** To tell apart every Planck time since the Big Bang, about $8\times10^{60}$ of them, an observer needs $E$ of about 202 units. To do it with fewer than 1% mistakes takes $S_2$ of about 207. A brain, a book or a wristwatch leaves enormously more in its surroundings than that. If the model is right, we would not notice.

**What it says about the theory.** It supports one part of The Inner Simulation, inside a model: how much time there is can depend on the observer. It does not show that each of us has a private world. All observers here share one universe, and two with enough entanglement agree about every moment.

## Tests

The rules for each round were committed to the repository before its first run.

**Round one. One passed and three failed as written.**

| Test | Result | What happened |
|:---|:---|:----------|
| **Long history:** is $A$ within 5% of $2^E$ for four kinds of record with 64 entries? | **Failed** | Within 2% for two of them. For the two most uneven, $A$ was 11% and 20% above. |
| **Mistakes:** are they within 20% of $\frac M4\,2^{-S_2}$? | **Failed** | The formula was wrong. It must have $M-1$ in place of $M$, since a moment is never confused with itself. |
| **Square case:** for 64 moments and 64 even records, is $A$ within 3% of $0.7205\,d$, as Montanaro's formula [@4] suggests? | **Passed** | $0.722\,d$. |
| **Tiny records:** does the law hold within 10% for 8 entries? | **Failed** | Up to 35% above for the thermal record. |

These failures showed that the first claim was too broad. It needs every single weight to be small, which became the condition in the theorem.

**Round two. One passed and two failed as written.**

| Test | Result | What happened |
|:---|:---|:----------|
| **Corrected law:** does the gap close as records grow, to within 3% at 512 entries? | **Passed** | The thermal record went from 10.4% to 6.2%, 3.3% and 1.5%. |
| **Corrected mistakes:** within 10% for all four records at 512 entries? | **Failed** | Within 2.2% for three. For the record with weights $1/a$ the formula is almost half as large again as the true value. |
| **Very long history:** with 4 records and 20,000 moments, does $A$ pass 90% of $d$ while $2^E$ is below 65% of it? | **Failed** | $A$ reached all of $d$, as expected. But $2^E$ was 70% of $d$. The rule had been set from a wrong estimate. |

The record with weights $1/a$ is a useful warning. Its first entry keeps a sizeable weight however many entries there are, so the theorem does not apply, and $A$ stays 20% above $2^E$ at every size.

**Rounds three to five, on the two rules. Five passed and two failed as written.** Here the maps were built from random orthogonal matrices, as in the original papers.

| Test | Result | What happened |
|:---|:---|:----------|
| **Rule 1:** within 5% of $N(d,D)$ at sizes of 32 to 128? | **Failed** | 6% to 10% too high. The values for $(32,128)$ and $(128,32)$ agreed to 0.1%. |
| **Rule 2, record alone:** within 15% for three pairs of sizes? | **Passed** | The largest miss was 13%. |
| **Rule 2, together:** within 5% of $dD=256$? | **Passed** | 252 to 253. |
| **Rule 2, no record:** within 5% of $D=64$? | **Passed** | 63.9 to 64.1. |
| **Rule 1, larger sizes:** does the excess fall to below 3% at 512? | **Failed** | It fell only to 5.8% and 4.5%. |
| **The cause:** does a map that is too narrow raise the count by 2% to 6%? | **Passed** | By 5.5%. The test before had used a map only four times wider than the record. |
| **Rule 1, wide map:** the same test again. | **Passed** | From 6.5% to 0.9%, and from 8.4% to 1.9%. |

## What is new and what is not

The model, and the finding that an observer's entropy limits what can be told apart in a closed universe, are due to Harlow, Usatyuk and Zhao [@1]. They describe the size of the errors with $S_2$ and put the effective number of states at about the exponential of the observer's entropy. The lower bound in the proof and the value 0.7205 are Montanaro's [@4].

What this paper adds is the count of moments: that it tends to $2^E$, with the logarithmic negativity rather than any other entropy, that short and long histories are ruled by different measures, and when the law breaks. It also adds the count under the rival rule, and the comparison. The sizes of the spaces under each rule are from Akers and colleagues [@7]. We found no earlier statement of this in several searches. We could read some of the related papers only in part.

A first idea did not work out. We hoped that combining the law of [Entanglement, Energy and Time](../entanglement-energy-time/index.html) with gravity's limits on energy and entropy would give a new count of moments for any region of space. It does not. A region can hold so much entanglement that energy alone sets the count, and that count is Lloyd's known limit [@6].

## Limits

- **It is a toy model.** Gravity is replaced by a random matrix. No one knows whether our universe is closed, or whether the counting argument behind the model is right.
- **All copies count.** The result is for whoever can measure every copy of the record together. If one copy is out of reach, the count falls to at most $2\ln M+2$, as [Time Needs a Majority](../time-needs-a-majority/index.html) shows. Records with dates in them are not covered by either result.
- **There are two rules,** and they disagree. Nobody knows which one is right, if either is.
- **"Moment" has a narrow meaning:** a state that can be told apart from others. It says nothing about how time feels.
- **It has not been peer reviewed.**

## Conclusion

In a simple model of a closed universe, time needs someone to have it, and how much there is depends on that observer's entanglement with its surroundings. That is a precise version of an old thought, that time is partly in the eye of the beholder. It holds under one of two published rules. Under the other, time belongs to the universe. Whether it holds in our world is open.

## Methods {.unnumbered}

The best guess was found by an iterative method that also gives a proven ceiling. The two agreed to 0.4% or better in every long-history case. The four kinds of record have equal weights, weights proportional to $a$, weights falling exponentially (thermal), and weights $1/a$. Results are averages over 4 to 400 random universes. Everything can be reproduced with [`tests.py`](tests.py) (seconds), [`round_two.py`](round_two.py) (about a minute and a half), [`rules.py`](rules.py), [`rules_two.py`](rules_two.py) and [`rules_three.py`](rules_three.py) (a minute or less each) and [`figdata.py`](figdata.py).

## References {.unnumbered}

::: {#refs-list}
1. Harlow, D., Usatyuk, M., & Zhao, Y. (2026). Quantum mechanics and observers for gravity in a closed universe. *Journal of High Energy Physics*, 02 (2026) 108. [arXiv:2501.02359](https://arxiv.org/abs/2501.02359)
2. Abdalla, A. I., Antonini, S., Iliesiu, L. V., & Levine, A. (2025). The gravitational path integral from an observer's point of view. *Journal of High Energy Physics*, 05 (2025) 059. [arXiv:2501.02632](https://arxiv.org/abs/2501.02632)
3. Vidal, G., & Werner, R. F. (2002). Computable measure of entanglement. *Physical Review A*, 65, 032314. [arXiv:quant-ph/0102117](https://arxiv.org/abs/quant-ph/0102117)
4. Montanaro, A. (2007). On the distinguishability of random quantum states. *Communications in Mathematical Physics*, 273, 619–636. [arXiv:quant-ph/0607011](https://arxiv.org/abs/quant-ph/0607011)
5. Hausladen, P., & Wootters, W. K. (1994). A 'pretty good' measurement for distinguishing quantum states. *Journal of Modern Optics*, 41, 2385–2390.
6. Lloyd, S. (2002). Computational capacity of the universe. *Physical Review Letters*, 88, 237901. [arXiv:quant-ph/0110141](https://arxiv.org/abs/quant-ph/0110141)
7. Akers, C., Bueller, G., DeWolfe, O., Higginbotham, K., Reinking, J., & Rodriguez, R. (2025). On observers in holographic maps. [arXiv:2503.09681](https://arxiv.org/abs/2503.09681)
8. Egan, C. A., & Lineweaver, C. H. (2010). A larger estimate of the entropy of the universe. *The Astrophysical Journal*, 710, 1825–1834. [arXiv:0909.3983](https://arxiv.org/abs/0909.3983)
:::
