## Abstract {.unnumbered}

A universe can stand completely still as a whole and still have time inside it, if a clock in one part is entangled with the rest. How much time does a given amount of entanglement buy? This paper gives an exact answer for the standard model of such a universe. Let an observer inside look at everything except the clock and guess what the clock says. If the clock runs steadily and nothing has leaked away, the observer beats a blind guess by a factor of exactly $2^{E_N}$, where $E_N$ is the logarithmic negativity, a standard measure of entanglement. It follows that $M$ perfectly distinct moments need at least $\log_2 M$ units of entanglement, and that with none there is only one moment. When part of the universe has leaked away, the same number is still a ceiling. When the history is unsteady but nothing has leaked, it is a floor. Of two tests whose results were not known beforehand, one passed and one failed. The paper also gives a counterexample that limits the wider theory: if the clock's reading has been copied elsewhere, time survives with no entanglement between clock and system at all. The mathematical ingredients are known. What is offered here is their combination into a count of moments.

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

**Theorem 3 (floor).** *Drop the steady clock. Let the system pass through any pure states $|\psi_1\rangle,\dots,|\psi_M\rangle$ whatever, with nothing leaked. Then $A\ge2^{E_N}$.*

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

## Tests

The pass rules were committed to the repository before the first run. The theorems were already derived, so the first two tests check the algebra and the code. The last two could have gone either way.

| Test | Result | What happened |
|:---|:---|:----------|
| **Ceiling and exact law**, 200 random steady universes | **Passed** | An independent optimizer matched $2^{E_N}$ to one part in $10^8$ over the full cycle. No subset of readings beat the ceiling. |
| **Floor**, 200 random unsteady histories | **Passed** | None fell below $2^{E_N}$. The largest advantage was 14% above it. |
| **Slice:** does the law hold on an unbroken stretch of the cycle, within 5% in at least 90% of cases? | **Passed** | It did in 94.7% of 300 cases. The worst was 18% above. |
| **Leak:** does the exact law survive when part of the universe is lost, within 5% in at least 90% of cases? | **Failed** | It did in only 47% of 300 cases. The worst was 23% below. |

::: {.fig data-fig="scatter" data-cap="**Figure 2. Where the law bends.** Computed data, 300 random universes in each view. On the line, entanglement counts moments exactly. Slices sit on it or just above, as Theorem 3 requires. Leaky universes fall below, as Theorem 1 requires, and often by too much to pass."}
:::

The failure has a clear reading. In a leaky universe with three or more levels, entanglement still limits how much time there can be, but some of it buys nothing. The quantity that stays exact there is the *robustness of coherence*, which is known to equal the advantage in guessing games of this kind [@5; @6] and never exceeds the entanglement figure.

The slice result is a numerical finding for randomly chosen universes with two to six levels. It is not a theorem, and the 5% margin was a choice.

## Where the rule breaks

The wider theory says that time ends where entanglement ends. One simple case shows that this needs care.

Take a steady universe with eight perfectly distinct moments, so $A=8$ and $E_N=3$. Now let the clock's reading be copied into the surroundings, the way any ordinary clock is seen by light and air. Clock and system are left in a plain mixture of matched pairs: reading 1 with state 1, reading 2 with state 2, and so on. Their entanglement is now $E_N=0$. The observer inside can still tell every moment from every other, and $A$ is still 8.

So **time can survive without any entanglement between the clock and the system.** An ordinary shared record is enough. The theorems do not apply here because the leak is on the clock's side.

The claim can be repaired, at a cost. Someone holding the clock *and* every copy of its reading would find that whole package just as entangled with the system as before, by Theorem 2. The entanglement has not gone. It has spread out of reach. The statement that survives is:

> **In a still universe with a steady clock, time ends where the entanglement between the system and *everything that records the time* ends.**

This makes the black hole conjecture harder to test. Showing that entanglement between two nearby regions runs out would not be enough. One would have to show that no record of the time remains anywhere.

## What is new and what is not

The parts are not new. Boette and colleagues defined entanglement between a system and time, showed that it is greatest when every step reaches a new distinct state, and bounded it by the spread in energy [@7]. Coles and colleagues treated guessing the time as a game and derived uncertainty relations from it [@8]. The robustness of coherence was already known to give the advantage in guessing a phase, with the pure-state and two-level values used here [@5; @6], and the link between coherence and negativity has been worked out in general [@9].

This paper puts those pieces together inside a still universe and reads the result as a count of moments. A search of the literature did not turn up the statement that $2^{E_N}$ is the exact advantage in telling the time there, or the floor in Theorem 3 used in this way. A short search can miss things, and an expert may recognize either.

## Limits

- **It is a model.** The clock is ideal, its cycle is finite and it does not interact with the system. Real clocks do. Nothing here shows that our universe is a still state of this kind.
- **It predicts nothing that standard quantum theory does not.** The results are theorems of that theory. An experiment with entangled photons or trapped ions could check them, but success would confirm quantum theory and not the inner simulation as a whole.
- **"Moment" has a narrow meaning:** a state that can be told apart from others by a measurement. It says nothing about how time feels.
- **It has not been peer reviewed.**

## Conclusion

In the simplest still universe with a steady clock, time can be counted and its price is entanglement. Each extra unit doubles the number of moments that can be told apart, and with none there is a single moment. That supports the theory's claim about the end of time, inside a model and in a sharper form than before. The copied clock then weakens the claim, because entanglement can vanish between any two parts while time carries on, as long as a record survives somewhere. A test of the idea in a black hole now has to follow the records as well as the entanglement.

## Methods {.unnumbered}

The best guess was found by semidefinite programming. Each answer was bracketed between a valid measurement and a valid upper bound, which had to agree to one part in $10^4$. The solver was not told the theorems. Steady universes had two to five levels and 12 readings; slices had two to six levels and 4 to 32 consecutive readings out of 64; leaky universes had three to six levels, 8 readings and random mixed states of random rank. Energies were chosen at random without repeats. The first attempts to run the tests stopped on a numerical accuracy check before giving any verdict. The solver was made more careful, and the pass rules were not touched. Everything can be reproduced with [`tests.py`](tests.py) and [`checks.py`](checks.py).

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
:::
