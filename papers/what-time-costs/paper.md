## Abstract {.unnumbered}

A universe can stand completely still as a whole and still have time inside it, if a clock in one part is entangled with the rest. How much time does a given amount of entanglement buy? This paper gives an exact answer for the standard model of such a universe. Let an observer inside look at everything except the clock and guess what the clock says. If the clock runs steadily and nothing has leaked away, the observer beats a blind guess by a factor of exactly $2^{E_N}$, where $E_N$ is the logarithmic negativity, a standard measure of entanglement. It follows that $M$ perfectly distinct moments need at least $\log_2 M$ units of entanglement, and that with none there is only one moment. When part of the universe has leaked away, the same number is still a ceiling. When the history is unsteady but nothing has leaked, it is a floor. The same law covers space: add a ruler, and places and moments are paid for from one budget of entanglement, so without any, space and time end together. Entanglement between two particular parts is not required, however. If the clock's reading has been copied elsewhere, time survives with none between clock and system. What can never run out while space or time remains is the system's entanglement with *everything else*. That holds for any clock, even one that disturbs what it times, but the price of a moment then changes: a clock that waits can buy many moments with very little entanglement, and the exact least price is given. Of six tests whose results were not known beforehand, three passed and three failed. The mathematics is known, some of it for decades. What is offered here is its reading as a count of moments and places.

## The question

In 1983 Page and Wootters showed how a motionless universe could contain time [@1]. The whole is one unchanging quantum state. Inside it, one part serves as a clock, and the rest looks different depending on what the clock reads. An experiment with two entangled photons has illustrated the idea [@2].

An earlier paper in this series, [The Inner Simulation](../../paper.html), used that model to show that the *average change* seen from inside equals a measure of entanglement. It then proposed that space and time both end where entanglement ends. An average is a blunt tool, though. A universe that flickers between two states and one that passes through a thousand can have similar averages. A sharper question is this:

> **How many moments can be told apart, and what do they cost?**

## The model

The clock has $N$ readings, $t=0,\dots,N-1$. The system is everything else we can look at. It has energy levels $E_k$ and, at reading $t$, is in the state $\rho_t=U^t\rho\,U^{-t}$ with $U=e^{-2\pi iE/N}$. Call the clock **steady** if the same $U$ acts at every tick, the whole cycle is included, and the energies are different whole numbers between $0$ and $N-1$.

If the system starts in a pure state with probability $p_k$ for level $k$, nothing has leaked, and the universe is the single unchanging state

$$|\Psi\rangle=\frac1{\sqrt N}\sum_t|t\rangle\otimes\sum_k\sqrt{p_k}\,e^{-2\pi iE_kt/N}|k\rangle .$$

If $\rho$ is mixed, some of the universe is out of reach. Call that a **leaky** universe.

**Measuring time.** Someone holds the system but not the clock, and guesses the reading. With no information the chance of being right is $1/N$. Let $P$ be the best chance quantum theory allows, and define the **advantage**

$$A=N\,P .$$

If $A=1$ every moment looks the same, and for the observer inside there is no time. If $A=N$ every moment can be told from every other.

**Measuring entanglement.** The logarithmic negativity $E_N$ is a standard measure that can be computed directly from the state [@3]. A pair of maximally entangled qubits has $E_N=1$, which is called one unit here.

::: {.fig data-fig="dial" data-cap="**Figure 1. Buying moments.** Exact, for a twelve-hour clock. The gold hand is the true time. The blue bars show how likely each answer is when an observer inside makes the best possible guess. With no entanglement every hour is equally likely. At full entanglement the guess is always right."}
:::

## The result

**Theorem 1 (ceiling).** *For a steady clock, leaky or not, $A\le 2^{E_N}$. The same bound holds for guessing among any subset of $M$ readings, with $A=MP$.*

*Proof.* Different energies give the clock states $|c_k\rangle=N^{-1/2}\sum_te^{-2\pi iE_kt/N}|t\rangle$, which are orthonormal. The joint state is $\sum_{kl}\rho_{kl}|c_k\rangle\langle c_l|\otimes|k\rangle\langle l|$. Its partial transpose sends $|c_l\rangle|k\rangle$ to $\rho_{kl}|c_k\rangle|l\rangle$, so its trace norm is the sum of all $|\rho_{kl}|$, and

$$2^{E_N}=\sum_{kl}|\rho_{kl}| .$$

Now let $D$ be the diagonal matrix with entries $D_{kk}=\sum_l|\rho_{kl}|$. The matrix $D-\rho$ is diagonally dominant, so $\rho\le D$. Since $D$ commutes with $U$, also $\rho_t\le D$ for every $t$. For any measurement $\{\Pi_t\}$ used to guess among $M$ readings,

$$P=\frac1M\sum_t\operatorname{Tr}\Pi_t\rho_t\;\le\;\frac1M\operatorname{Tr}D\;=\;\frac{2^{E_N}}M.\qquad\blacksquare$$

**Theorem 2 (exact).** *For a steady clock with nothing leaked, guessing over the full cycle, $A=2^{E_N}=\big(\sum_k\sqrt{p_k}\big)^2$. For a system with two levels this holds even in a leaky universe.*

*Proof.* Choose the phases of the basis so that the off-diagonal entries of $\rho$ are not negative. This is always possible for a pure state and for a two-level system. Let $|u_t\rangle=\sum_ke^{-2\pi iE_kt/N}|k\rangle$ and $\Pi_t=|u_t\rangle\langle u_t|/N$. These sum to the identity because the energies are different, so they form a valid measurement. Each reading is guessed correctly with probability $\langle u_t|\rho_t|u_t\rangle/N=\sum_{kl}\rho_{kl}/N=2^{E_N}/N$. Theorem 1 says nothing can do better. $\blacksquare$

**Theorem 3 (floor, due to Montanaro [@11]).** *Drop the steady clock. Let the system pass through any pure states $|\psi_1\rangle,\dots,|\psi_M\rangle$ whatever, with nothing leaked. Then $A\ge2^{E_N}$.*

*Proof.* Here $2^{E_N}=(\operatorname{Tr}\sqrt{\bar\rho})^2$, where $\bar\rho$ is the average of the $M$ states. Let $\Gamma$ be the matrix of overlaps $\langle\psi_i|\psi_j\rangle$. It has the same nonzero eigenvalues as $M\bar\rho$. The "pretty good" measurement [@4] is right with probability $\frac1M\sum_j(\sqrt\Gamma)_{jj}^2$. The average of a set of squares is at least the square of the average, so

$$P\;\ge\;\Big(\frac1M\operatorname{Tr}\sqrt\Gamma\Big)^2=\frac{(\operatorname{Tr}\sqrt{\bar\rho})^2}M.\qquad\blacksquare$$

### What follows {.unnumbered}

**Moments have a price.** To have $M$ moments that can be told apart with certainty, $A$ must equal $M$. So for a steady clock

$$E_N\;\ge\;\log_2M .$$

With evenly spaced energies and equal probabilities the bound is met exactly.

| Distinct moments | Least entanglement needed |
|:--|:--|
| 1 (no time) | 0 |
| 2 | 1 unit |
| 1,024 | 10 units |
| Every second of an hour | 11.8 units |
| Every Planck time since the Big Bang, about $8\times10^{60}$ | about 202 units |

The last row is arithmetic, not cosmology. Nobody knows whether our universe is built like this model. It does show that the price is low: in this model, 202 maximally entangled pairs' worth of entanglement is enough to tell apart every tick physics can speak of.

**No entanglement, one moment.** For a steady clock, $E_N=0$ exactly when $\rho$ is diagonal, and that is exactly when $\rho_t$ never changes. The earlier paper showed this for universes with nothing leaked. Theorem 1 extends it to leaky ones, and shows that time fades out gradually as entanglement goes, with no sudden stop.

**The usual measure does not count moments.** Entanglement entropy is the more familiar quantity, and it fails here. With probabilities $0.9$ and $0.1$ and a clock with two readings, $A=1.6$ and $2^{E_N}=1.6$, while two raised to the entropy gives only $1.38$. The observer beats what the entropy would allow.

## Space from the same budget

Now give the universe a ruler as well as a clock. The readings are pairs $(t,x)$, and each level of the system has an energy $E$ and a momentum $k$, whole numbers on the grid, with no two levels sharing both. Moving the clock multiplies level $(E,k)$ by a phase set by $E$, and moving the ruler multiplies it by a phase set by $k$. Three guesses are possible: when *and* where ($A_{tx}$), when if the place is known ($A_t$), and where if the time is known ($A_x$).

**Theorem 4 (one budget).** *If nothing has leaked,*

$$A_{tx}=\Big(\sum_{E,k}\sqrt{p_{Ek}}\Big)^2=2^{E_N},\qquad A_t=\Big(\sum_E\sqrt{p_E}\Big)^2,\qquad A_x=\Big(\sum_k\sqrt{p_k}\Big)^2,$$

*where $p_E$ and $p_k$ are the total weights at each energy and each momentum, and $E_N$ is between the system and the clock and ruler together. Neither $A_t$ nor $A_x$ can exceed $A_{tx}$.*

*Proof.* The proofs of Theorems 1 and 2 use only two facts: the states of the clock that go with different levels are orthogonal, and each level just picks up a phase. Both remain true for pairs $(t,x)$. For $A_t$, group the levels that share an energy into one. The last statement follows from $\sqrt{a+b}\le\sqrt a+\sqrt b$. $\blacksquare$

**With no entanglement, space and time end together.** If $E_N=0$ then $A_{tx}=1$, so $A_t=A_x=1$. In this model that is a proof of the theory's claim, in one direction.

**Either can also end alone.** Two momenta that share an energy give a universe with places and no moments ($A_x=2$, $A_t=1$). Two energies that share a momentum give moments and no places.

::: {.fig data-fig="events" data-cap="**Figure 2. When and where.** Exact, for eight moments and eight places. Darker squares are likelier answers when an observer inside guesses the true event, ringed in gold. Take away the spread in energy and the answer smears along time. Take away the spread in momentum and it smears along space."}
:::

## Tests

The pass rules were committed to the repository before the first run. The theorems were already derived, so the first two tests check the algebra and the code. The other five could have gone either way.

| Test | Result | What happened |
|:---|:---|:----------|
| **Ceiling and exact law**, 200 random steady universes | **Passed** | An independent optimizer matched $2^{E_N}$ to one part in $10^8$ over the full cycle. No subset of readings beat the ceiling. |
| **Floor**, 200 random unsteady histories | **Passed** | None fell below $2^{E_N}$. The largest advantage was 14% above it. |
| **Slice:** does the law hold on an unbroken stretch of the cycle, within 5% in at least 90% of cases? | **Passed** | It did in 94.7% of 300 cases. The worst was 18% above. |
| **Leak:** does the exact law survive when part of the universe is lost, within 5% in at least 90% of cases? | **Failed** | It did in only 47% of 300 cases. The worst was 23% below. |
| **Budget:** is $A_{tx}\le A_tA_x$ in at least 95% of 20,000 random universes with a clock and ruler? | **Passed** | In 99.3%. The largest excess was 4%. |
| **Budget for a field:** the same rule for 5,000 random states of up to three relativistic particles on a ring | **Passed** | In every case. Typically $A_{tx}$ was a quarter of $A_tA_x$. |
| **Space first:** is $A_x\ge A_t$ in at least 95% of those field states? | **Failed** | In 46%. Neither space nor time comes first. |

::: {.fig data-fig="scatter" data-cap="**Figure 3. Where the law bends.** Computed data, 300 random universes in each view. On the line, entanglement counts moments exactly. Slices sit on it or just above, as Theorem 3 requires. Leaky universes fall below, as Theorem 1 requires, and often by too much to pass."}
:::

The failure has a clear reading. In a leaky universe with three or more levels, entanglement still limits how much time there can be, but some of it buys nothing. The quantity that stays exact there is the *robustness of coherence*, which is known to equal the advantage in guessing games of this kind [@5; @6] and never exceeds the entanglement figure.

The slice result is a numerical finding for randomly chosen universes with two to six levels. It is not a theorem, and the 5% margin was a choice.

The two budget results mean that guessing when and where together is usually *harder* than the separate scores suggest, because places and moments draw on the same entanglement. It is not a law. With 99% of the weight on one level and the rest spread evenly over a 100 by 100 grid, $A_t$ and $A_x$ are each 3.9 and $A_{tx}$ is 121. An optimizer that was not told the formulas matched all three of them to two parts in $10^8$ in 60 random universes.

## Where the rule breaks

The wider theory says that time ends where entanglement ends. One simple case shows that this needs care.

Take a steady universe with eight perfectly distinct moments, so $A=8$ and $E_N=3$. Now let the clock's reading be copied into the surroundings, the way any ordinary clock is seen by light and air. Clock and system are left in a plain mixture of matched pairs: reading 1 with state 1, reading 2 with state 2, and so on. Their entanglement is now $E_N=0$. The observer inside can still tell every moment from every other, and $A$ is still 8.

So **time can survive without any entanglement between the clock and the system.** An ordinary shared record is enough. The theorems do not apply here because the leak is on the clock's side.

The claim can be repaired by counting everything.

**Theorem 5 (the whole budget).** *Let the clock and ruler be steady and let any part of the universe be lost or copied, on either side. Let $E^*$ be the logarithmic negativity between the system and everything else that exists, taking the whole universe to be in a pure state. Then every advantage satisfies $A\le2^{E^*}$.*

*Proof.* What the observer can guess depends only on the states $\rho_g$ of the system at each reading $g$, whatever has happened to the clock. By the argument of Theorem 1, $A\le\sum_{kl}|\rho_{kl}|$. Since $\rho$ is a quantum state, $|\rho_{kl}|\le\sqrt{p_kp_l}$, so $A\le(\sum_k\sqrt{p_k})^2$. Averaged over the readings, the system's state is diagonal with entries $p_k$, and for a pure whole that makes $2^{E^*}=(\sum_k\sqrt{p_k})^2$. $\blacksquare$

In the copied clock $E^*$ is still 3, which allows exactly the 8 moments found. So the statement that survives is:

> **In a still universe with a steady clock and ruler, neither space nor time can outlast the system's entanglement with everything else.**

It runs one way only. Entanglement with everything else is necessary and not sufficient: if all of it is with things that carry no trace of the time or place, space and time end anyway.

### How this fits two results that went against the claim {.unnumbered}

Other work in this project tested the original wording, "space and time both end where entanglement ends", and it failed twice.

- **A heated field.** Space and time could still be read after all entanglement *between the field's parts* was gone. Theorem 5 allows this. A hot field is entangled with whatever heated it, and that is not counted when only the parts are compared. The theorem's clock and ruler are also idealized, so this is consistency and not an explanation.
- **Inside a black hole.** Entanglement between neighboring regions levels off toward the center and does not run out. Theorem 5 gives no rescue here. It says what must happen *if* entanglement with everything else reaches zero, and nothing suggests that it does. As a cause for the end of time in a black hole, vanishing entanglement remains unsupported.

## When the clock disturbs the system

Real clocks push on the things around them. A clock that interacts with the system can hurry it, hold it still or scramble it, differently at each reading. Any such history can still sit inside a motionless universe: Feynman and Kitaev showed how to write a fixed set of constraints that the whole state satisfies [@15; @16], and Smith and Ahmadi worked out how interacting clocks change the equation of motion inside [@17]. So the steady clock can be dropped. Keep only a clock whose $M$ readings are equally likely and can be told apart, and let $E^*$ again be the system's entanglement with everything else.

**Theorem 6 (any clock).** *Whatever the clock does to the system, and whatever is lost or copied, $A\le\sqrt{M\,2^{E^*}}$. If $E^*=0$ there is only one moment.*

*Proof.* The system's average state $\bar\rho$ satisfies $\rho_t\le M\bar\rho$ for each reading. Taking square roots keeps the order, and $\rho_t\le\sqrt{\rho_t}$, so $\rho_t\le\sqrt{M\bar\rho}$. Summing over the outcomes of any measurement gives $A\le\sqrt M\operatorname{Tr}\sqrt{\bar\rho}=\sqrt{M\,2^{E^*}}$. If $E^*=0$ then $\bar\rho$ is pure, and a pure average means that every $\rho_t$ is that same state. $\blacksquare$

The ceiling $A\le2^{E^*}$ is gone. In its place is a rule about waiting.

**Theorem 7 (the price with patience).** *To have $k$ perfectly distinct moments among $M$ readings, a clock of any kind needs*

$$2^{E^*}\;\ge\;\Big(\frac{k-1}{\sqrt M}+\sqrt{1-\frac{k-1}M}\Big)^2,$$

*and there is a clock that needs no more.*

*Proof.* $2^{E^*/2}=\operatorname{Tr}\sqrt{\bar\rho}$ is a concave function of the states at each reading, so it is least when all of them are pure. Then $\bar\rho=\frac1MQ+(1-\frac kM)\sigma$, where $Q$ projects onto the $k$ distinct states and $\sigma$ describes the other readings. By concavity again the least value has $\sigma=|\phi\rangle\langle\phi|$. If $\phi$ lies among the $k$ states, $\bar\rho$ has $k-1$ eigenvalues equal to $1/M$ and one equal to $1-(k-1)/M$, which gives the formula. If part of $\phi$ lies outside, the last eigenvalue splits into two with the same sum, and the sum of roots is larger. The bound is met by a clock that shows $k-1$ distinct moments and then holds the system still in a $k$-th. $\blacksquare$

With $k=M$, when every reading is a new moment, this is the steady price $\log_2M$. With longer waits it falls:

| Readings available, for 8 distinct moments | Least entanglement |
|:--|:--|
| 8 (no waiting) | 3 units |
| 64 | 1.73 units |
| 512 | 0.76 units |
| 4,096 | 0.30 units |

::: {.fig data-fig="wait" data-cap="**Figure 4. Waiting makes moments cheap.** Exact. Each square is one reading of the clock, and each new color is a moment that can be told from all the others. All eight moments happen, and then the clock holds the system still. The longer it waits, the less entanglement the same eight moments need."}
:::

For a fixed amount of entanglement the number of distinct moments can grow with the *square root* of the number of readings. A million distinct moments in a universe with one reading for every Planck time since the Big Bang would need only about $10^{-24}$ units, where a steady clock with just those million readings would need 20. The price never reaches zero. A universe can be almost free of entanglement and still have a rich history, provided that nearly all of its time is spent with nothing happening.

So the corrected claim no longer needs a steady clock:

> **In a still universe, whatever its clock is like, time cannot outlast the system's entanglement with everything else. But a little entanglement can go a very long way.**

**Do ordinary disturbances matter?** Three more pass rules were fixed before the first run.

| Test | Result | What happened |
|:---|:---|:----------|
| **Price:** can a numerical search over 60 random settings find a history cheaper than Theorem 7? | **Passed** | None was. The best history found always matched the formula to one part in ten million. |
| **Limits:** do 200 universes with randomly kicked systems obey $2^{E^*}\le A\le\sqrt{M\,2^{E^*}}$? | **Passed** | All did. |
| **Kicks:** does the steady law $A=2^{E^*}$ hold within 5% in at least 90% of those universes? | **Failed** | Narrowly: 89.0%. It held in every case with weak kicks, and the worst was 18% off. |

The first two check the proofs. Only the third was open. A disturbance usually bends the steady law by a few percent, and a clock designed to wait breaks it completely.

## What is new and what is not

*Updated after a fuller literature search. The first version claimed more than it should have.*

**The mathematics is not new.** Theorem 3 is a bound proved by Montanaro in 2007 for telling apart pure states [@11], here applied to moments. The formula in Theorem 2 is the known best score for states related by a symmetry: Chiribella and colleagues derived the general form [@12], and Zhou and colleagues give it in just this shape [@13]. The robustness of coherence was already known to give the same advantage in guessing a phase, with the pure-state and two-level values used here [@5; @6]. The link between coherence and negativity has been worked out in general [@9].

**Nor is the wider idea.** Boette and colleagues defined entanglement between a system and time, showed that it is greatest when every step reaches a new distinct state, and bounded it by the spread in energy [@7]. Coles and colleagues treated guessing the time as a game [@8]. Mendes and Soares-Pinto argued that a clock needs a system's internal coherence and can work without entanglement [@14], in line with the copied clock in Section 6. Favalli and Smerzi built a model in which space and time emerge together from entanglement in a still universe [@10].

Boette and Rossignoli also read $2^E$, with the ordinary entropy, as an effective number of distinct states visited [@18]. De la Hamette and colleagues proved that a system's asymmetry relative to an internal reference frame equals a different entropy of entanglement, for any symmetry group [@19].

**What this paper adds** is mostly a way of joining these: that $2^{E_N}$ is the exact advantage in telling moments and places apart inside a still universe with steady clocks, that the two are paid for from one supply, and that neither can outlast entanglement with everything else. Each follows in a few lines from the work above. The part that goes further is Theorem 7, the exact least entanglement for $k$ distinct moments among $M$ readings, and the square-root gain from waiting. We found no earlier statement of these in several searches. The proof is short, so it may exist somewhere under another name.

## Limits

- **It is a model.** The clock is ideal: it has a finite number of readings that can be told apart perfectly. Theorems 1, 2, 4 and 5 also need it to run steadily. Nothing here shows that our universe is a still state of this kind.
- **It predicts nothing that standard quantum theory does not.** The results are theorems of that theory. An experiment with entangled photons or trapped ions could check them, but success would confirm quantum theory and not the inner simulation as a whole.
- **"Moment" has a narrow meaning:** a state that can be told apart from others by a measurement. It says nothing about how time feels.
- **It has not been peer reviewed.**

## Conclusion

In the simplest still universe, moments and places can be counted, and both are paid for with entanglement. With steady clocks, each extra unit doubles the number of events that can be told apart. A clock that waits can do far better, at a price given exactly by Theorem 7. With no entanglement, there is one moment and one place. That much is proven, inside the model.

The original claim needed two corrections. The entanglement that matters is with everything else, not between chosen parts. And its loss is enough to end space and time, but it is not the only way they can end. Whether any place in our universe reaches that point is unknown, and the evidence so far says that the center of a black hole does not get there in this way.

## Methods {.unnumbered}

The best guess was found by semidefinite programming. Each answer was bracketed between a valid measurement and a valid upper bound, which had to agree to one part in $10^4$. The solver was not told the theorems. Steady universes had two to five levels and 12 readings; slices had two to six levels and 4 to 32 consecutive readings out of 64; leaky universes had three to six levels, 8 readings and random mixed states of random rank. Energies were chosen at random without repeats. The first attempts to run the tests stopped on a numerical accuracy check before giving any verdict. The solver was made more careful, and the pass rules were not touched. Everything can be reproduced with [`tests.py`](tests.py), [`space_and_time.py`](space_and_time.py), [`interacting.py`](interacting.py) and [`checks.py`](checks.py).

## References {.unnumbered}

::: {#refs-list}
1. Page, D. N., & Wootters, W. K. (1983). Evolution without evolution: Dynamics described by stationary observables. *Physical Review D*, 27, 2885–2892.
2. Moreva, E., et al. (2014). Time from quantum entanglement: An experimental illustration. *Physical Review A*, 89, 052122. [arXiv:1310.4691](https://arxiv.org/abs/1310.4691)
3. Vidal, G., & Werner, R. F. (2002). Computable measure of entanglement. *Physical Review A*, 65, 032314. [arXiv:quant-ph/0102117](https://arxiv.org/abs/quant-ph/0102117)
4. Hausladen, P., & Wootters, W. K. (1994). A 'pretty good' measurement for distinguishing quantum states. *Journal of Modern Optics*, 41, 2385–2390.
5. Napoli, C., et al. (2016). Robustness of coherence: An operational and observable measure of quantum coherence. *Physical Review Letters*, 116, 150502. [arXiv:1601.03781](https://arxiv.org/abs/1601.03781)
6. Piani, M., et al. (2016). Robustness of asymmetry and coherence of quantum states. *Physical Review A*, 93, 042107. [arXiv:1601.03782](https://arxiv.org/abs/1601.03782)
7. Boette, A., Rossignoli, R., Gigena, N., & Cerezo, M. (2016). System-time entanglement in a discrete-time model. *Physical Review A*, 93, 062127. [arXiv:1512.07313](https://arxiv.org/abs/1512.07313)
8. Coles, P. J., Katariya, V., Lloyd, S., Marvian, I., & Wilde, M. M. (2019). Entropic energy-time uncertainty relation. *Physical Review Letters*, 122, 100401. [arXiv:1805.07772](https://arxiv.org/abs/1805.07772)
9. Zhu, H., Hayashi, M., & Chen, L. (2018). Axiomatic and operational connections between the $l_1$-norm of coherence and negativity. *Physical Review A*, 97, 022342. [arXiv:1704.02896](https://arxiv.org/abs/1704.02896)
10. Favalli, T., & Smerzi, A. (2022). A model of quantum spacetime. [arXiv:2207.01005](https://arxiv.org/abs/2207.01005)
11. Montanaro, A. (2007). On the distinguishability of random quantum states. *Communications in Mathematical Physics*, 273, 619–636. [arXiv:quant-ph/0607011](https://arxiv.org/abs/quant-ph/0607011)
12. Chiribella, G., D'Ariano, G. M., Perinotti, P., & Sacchi, M. F. (2004). Covariant quantum measurements that maximize the likelihood. *Physical Review A*, 70, 062105. [arXiv:quant-ph/0403083](https://arxiv.org/abs/quant-ph/0403083)
13. Zhou, J., Chessa, S., Chitambar, E., & Leditzky, F. (2025). On the distinguishability of geometrically uniform quantum states. [arXiv:2501.12376](https://arxiv.org/abs/2501.12376)
14. Mendes, L. R. S., & Soares-Pinto, D. O. (2018). Time as consequence of internal coherence. [arXiv:1806.09669](https://arxiv.org/abs/1806.09669)
15. Feynman, R. P. (1986). Quantum mechanical computers. *Foundations of Physics*, 16, 507–531.
16. Kitaev, A. Yu., Shen, A. H., & Vyalyi, M. N. (2002). *Classical and Quantum Computation*. American Mathematical Society.
17. Smith, A. R. H., & Ahmadi, M. (2019). Quantizing time: Interacting clocks and systems. *Quantum*, 3, 160. [doi:10.22331/q-2019-07-08-160](https://doi.org/10.22331/q-2019-07-08-160)
18. Boette, A., & Rossignoli, R. (2018). History states of systems and operators. *Physical Review A*, 98, 032108. [arXiv:1806.00956](https://arxiv.org/abs/1806.00956)
19. de la Hamette, A.-C., Ludescher, S. L., & Müller, M. P. (2022). Entanglement-asymmetry correspondence for internal quantum reference frames. *Physical Review Letters*, 129, 260404. [arXiv:2112.00046](https://arxiv.org/abs/2112.00046)
:::
