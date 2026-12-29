## Abstract {.unnumbered}

A clock can keep time in silence, or it can tell others. We compare the least energy each needs. Take a clock with $k$ ticks, a time $\tau$ apart, whose ticks can be told apart with certainty. A silent clock needs a mean energy of at least

$$\frac h{2\tau}\Big(1-\frac1k\Big)$$

above its lowest state. A clock that announces every tick, with a messenger that leaves at that tick and carries the time with it, needs at least $k$ times as much. So every announcement costs as much as the whole silent clock, and entangling the messengers does not help. If the reader may sometimes be wrong, the price falls along an exact curve, which we give, and the factor $k$ stays. Two people whose clocks drift must also spend power for as long as they want to agree, and we give a simple recipe for it. The proofs are short and the bounds can be reached. We then ask what gravity makes of this. A silent clock could tick as finely as about the Planck time for as long as it likes. A clock that carries its own energy, is no larger than light crosses in one tick, and announces every tick cannot be finer than $(2\pi t_P^2T)^{1/3}$ if it runs for a time $T$. For the age of the universe that is $2\times10^{-23}$ seconds. The size of this limit is known from other arguments, which have been disputed. The energy part rests on proof, and the gravity part is theory. Of thirteen tests with rules fixed in advance, nine passed and four failed as written, none against the proofs. We found no earlier statement of the factor $k$ or of the curve.

## The question

[The Inner Simulation](../../paper.html) asks whether time exists apart from those who read it. [Time Needs a Majority](../time-needs-a-majority/index.html) found two kinds of time in a model universe. One is hidden in the pattern of the whole. The other is written down and public. This paper leaves that model and asks about real clocks.

> **A clock knows what time it is. What does it cost to tell someone?**

Much is known nearby. Margolus and Levitin showed how much energy a system needs to step through distinct states [@1]. Others have worked out what the ticking itself costs in heat, and lately that this cost can be made very small [@2]. We ask about the news of a tick, once it has left.

## Two clocks

**The silent clock** steps through $k$ states, one every $\tau$. Each can be told from all the others with certainty. Nobody needs to look.

**The clock that tells** sends out one messenger at every tick. A messenger can be a flash of light, a particle or anything else that has a lowest energy and starts in it. Once it has left it travels on undisturbed. Whoever meets it, knowing only the messenger and their own clock, must be able to say with certainty at which of the $k$ ticks it left.

::: {.fig data-fig="beacon" data-cap="**Figure 1. Keeping time and telling it.** Both clocks have the same ticks. The bars show the least energy for each, from the formulas in Section 3."}
:::

## The result

**Theorem 1.** *A system that passes through $k$ perfectly distinct states at equal steps $\tau$ has a mean energy above its lowest one of at least*

$$E_1=\frac h{2\tau}\Big(1-\frac1k\Big).$$

This is Margolus and Levitin's bound. They proved it for motions that repeat exactly [@1]. The proof below does not need that.

*Proof.* Measure energy in units of $h/\tau$ and call it $x\ge0$. Let $\rho$ be the state and $U$ the step by $\tau$. The states at steps $0$ and $n$ are perfectly distinct for $n=1,\dots,k-1$, so $\operatorname{Tr}\rho\,U^n=0$. In terms of energy this says

$$\big\langle e^{-2\pi inx}\big\rangle=0,\qquad n=1,\dots,k-1 .$$

Let $F(x)$ be the sum of waves of degree at most $k-1$ and period 1 that equals $x$ at the points $x=j/k$ for $j=0,\dots,k-1$, and also has slope 1 at those points except at $0$. These are $2k-1$ conditions for $2k-1$ numbers, and they always have exactly one solution, because a sum of waves of this degree with $2k-1$ zeros must vanish. We claim that $F(x)\le x$ for all $x\ge0$.

The function $F(x)-x$ has a zero at each point $j/k$. Its slope is zero at $k-1$ of them. Between each pair of neighbors the slope must vanish once more, which gives another $k-1$. So the slope has $2k-2$ zeros in one period, and a sum of waves of this degree cannot have more. Hence $F(x)-x$ touches zero at the points $j/k$ with $j\ge1$ without crossing, and has no other zeros between 0 and 1. Close to $x=1$ it is near $F(0)-1=-1$. So it is never positive from 0 to 1, and beyond that $x$ only grows while $F$ repeats.

The mean energy is therefore at least $\langle F(x)\rangle$. All waves in $F$ average to zero in the state, so only the constant part is left. For a sum of waves of this degree, the constant part is the average over $k$ equally spaced points:

$$\frac1k\sum_{j=0}^{k-1}\frac jk=\frac12\Big(1-\frac1k\Big).\qquad\blacksquare$$

The bound is reached by equal parts of the energies $0,\frac1k,\dots,\frac{k-1}k$ in units of $h/\tau$.

**Theorem 2.** *A clock that announces each of its $k$ ticks with its own messenger must give the messengers at least*

$$E_{\text{told}}=k\,E_1=\frac h{2\tau}(k-1),$$

*even if the messengers are entangled with each other and with the clock.*

*Proof.* A messenger that left one tick later is in the state it would have had one step $\tau$ earlier. To tell the $k$ possible ticks apart with certainty, its states at $k$ equal steps must be perfectly distinct. So Theorem 1 holds for each messenger by itself, whatever it is entangled with. Messengers that no longer interact have energies that add up. $\blacksquare$

Energy is conserved, so a clock that runs on its own must hold this much above its lowest state when it starts. If it runs for a time $T=k\tau$, a silent clock needs about $h k/2T$ and a clock that tells needs about $h k^2/2T$. Twice as many ticks in the same time take four times the energy.

**In daily life** this is nothing. Announcing ticks a second apart takes $3\times10^{-34}$ joules each. For ticks a femtosecond apart it is $3\times10^{-19}$ joules each, about the energy of one particle of visible light. But that comes to a third of a milliwatt, all the time.

## If the reader may be wrong

So far the reader was always right. Let the reader now be right with a chance $P$. To keep things simple, let the row of ticks have no end, and let the reader treat all ticks alike.

**Theorem 3.** *Every messenger that lets the reader name its tick with a chance $P$ has a mean energy of at least $E(P)$, in units of $h/\tau$, where*

$$\sqrt P=\frac u{\sinh u},$$

$$E(P)=\frac u{2\sinh^2u}-\frac{\coth u-1}2 .$$

*This holds for any energy levels and for mixed states, and it can be reached.*

*Proof.* Split every energy into a whole number and a rest, $x=j+r$ with $0\le r<1$. A step by $\tau$ depends only on $r$. Let $a(r)\ge0$ be the size of the part of the state with rest $r$, so that $\int_0^1a^2\,dr=1$. A measurement that treats all ticks alike is one operator $\Xi$, moved along from tick to tick. For the moved copies to add up to a full measurement, $\Xi$ must be the identity between parts with the same $r$. Since $\Xi$ is also positive, the chance of a right guess is at most

$$P\le\Big(\int_0^1a(r)\,dr\Big)^2 .$$

The energy is at least $\int_0^1r\,a^2\,dr$. Now take any $\lambda>0$ and use the Cauchy–Schwarz inequality:

$$P\le\int_0^1(r+\lambda)\,a^2dr\int_0^1\frac{dr}{r+\lambda}\le(E+\lambda)\ln\Big(1+\frac1\lambda\Big).$$

So $E\ge P/\ln(1+1/\lambda)-\lambda$ for every $\lambda$. This is linear in $P$ and $E$, so it also holds for mixtures. The best choice is $\lambda=1/(e^{2u}-1)$, which gives the formula. It is reached by $a(r)$ proportional to $1/(r+\lambda)$. $\blacksquare$

::: {.fig data-fig="wrong" data-cap="**Figure 2. The price of being sure.** The least energy per announced tick against the chance that the reader is right, for an endless row of ticks."}
:::

Near certainty the price is $\frac12-\sqrt{(1-P)/3}$. The square root makes the last bit of certainty expensive. One mistake in a hundred already saves 12%. One in ten saves 36%, and a reader who is right half the time costs only 23% of the full price.

The proof uses nothing about messengers except how they move in time, so the same formula holds for the silent clock. Mistakes lower both prices alike, and the factor $k$ stays.

Short rows of ticks cost somewhat less than the formula, because there are fewer wrong answers. At $P=0.9$ we found $0.25$ for 8 ticks and $0.30$ for 32, where the formula gives $0.32$.

## Staying in agreement

Two people each carry a silent clock. If the clocks were perfect, they would agree for ever at no further cost. Real clocks drift. Let the difference between the two wander at random, so that its variance grows by $D$ in each unit of time. To stay in agreement one of them must send word now and then. How much power does that take, if the variance of the difference must never exceed $V$?

One flash with mean energy $\varepsilon$ can tell its time with a typical error $s$, where $\varepsilon s\ge c\hbar$ and $c=1.376$. This constant comes from the Airy function and belongs to a known kind of uncertainty relation. The receiver moves their clock part of the way towards what the flash says.

**A simple recipe.** *Among flashes that are read alike whatever the time is, and corrections of this simple kind, the least power is*

$$P=\frac{2c\,\hbar D}{V^{3/2}}\approx2.75\,\frac{\hbar D}{V^{3/2}} .$$

*It is reached by waiting until half of the allowed variance is new drift, and then sending one flash whose own error is as large as the whole allowance, $s=\sqrt V$.*

*Proof.* Let the drift between flashes add a share $\theta$ of $V$. The flash must then bring the variance from $V$ down to $V(1-\theta)$. For the best correction of this kind the inverse variances add, so $1/s^2=\frac1V\big(\frac1{1-\theta}-1\big)$. Flashes come every $\theta V/D$. The power is $\frac{c\hbar}s\cdot\frac D{\theta V}=\frac{c\hbar D}{V^{3/2}}\cdot\frac1{\sqrt{\theta(1-\theta)}}$, which is least at $\theta=\frac12$. $\blacksquare$

::: {.fig data-fig="agree" data-cap="**Figure 3. Keeping in step.** The blue line is the variance of the difference between two clocks. It grows with drift and drops at each flash. The slider sets how much drift is allowed to build up before the next flash."}
:::

Keeping time takes a store of energy, once. Keeping *agreement* takes power, for as long as it lasts. Agreeing twice as closely takes 2.8 times the power.

**The recipe can be beaten.** The receiver already knows roughly what time it is, and a flash can be designed around that. If that knowledge is described by a normal curve each time, the best flash and the best reading bring the power down to about $1.1\,\hbar D/V^{3/2}$ (1.10 on our grid and 1.06 on a finer one), with a flash each time drift has used up 30% of the allowance. This is a numerical result under that assumption, not a proof. We do not know the true least power.

The way the power grows is known. Berry, Hall and Wiseman proved the same law, up to a constant, for light that follows a wandering phase [@11].

## Three ways around it

The theorem says exactly what has to be paid for. It also shows what does not.

- **Write it down and keep it.** A clock can flip a row of switches, one per tick, whose two positions have the same energy. That can cost nothing in the end. But such a mark does not say when it was made. It must be looked at, and whoever looks pays for the light.
- **Send a clock.** Instead of telling every tick, hand out copies that keep ticking. That costs one silent clock for each reader, however many ticks there are.
- **Be fed from outside.** The theorem counts what the messengers take away. A clock with a power supply can go on.

## What gravity adds

This section is theory. It combines Theorem 2 with a rule of thumb, that energy $E$ within a radius $R$ must obey $R\ge2GE/c^4$, or it becomes a black hole.

Take a clock that carries all its energy from the start. Let it be no larger than light can cross in one tick, $R\le c\tau$, so that it ticks as one thing. With the Planck time $t_P=\sqrt{\hbar G/c^5}$, and for many ticks:

**Silent.** The energy is $h/2\tau$, whatever the running time. So

$$\tau\ge\sqrt{2\pi}\;t_P\approx1.4\times10^{-43}\text{ s},$$

and the clock may run for ever.

**Told.** The energy is $hT/2\tau^2$. So

$$\tau\ge\big(2\pi\,t_P^2\,T\big)^{1/3}.$$

For the age of the universe this is $2.0\times10^{-23}$ seconds. In that time light crosses 6 millionths of a billionth of a metre, a few times the width of a proton. Such a clock could announce at most $2\times10^{40}$ ticks since the Big Bang, out of some $10^{61}$ Planck times.

::: {.fig data-fig="fine" data-cap="**Figure 4. Silence is finer.** The finest tick allowed against the running time, for a clock that carries its own energy. This is theory, not proof."}
:::

The cube root is not new. Ng and van Dam found the same law without the factor $2\pi$, from the spreading of a clock's position over time [@3; @4]. It has been disputed. Baez and Olson showed that a clock tied to a heavy rod escapes that argument and can reach the Planck length [@5]. Our reading suggests how both can be right. A clock has no such limit for keeping time. It has one for telling time, if it must pay for every tick from its own store.

**Black holes overpay.** A black hole is a clock that runs on its own store and announces itself with Hawking's radiation. How good a bargain does it get? Gray and colleagues have computed how rarely its quanta come, compared with the time each one needs [@8]. In our terms their numbers say that a black hole pays about 78 times the least price for ticks of light, and about 1,600 times for gravitational waves. The ratio does not depend on its mass. This is their finding in other words, not a new one.

## What it means

**Time that is told costs more than time that is kept.** This holds for any clock in ordinary quantum mechanics, not only in a model.

**What it says about the theory.** The Inner Simulation says that each of us renders time, and that a common time comes from comparing. The result does not prove that. It adds a price. Private time is cheap. Each piece of common time has to be paid for, tick by tick, unless we carry clocks that already agree. And since real clocks drift, even that agreement fades unless power is spent on it.

## Tests

The rules for each round were committed to the repository before its first run.

**Round one, on certain readers. All four passed.**

| Test | Result | What happened |
|:---|:---|:----------|
| **Theorem 1 by search:** is the least energy over all energy distributions within 1% of the formula for 2 to 12 ticks? | **Passed** | The same to four digits. |
| **The floor in the proof:** does a search for the best sum of waves below $x$ give the same average? | **Passed** | The same to four digits. |
| **A full simulation:** an ideal clock drives three messengers. Are they sorted, and does the energy balance? | **Passed** | Sorted right 99.5% of the time. The clock lost 1.000 and the messengers gained 1.000, in units of $h/\tau$. The bound is 1. |
| **With 10% mistakes:** does a messenger still cost at least half the full price for 8 ticks? | **Passed** | 59% of it. |

**Rounds two and three, on mistakes. Two passed and three failed as written.**

| Test | Result | What happened |
|:---|:---|:----------|
| **The curve:** is the best result for 2,000 energy levels within 0.5% of Theorem 3 at five values of $P$? | **Failed** | Within 0.3% at four of them, and 0.75% off at $P=0.2$. The levels sat at the edge of each step and not in its middle. |
| **The curve again,** with levels in the middle. | **Passed** | The same to five digits. |
| **Random messengers:** do 3,000 of them, some mixed, all cost at least $E(P)$, with the cheapest within 10%? | **Passed** | The cheapest came within one part in a million. |
| **Short rows:** does the least energy for 4 to 32 ticks at $P=0.9$ rise to within 6% of the formula? | **Failed** | It rose at each step, but was still 6.5% below at 32. |
| **Longer rows:** do 10 and 20 ticks at $P=0.7$ point to the formula to within 2%? | **Failed** | They pointed 4% below it. |

The last two mean that we have not shown how fast short rows approach the curve. Theorem 3 is about endless rows and does not depend on it.

**Round four, on staying in agreement. Three passed and one failed as written.**

| Test | Result | What happened |
|:---|:---|:----------|
| **One flash:** is the constant $c$ equal to 1.376 within 0.5%? | **Passed** | 1.3761. |
| **The recipe:** does it hold the variance at $V$ within 2% for 200,000 simulated pairs of clocks? | **Passed** | 0.999 of $V$. |
| **Other waiting times:** does none of 13 need less power? | **Passed** | The least was at one half. |
| **Smarter flashes:** do they save less than half of the power? | **Failed** | They save 60%. |

## What is new and what is not

The bound for the silent clock is Margolus and Levitin's [@1]. They also noted that the rates of separate systems add up. Lloyd used their bound to count the ticks and clicks that fit into a region of space before it becomes a black hole [@6]. He counts the energy of signals in the total, but does not work out what each tick's news must cost. Limits on how much information a given power can carry are also known, and grow in the same way, with the square of the rate [@7].

For a fixed number of evenly spaced levels, Nair and colleagues found the best states when mistakes are allowed [@9]. Their amplitudes have the same form as ours, but they give no closed formula and no limit for many ticks. A recent paper gives a least energy for a single record that can be told apart within the time set by its temperature [@10]. We could read only a summary of it. The growth of the power needed to stay in agreement is due to Berry, Hall and Wiseman [@11].

What this paper adds is the factor $k$ between keeping time and telling it, a proof of the silent bound that does not need the motion to repeat, the exact curve when mistakes are allowed, for any energy levels, the recipe for staying in agreement, and the reading of the disputed cube-root law. We found no earlier statement of these in several searches.

## Limits

- **The curve is for endless rows.** For short rows with mistakes we have numbers but no proof.
- **One messenger per tick.** Section 6 lists what is not covered.
- **Gravity is treated roughly.** The black hole condition is a rule of thumb here, and no accepted theory covers clocks this fine.
- **It has not been peer reviewed.**

## Conclusion

A clock can keep perfect time in silence for a fixed amount of energy. To announce its ticks it must pay that amount again for each one. If gravity is as we think, a silent clock could follow the finest beat there is. A clock that tells everyone must grow coarser the longer it goes on.

## Methods {.unnumbered}

The searches are linear programs on a fine grid. The simulation follows the full quantum state of a clock with energy proportional to its momentum and three messengers with four levels each, on 1,536 positions. The wrong guesses in it come from the width of the clock's packet. Everything can be reproduced with [`tests.py`](tests.py) (a few seconds), [`mistakes.py`](mistakes.py) (about five minutes), [`mistakes_two.py`](mistakes_two.py) (one minute) and [`agree.py`](agree.py) (half a minute).

## References {.unnumbered}

::: {#refs-list}
1. Margolus, N., & Levitin, L. B. (1998). The maximum speed of dynamical evolution. *Physica D*, 120, 188–195. [arXiv:quant-ph/9710043](https://arxiv.org/abs/quant-ph/9710043)
2. Meier, F., Minoguchi, Y., Sundelin, S., Apollaro, T. J. G., Erker, P., Gasparinetti, S., & Huber, M. (2025). Precision is not limited by the second law of thermodynamics. *Nature Physics*. [arXiv:2407.07948](https://arxiv.org/abs/2407.07948)
3. Ng, Y. J., & van Dam, H. (1994). Limit to space-time measurement. *Modern Physics Letters A*, 9, 335–340.
4. Ng, Y. J. (2008). Spacetime foam: From entropy and holography to infinite statistics and nonlocality. *Entropy*, 10, 441–461. [arXiv:0801.2962](https://arxiv.org/abs/0801.2962)
5. Baez, J. C., & Olson, S. J. (2002). Uncertainty in measurements of distance. *Classical and Quantum Gravity*, 19, L121–L125. [arXiv:gr-qc/0201030](https://arxiv.org/abs/gr-qc/0201030)
6. Lloyd, S. (2012). The quantum geometric limit. [arXiv:1206.6559](https://arxiv.org/abs/1206.6559)
7. Pendry, J. B. (1983). Quantum limits to the flow of information and entropy. *Journal of Physics A*, 16, 2161–2171.
8. Gray, F., Schuster, S., Van-Brunt, A., & Visser, M. (2016). The Hawking cascade from a black hole is extremely sparse. *Classical and Quantum Gravity*, 33, 115003. [arXiv:1506.03975](https://arxiv.org/abs/1506.03975)
9. Nair, R., Yen, B. J., Guha, S., Shapiro, J. H., & Pirandola, S. (2012). Symmetric M-ary phase discrimination using quantum-optical probe states. *Physical Review A*, 86, 022306. [arXiv:1206.0673](https://arxiv.org/abs/1206.0673)
10. Sanna, A. P., Cadoni, M., et al. (2026). Quantum speed limit in thermal time and the price of resolvable records. [arXiv:2612.36988](https://arxiv.org/abs/2612.36988)
11. Berry, D. W., Hall, M. J. W., & Wiseman, H. M. (2013). Stochastic Heisenberg limit: Optimal estimation of a fluctuating phase. *Physical Review Letters*, 111, 113601. [arXiv:1306.1279](https://arxiv.org/abs/1306.1279)
:::
