## Abstract {.unnumbered}

It sounds easier to say which of two events came first than to say when each one happened. We ask whether it is cheaper in energy. Each event sends out a messenger, and the two events have no other contact. The messengers may be entangled. A reader must name the order whenever the events are at least a time $\tau$ apart. We prove three things. First, no messengers with a lowest energy can make the order certain, however much energy they have. Second, if the messengers together hold at most $E$, the least chance of error falls as

$$\varepsilon\sim e^{-E\tau/\hbar},$$

up to powers of $E\tau/\hbar$. That is the same law as for telling the time to within $\tau$. Third, if each messenger has its own limit, the poorer one decides. So order is not a cheap substitute for time. The way out is contact: if the second event can look at a mark left by the first, order can be had for no energy at all. The results rest on proof, and the exact power of $E\tau/\hbar$ in front is open. Of seven tests with rules fixed in advance, six passed and one failed as written, because of a flaw in the test. That order cannot be read below a time of about $\hbar/E$ was argued before from models, and we credit it. We found no earlier statement of the law or of the three proofs.

## The question

[The Inner Simulation](../../paper.html) says that each of us renders time, and that a common world comes from comparing. Two earlier papers put a price on that. [Telling time](../the-price-of-telling-time/index.html) costs energy for every tick, and [telling an event](../the-price-of-an-event/index.html) costs energy for its place and its moment.

But perhaps a common world does not need common times. It might need only a common *order*: this happened before that. Cause and effect need no more.

> **Is it cheaper to agree on what came first than on when?**

We hoped that it was. It is not.

## The rules

Event A happens at a time $t_A$ and event B at $t_B$. Each one sends out a messenger, or shapes its part of a pair that was prepared beforehand. The events have no other contact. The messengers can be anything that has a lowest energy. A reader collects both and says "A first" or "B first". The reader may know the time of A, or have no clock at all.

We ask for a guarantee. Let $\varepsilon$ be the largest chance of a wrong answer over all pairs of events that are at least $\tau$ apart, in either order.

::: {.fig data-fig="order" data-cap="**Figure 1. Reading the order.** The bars count readings of the time from A to B, for the pair of messengers in Theorem 2. The true gap is $+\tau$. Readings left of zero give the wrong order. More energy makes the pattern narrower."}
:::

## Order is never certain

**Theorem 1.** *No messengers with a lowest energy can tell the order of all pairs of events at least $\tau$ apart without error.*

*Proof.* Fix the time of A. The messenger from B is shifted by the gap $\delta=t_B-t_A$, so the joint state is $e^{-iH\delta/\hbar}\psi$, where $H\ge0$ is the energy of B's messenger. If the order is certain, each state with $\delta\ge\tau$ must be perfectly distinct from each state with $\delta\le-\tau$. So the function

$$g(s)=\langle\psi|e^{-iHs/\hbar}|\psi\rangle$$

is zero for every $s\ge2\tau$. Because $H\ge0$, $g$ extends to a bounded analytic function on one side of the real line. Such a function cannot vanish on a whole stretch of the line unless it is zero everywhere. But $g(0)=1$. For a mixed state the argument holds for each pure part. $\blacksquare$

This is a close relative of Hegerfeldt's theorem, that a system with a lowest energy cannot be kept strictly inside a box [@1]. The theorem needs gaps without an upper limit. If it is known that the gap is never more than some $T$, a finite energy can be enough.

## The law

**Theorem 2.** *Let the two messengers together never hold more than $E$ above their lowest energy, and let $x=E\tau/\hbar$. Then*

$$\frac{\varepsilon}{1-\varepsilon}\ge L(x),\qquad L(x)\simeq\sqrt{\frac2{\pi x}}\;e^{-x}\ \text{ for large }x,$$

*and there is an entangled pair that needs no clock and has*

$$\varepsilon\le\tfrac12\big(1-\lambda_0(x/2)\big)\simeq\sqrt{2\pi x}\;e^{-x} .$$

*Here $L(x)$ is the error of the best approximation of a sudden step by waves of limited frequency, and $\lambda_0$ is the largest share of such a wave that fits into a window of time.*

*Proof of the lower bound.* Let $f(\delta)$ be the chance that the reader says "A first". It has the form $\langle\psi|e^{iH\delta/\hbar}\,\Pi\,e^{-iH\delta/\hbar}|\psi\rangle$ with $0\le\Pi\le1$ and $0\le H\le E$. So $f$ contains only frequencies up to $E/\hbar$. It must be at most $\varepsilon$ for $\delta\le-\tau$ and at least $1-\varepsilon$ for $\delta\ge\tau$. Stretch it to $(2f-1)/(1-\varepsilon)$. This differs from $-1$ and from $+1$ by at most $\varepsilon/(1-\varepsilon)$ on the two sides. Eremenko and Yuditskii found the least possible difference for functions of this kind, and it is $L(x)$ [@2]. $\blacksquare$

*A second route,* without their theorem. Set $\tau=1$ and let $h$ be any such function that is within $\eta$ of $-1$ and $+1$ on the two sides. Consider

$$\frac{h(z)}{(z^2-1)\cos\!\big(x\sqrt{z^2-1}\big)} .$$

Its poles are at $\pm1$ and at $\pm z_k$ with $z_k=\sqrt{1+w_k^2}$ and $w_k=(k+\frac12)\pi/x$. All of them lie where $h$ is known to within $\eta$. On large contours it falls off as $1/z^2$, so its residues add up to zero. Now replace $h$ by the exact step. Its residues do not add up to zero but to $2A$, where

$$A=\frac1{2\pi}\int_{-\infty}^\infty\frac{dy}{(1+y^2)\cosh\!\big(x\sqrt{1+y^2}\big)} .$$

The sizes of the weights add up to $2V$ with $V=\frac12+\sum_k\frac1{x\,w_kz_k}$. Hence $\eta\ge A/V$. This falls as $e^{-x}$, up to powers and a logarithm of $x$. $\blacksquare$

*Proof of the upper bound.* Prepare the pair as $\int a(\omega)\,|\omega\rangle_B|E-\omega\rangle_A\,d\omega$ with $0\le\omega\le E$. The total energy is fixed, so a common shift of both events changes nothing and no clock is needed. The reader measures the gap. The reading is off by a random amount whose spread is the Fourier transform of $a$. With the best $a$, found by Slepian and Pollak [@3], the share of readings that are off by more than $\tau$ is $1-\lambda_0(x/2)$. Half of these are off towards the wrong side. $\blacksquare$

**Order costs as much as time.** To tell the *time* of one event to within $\tau$, the best messenger with energy up to $E$ fails with chance $1-\lambda_0(x/2)$. This is twice the number above. So the energy for telling order and the energy for telling time grow in the same way.

| Chance of error | Order: at least | Order: enough | Time to within $\tau$ |
|:---|:---|:---|:---|
| 1 in 100 | 3.7 | 6.2 | 7.0 |
| 1 in 1,000 | 5.8 | 8.8 | 9.5 |
| 1 in a million | 12.3 | 16.1 | 16.8 |
| 1 in a billion | 19.0 | 23.2 | 23.9 |

The table gives $E$ in units of $\hbar/\tau$. Each further factor of ten costs about $2.3\,\hbar/\tau$. For events a femtosecond apart that is 1.5 electronvolts.

::: {.fig data-fig="law" data-cap="**Figure 2. The law.** The least chance of naming the wrong order lies between the two solid lines. The upper one is reached by the pair in Theorem 2. The dashed line is for telling the time of one event to within $\tau$."}
:::

**A better clock does not help.** The lower bound allows the reader to know the time of A exactly. The pair that comes close to it needs no clock at all.

**Theorem 3.** *If the messengers have separate limits $E_A$ and $E_B$, Theorem 2 holds with the smaller of the two in place of $E$.*

*Proof.* Fix the time of A and move only B. Then only B's energy enters $f$, so the lower bound holds with $E_B$. The same goes for A. The pair in Theorem 2, built with the smaller limit as its total, respects both limits. $\blacksquare$

So a bright flash cannot make up for a faint one. An event with little energy to spare cannot be reliably placed in order by anyone, however well the other events are marked.

## Contact

The proofs assume that the two events have no contact. That is what makes order cost as much as time.

Suppose instead that both happen at one place. A flips a switch whose two positions have the same energy. When B happens, it copies the position of the switch into its own messenger. Whoever reads that messenger learns whether A had already happened. The switch and the copy need no energy that is not given back, and the answer does not depend on the size of the gap, as long as each event is quicker than the gap.

**So order is free where things meet, and costs as much as time where they do not.** In the first case nobody works out the order afterwards. It is made on the spot, by one event acting on the other.

If the two events are at different places, A can send word to B. But then B must be able to tell whether the word has already arrived. That is again a question of order, now at B's place, and the messenger that carries the word pays for it.

## What it means

**The hope was wrong.** We had hoped that a shared world of before and after would be cheaper than a shared world of times. For events without contact, it is not.

**What it says about the theory.** The Inner Simulation says that a common time comes from comparing. This result does not prove that. But it narrows how such a world could be built. The cheap way to a shared order is not to compare notes about separate events. It is for things to touch. A chain of contacts, each leaving its mark on the next, carries an order that everyone can read, and no clock is needed. That is close to what physicists mean by cause and effect.

**There is always some doubt.** For events that never touched, the order anyone reports has a chance of being wrong that never reaches zero. For everyday gaps it is absurdly small. For two single particles of visible light sent out a femtosecond apart it is not.

## Tests

The rules for each round were committed to the repository before its first run.

**Round one. Four passed and one failed as written.**

| Test | Result | What happened |
|:---|:---|:----------|
| **The two routes:** do both lower bounds and the reached error stand in the right order for $x=1$ to $8$? | **Failed** | At $x=1$ the computed $L$ was below our bound. The computation saw only gaps up to $60\tau$, and its functions could cheat further out. |
| **The rate:** do both sides fall by a factor within 15% of $e$ for each unit of $x$, from 15 to 20? | **Passed** | 2.82 and 2.63, where $e$ is 2.72. |
| **An attack:** can a search over states and measurements beat the bound? | **Passed** | It came within 0.04% at $x=1$ and never went below. |
| **A simulation:** 400,000 pairs of events, a reader without a clock, $x=3$. | **Passed** | 11.51% wrong. The state predicts 11.50%. |
| **Separate limits** | **Passed** | But in effect it repeated the attack above, so it counts for little. |

**Round two. Both passed.**

| Test | Result | What happened |
|:---|:---|:----------|
| **The two routes again,** with functions that behave for all gaps. | **Passed** | In the right order everywhere. At $x=8$ the computed $L$ was within 5% of the formula. |
| **Separate limits again,** with two entangled messengers of 10 levels each and a joint search. | **Passed** | Never below the bound for the poorer one. |

## What is new and what is not

Oppenheim, Reznik and Unruh studied which of two particles arrives first [@4]. From models of detectors they argued that the order cannot be found if the gap is below about $\hbar/E$. They leave a general proof open, and give no law for the chance of error. In their model the *sum* of the two energies sets the limit. For the guarantee asked for here it is the smaller one. The settings differ: they use typical energies of particles that meet a detector, and we use upper limits and allow any measurement.

The approximation theorem is due to Eremenko and Yuditskii [@2], the best window functions to Slepian and Pollak [@3], and the idea behind Theorem 1 to Hegerfeldt [@1].

What this paper adds is the use of these for order: that it is never certain, the exponential law with its exact rate, the match with telling time, and the rule of the poorer messenger. We found no earlier statement of these in several searches.

## Limits

- **The factor in front is open.** Our two bounds differ by a factor of about $\pi x$.
- **$E$ is an upper limit, not an average.** Theorem 1 holds for any energy. For Theorem 2 with a limit on the average only, we have no law.
- **It is a guarantee for every gap above $\tau$.** For one known gap $\tau$ in either order, certainty takes only $E=\pi\hbar/2\tau$.
- **One place for each event, and no gravity.**
- **It has not been peer reviewed.**

## Conclusion

Which came first is as hard a question as when. Between things that never touch, it can be answered only at the full price of time, and never with certainty. Between things that touch, it answers itself.

## Methods {.unnumbered}

The error $L$ was computed by linear programming. The values of $\lambda_0$ come from 36 Gauss points with 40 digits. The search alternates between the best measurement for a state and the best state for a measurement. Everything can be reproduced with [`tests.py`](tests.py) and [`tests_two.py`](tests_two.py), in under a minute.

## References {.unnumbered}

::: {#refs-list}
1. Hegerfeldt, G. C. (1985). Violation of causality in relativistic quantum theory? *Physical Review Letters*, 54, 2395–2398.
2. Eremenko, A., & Yuditskii, P. (2007). Uniform approximation of sgn(x) by polynomials and entire functions. *Journal d'Analyse Mathématique*. [arXiv:math/0604324](https://arxiv.org/abs/math/0604324)
3. Slepian, D., & Pollak, H. O. (1961). Prolate spheroidal wave functions, Fourier analysis and uncertainty, I. *Bell System Technical Journal*, 40, 43–63.
4. Oppenheim, J., Reznik, B., & Unruh, W. G. (2000). Temporal ordering in quantum mechanics. [arXiv:quant-ph/0003130](https://arxiv.org/abs/quant-ph/0003130)
:::
