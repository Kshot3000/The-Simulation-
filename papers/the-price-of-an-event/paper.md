## Abstract {.unnumbered}

Something happens somewhere, at some moment. What is the least energy a messenger needs so that whoever meets it can say, without error, both where and when? We take an endless set of possible events and one kind of messenger, which leaves from whichever event takes place. For places in a grid, with equal steps in time, the least energy is exactly the price of telling *when* plus the price of telling *where*. In one direction of space, telling where costs half as much as telling when, because momentum can point two ways and energy only one. For events in any arrangement at all, we prove a floor that depends only on their number $\nu$ per unit of spacetime,

$$E\ge\frac45\Big(\frac3\pi\Big)^{1/4}hc\,\nu^{1/4}\approx0.791\,hc\,\nu^{1/4}.$$

The number $\nu$ is the same for all observers, however they move, and so is the floor. The best grid we found comes within 4% of it. We also show that no single free particle can tell a set of events that fills spacetime, however much energy it has. Two flashes of light can. These parts rest on proof. We then add gravity, which is theory: if our universe had to pay from its own store to announce events everywhere, for its whole age, they could lie no closer than about 120 metres apart. Of seven tests with rules fixed in advance, five passed and two failed as written, neither against the proofs. The price of place alone is known, and we credit it. We found no earlier statement of the sum, the floor or the limit on one particle.

## The question

[The Inner Simulation](../../paper.html) says that space and time are both part of what each of us renders, and that a common world comes from comparing. [The Price of Telling Time](../the-price-of-telling-time/index.html) put a price on one half of that. A clock that tells others its ticks must pay for each one.

> **Does telling where cost the same as telling when? And what does it cost to tell both?**

An *event* is a place and a moment together. It is the smallest piece of a shared world: this, here, now.

## The rules

A messenger can be a particle, a flash of light or many particles together. It leaves from the event that takes place and then travels freely. The same kind of messenger leaves from every event, so the only difference between two messengers is the shift in space and time between their starts. Whoever meets it may catch all of it, whenever and wherever they like. They must then name the event with certainty.

We use one fact about nature. A messenger with energy $E$ and momentum $\mathbf p$ always has

$$E\ge c\,|\mathbf p| .$$

We write $\tau$ for the step in time and $L$ for the step in space.

## Where and when

**The price of when** is known [@1; @2]. For an endless row of moments it is $h/2\tau$.

**The price of where** is also known, up to the factor $c$. Margolus found the least average momentum for an odd number of places in a row [@2], and Luo found it for two [@3]. For an endless row it gives $hc/4L$.

So over the distance light crosses in one step of time, **telling where costs half as much as telling when**. The reason is simple. To mark a moment, a messenger needs a spread of energies, and all of them must lie above zero. To mark a place it needs an equal spread of momenta, but these can lie on both sides of zero.

**Theorem 1.** *Let the places form any endless grid in space, and let there be $k$ moments, a time $\tau$ apart, at each place. The least mean energy of a messenger that tells both is*

$$E_{\text{event}}=\underbrace{\frac h{2\tau}\Big(1-\frac1k\Big)}_{\text{when}}+\underbrace{c\,\langle|\mathbf q|\rangle}_{\text{where}} .$$

*Here $\langle|\mathbf q|\rangle$ is the average distance from the center in the cell of momenta that belongs to the grid of places. For places in one row it is $h/4L$.*

*Proof.* Momenta that differ by a step of the reciprocal grid act alike on every place. Sort all momenta into classes of this kind and let $\mathbf q$ be the shortest one in each class. Then $E\ge c|\mathbf p|\ge c|\mathbf q|$.

Two messengers with a shift of $n$ moments and any shift between places must be perfectly distinct. So the average of $e^{2\pi i(nE\tau-\mathbf p\cdot\mathbf r)/h}$ is zero for every place $\mathbf r$ in the grid, unless both shifts are zero. For $n=0$ this says that all classes $\mathbf q$ are equally likely. For $n=1,\dots,k-1$ it holds for every $\mathbf r$, so the average of $e^{2\pi inE\tau/h}$ must vanish *within each class*. Within a class the energy starts no lower than $c|\mathbf q|$. The bound for a clock with $k$ ticks [@1; @4] then says that the mean energy in that class is at least $c|\mathbf q|+\frac h{2\tau}(1-\frac1k)$. Averaging over the classes gives the formula.

It is reached by spreading each class evenly over the energies $c|\mathbf q|+\frac{jh}{k\tau}$ with $j=0,\dots,k-1$. Every such pair of energy and momentum can be carried by two flashes of light. $\blacksquare$

::: {.fig data-fig="sum" data-cap="**Figure 1. The two prices add up.** Dots are events, with places along the row and time running up. A messenger leaves from one of them. The bars show the least energy it needs, from Theorem 1 for an endless row."}
:::

The two prices could have helped each other, since one messenger with one energy does both jobs. For a grid like this they do not.

For a small number of places the sum is not always exact. With 3 places and 4 moments we found a price 4% below it.

## A floor for any arrangement

Grids like this are only one way to arrange events. They can be slanted, staggered or without any pattern. The next result covers them all.

**Theorem 2.** *Let an endless set of events have $\nu$ events per unit of spacetime, counted in space and in $ct$ over larger and larger regions. If one kind of messenger tells all of them apart with certainty, its mean energy is at least*

$$E_{\min}=\frac45\Big(\frac3\pi\Big)^{1/4}hc\,\nu^{1/4} .$$

*Proof.* Set $h=c=1$. Let $\rho$ be the spread of the messenger over energy and momentum, $k=(E,\mathbf p)$. That the messengers are perfectly distinct means that the waves $e^{2\pi ig\cdot k}$, one for each event $g$, are orthonormal when averaged over $\rho$. If the messenger is in a mixed state, or entangled with something else, this holds for each pure part of it.

*First step: $\rho$ is nowhere larger than $1/\nu$.* Take any smooth function $\varphi(k)$ that vanishes far out, and let $G(x)$ be the squared size of the Fourier transform of $\varphi\rho$ at $x$. For orthonormal waves, Bessel's inequality gives

$$\sum_gG(g+a)\le\int\varphi^2\rho$$

for every shift $a$. Average this over all shifts $a$. The left side becomes $\nu\int G(x)\,dx$. So this integral is finite, which means that $\varphi\rho$ is an ordinary function, and by Plancherel's theorem the integral equals $\int\varphi^2\rho^2$. Hence

$$\nu\int\varphi^2\rho^2\le\int\varphi^2\rho$$

for every $\varphi$, which is possible only if $\nu\rho\le1$ everywhere.

*Second step: fill the cone from the bottom.* All of $\rho$ lies where $E\ge|\mathbf p|$, and it can be no denser than $1/\nu$. The mean energy is least if the cone is filled evenly up to some energy $E_0$. The volume of the cone up to $E_0$ is $\frac\pi3E_0^4$, and it must equal $\nu$. In such a cone the mean energy is $\frac45E_0$. $\blacksquare$

With one direction of space in place of three, the same proof gives $\frac23hc\sqrt\nu$.

That a measure with many orthogonal waves must have a bounded density is familiar in mathematics [@5]. What we add is the constant in this form and its use for events.

::: {.fig data-fig="cone" data-cap="**Figure 2. Filling the cone.** Each point is an energy and a momentum in one direction of space. No messenger can lie outside the cone. Both shaded regions have the same area, one unit per event, and both start from the bottom. The floor fills it evenly. A grid must use a shape whose copies cover the plane without gaps."}
:::

**The same for everyone.** Two observers who move past each other disagree about where and when events lie, and about which are simultaneous. They agree on $\nu$. So the floor is the same for all of them, although the energy of a given messenger is not.

**How close can one get?** The floor itself would need a cone with a flat top, and copies of that do not fill spacetime without gaps. In a search over 240 grids the best one costs $0.819\,hc\,\nu^{1/4}$, which is 3.5% above the floor. Its places are staggered from one moment to the next. A plain cubic grid with $L=c\tau$ costs $0.98$. The true least price lies between $0.791$ and $0.819$.

**In daily life** the price is small. To announce an event in every cubic millimetre, each time light crosses a millimetre, takes $1.6\times10^{-22}$ joules an event. That adds up to $0.05$ watts for each cubic metre. But the power grows as the fifth power of the fineness. With microns in place of millimetres it is $5\times10^{13}$ watts.

## One particle is not enough

**Theorem 3.** *No single free particle, whatever its energy, can tell with certainty all the events of a set that fills spacetime with a positive density.*

*Proof.* The energy of a free particle is fixed by its momentum. So all of its $\rho$ lies on a surface with no volume. By the first step above, $\rho$ would have to be spread over a volume of at least $\nu$. $\blacksquare$

The picture is simplest in one direction of space. A flash that moves to the right looks the same whether it left from here and now, or from one step to the right one step later. It tells which light path it is on, but not where on that path it began. Two flashes, one each way, cross at one point only. Jaekel and Reynaud built a quantum description of events on this picture of two light pulses [@6].

::: {.fig data-fig="flash" data-cap="**Figure 3. One flash or two.** Time runs up and light moves at 45 degrees. With one flash, every event on the gold line fits what the reader sees. With two, only one event does."}
:::

So an event is a meeting. It takes at least two things to say that something happened here and now.

## What gravity adds

This section is theory. As in the earlier paper, it uses the rule of thumb that energy $E$ within a radius $R$ must obey $R\ge2GE/c^4$, or it becomes a black hole.

Take a region of radius $R$ that carries all its energy from the start. Let it announce events everywhere inside it for a time $T$, each with its own messenger. If the events are a distance $\ell=\nu^{-1/4}$ apart, in space and in $ct$, there are $\frac{4\pi}3R^3cT/\ell^4$ of them. With the price from Theorem 2 and the Planck length $\ell_P$ this gives

$$\ell\ge\Big(\frac{16\pi^2a}3\,\ell_P^2R^2cT\Big)^{1/5},\qquad a=0.791 .$$

For a region the size of the distance light has traveled since the Big Bang, and for that time, $\ell$ is about **120 metres**, or 0.4 millionths of a second. That is $6\times10^{96}$ events.

It is a rough figure. The universe expands, and it is not a ball on the edge of becoming a black hole. But it says something plain. **A universe that pays from its own store cannot tell everyone about everything.** Most of what happens in it must go unannounced, or be told to a few, or be told by the same messenger as something else.

Lloyd and colleagues counted how many ticks and clicks can *happen* in a region before it collapses [@7]. Their count grows as $RT$, and gives about $10^{123}$ for the universe so far. By our count, far fewer can each be announced.

## What it means

**A shared world is paid for event by event.** Time told and space told have the same kind of price, and one messenger that tells both pays both.

**Space and time differ in one way here.** Where is half the price of when. This comes from the fact that energy has a lowest value and momentum does not. It is a real difference between the two, in ordinary physics, and it does not depend on who looks.

**What it says about the theory.** The Inner Simulation says that space and time are rendered by each of us and agreed on by comparing. The result does not prove that. It uses ordinary space and time from the start. What it shows is that agreement about events has a cost with a floor under it, and that this floor is one of the few things that all observers share.

## Tests

The rules for each round were committed to the repository before its first run.

**Round one. Two passed and two failed as written.**

| Test | Result | What happened |
|:---|:---|:----------|
| **Small grids:** is the least energy for 3 and 5 places and 2 to 4 moments within 1% of the sum of the two prices? | **Failed** | Four of six agreed. With 3 places it was 1.4% lower for 3 moments and 4% lower for 4. |
| **The floor in one direction of space:** does no grid in a search go below $\frac23$, and does the best come within 10%? | **Passed** | The best had 0.677, which is 1.5% above. |
| **The floor in full spacetime:** the same for 240 grids, within 15%. | **Passed** | None went below. |
| **Two flashes, simulated:** are 49 events told apart, with overlaps below $10^{-6}$? | **Failed** | Overlaps of $10^{-3}$. Points on the edge of the region had been counted with the wrong weight. |

**Round two. All three passed.**

| Test | Result | What happened |
|:---|:---|:----------|
| **Two flashes again,** with every point counted once. | **Passed** | Overlaps below $10^{-16}$. The energy was 0.750, and Theorem 1 gives 0.750. |
| **One flash against two,** for events on one light path. | **Passed** | One flash never tells them apart, which is true by design. Two always do. |
| **The best grid again,** with 200,000 new points. | **Passed** | 0.8186, with an error of 0.0004. |

## What is new and what is not

Margolus and Levitin found the price of when [@1]. Margolus later treated moments and places with the same mathematics, and noted that the lowest-width bounds hold for an odd number of steps [@2]. He links energy, momentum and shifts in space and time for a moving system, and we did not find a joint price for events there. Luo treated two places [@3]. Lloyd and colleagues count events but do not price the news of them [@7]. Jaekel and Reynaud describe an event by two light pulses [@6].

What this paper adds is the exact sum in Theorem 1, the floor for any arrangement in Theorem 2, the limit on one particle in Theorem 3, and the estimate with gravity. We found no earlier statement of these in several searches.

## Limits

- **Certainty.** The reader is never wrong. Mistakes would lower the price, as they do for time alone.
- **Endless sets.** The floor is for sets of events without an end. A few events can be cheaper.
- **One kind of messenger.** It is the same for every event. Marks that differ from place to place, such as signposts, are not covered. They have to be agreed on beforehand.
- **The best arrangement is not known.** We have a floor and a grid 3.5% above it.
- **Gravity is treated roughly.**
- **It has not been peer reviewed.**

## Conclusion

To say when costs energy. To say where costs half as much. To say both costs the sum, and no clever arrangement of events can bring the price below a floor that all observers agree on. One particle cannot carry the news of an event by itself. It takes two.

## Methods {.unnumbered}

Small grids were solved by linear programming. The price of a slanted grid was found by taking, for each class of energy and momentum, the lowest member inside the cone. The simulation prepares two flashes on 400 steps of momentum and computes the overlap for each of the 168 shifts among 49 events. Everything can be reproduced with [`tests.py`](tests.py) and [`tests_two.py`](tests_two.py), in under a minute.

## References {.unnumbered}

::: {#refs-list}
1. Margolus, N., & Levitin, L. B. (1998). The maximum speed of dynamical evolution. *Physica D*, 120, 188–195. [arXiv:quant-ph/9710043](https://arxiv.org/abs/quant-ph/9710043)
2. Margolus, N. (2021). The maximum distinctness of physical systems (first posted as Counting distinct states in physical dynamics). [arXiv:2111.00297](https://arxiv.org/abs/2111.00297). See also Margolus, N. (2011). The finite-state character of physical dynamics. [arXiv:1109.4994](https://arxiv.org/abs/1109.4994)
3. Luo, S. (2001). Variation of the Heisenberg uncertainty relation involving an average. *Journal of Physics A*, 34, 3289. Read through reference 2.
4. Cox, K. (2026). [The Price of Telling Time](../the-price-of-telling-time/index.html), Theorem 1.
5. Lai, C.-K. (2011). On Fourier frame of absolutely continuous measures. *Journal of Functional Analysis*. [arXiv:1103.4691](https://arxiv.org/abs/1103.4691)
6. Jaekel, M.-T., & Reynaud, S. (1996). Space-time localisation with quantum fields. *Physics Letters A*. [arXiv:quant-ph/9606030](https://arxiv.org/abs/quant-ph/9606030)
7. Giovannetti, V., Lloyd, S., & Maccone, L. (2005). Quantum limits to the measurement of spacetime geometry. [arXiv:quant-ph/0505064](https://arxiv.org/abs/quant-ph/0505064)
:::
