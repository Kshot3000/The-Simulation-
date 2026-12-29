## Abstract {.unnumbered}

In a universe that stands still as a whole, time can exist for those inside if one part, a clock, is entangled with the rest. [What Time Costs](../what-time-costs/index.html) showed that a clock which waits can buy distinct moments with very little entanglement. This paper asks what the waiting costs. The answer is an exact inequality between three quantities: the entanglement $E$ between the system and everything else, the system's largest spread in energy $\Delta E$, and the time $T$ that the clock shows. If the system passes through two moments that can be told apart with certainty, then

$$2^{E}\;\ge\;1+2\sqrt{d(1-d)}$$

$$d=\frac{\pi-2}{4}\,\frac{\hbar}{\Delta E\,T}.$$

When the entanglement is small this says that $(E\ln2)^2\,\Delta E\,T$ is at least about $(\pi-2)\hbar$. The bound is reached by one history: start at the first moment, rest half way, and end at the second. So entanglement can be made as small as we like, but only by paying in energy or in time, and with none at all nothing ever becomes distinct. A second theorem covers any number of moments $k$. For many moments and little entanglement,

$$k\;\lesssim\;\frac{E\ln2}{\sqrt{\pi+2}}\,\sqrt{\frac{\Delta E\,T}{\hbar}},$$

and explicit histories come within 8% of this count. So the number of moments a still universe can hold is, up to a constant, its entanglement times the square root of its energy spread times time. Both theorems are proven for any system and any driving, in a model with an ideal clock. Of six tests with rules fixed in advance, the first three failed as written and the last three passed. We found no earlier statement of either inequality.

## The question

Page and Wootters showed how a motionless universe can contain time [@1]. The whole is one unchanging quantum state. One part serves as a clock, and the rest looks different for each reading of the clock. The two must be entangled, or the rest would look the same at every reading.

The earlier paper found the least entanglement for a given number of distinct moments. It can be tiny if the system waits, repeating one state for most of the readings. But it let the system jump from one moment to the next in a single tick. Real systems cannot jump. How fast a state can change is limited by its spread in energy, a law found by Mandelstam and Tamm in 1945 [@2]. That suggests a sharper question:

> **If change takes energy as well as entanglement, what is the least a moment can cost?**

## The model

The clock runs evenly from $0$ to $T$ and its readings can be told apart perfectly. At reading $t$ the system is in the pure state $\psi(t)$. It may be driven in any way, so its energy operator can change with time. The whole universe is then the still state

$$|\Psi\rangle=\frac1{\sqrt T}\int_0^T|t\rangle\otimes|\psi(t)\rangle\,dt .$$

**Entanglement.** Averaged over the clock, the system is in the state $\bar\rho=\frac1T\int\psi\psi^\dagger dt$. The logarithmic negativity $E$ [@3], a standard measure of entanglement, is given by $2^E=(\operatorname{Tr}\sqrt{\bar\rho})^2$. A pair of maximally entangled qubits has $E=1$, called one unit here. If copies of the clock's reading have leaked away, $E$ stands for the system's entanglement with everything else, and nothing below changes.

**Energy.** Let $\Delta E$ be the largest spread in energy the system ever has. The angle between two states is $\arccos|\langle\phi|\psi\rangle|$. It is $0$ for states that are the same and $\pi/2$ for states that can be told apart with certainty. The state's direction turns at the rate $\Delta E(t)/\hbar$ [@4], so never faster than $\Delta E/\hbar$. Write

$$x=\frac{\Delta E\,T}{\hbar}$$

for the furthest it could turn in all. To get from one moment to a distinct one, it needs $x\ge\pi/2$. That is the Mandelstam–Tamm limit.

## The result

**Theorem 1.** *Suppose the system passes through two states an angle $\theta$ apart. Then*

$$2^{E}\;\ge\;1+2\sqrt{d(1-d)}$$

$$d=\frac{\theta-\sin\theta}{2x},$$

*and some history reaches this exactly. For two moments that can be told apart with certainty, $\theta=\pi/2$ and $d=(\pi-2)/4x$.*

*Proof.* Let $\lambda$ be the largest eigenvalue of $\bar\rho$ and $\phi$ its eigenvector. Let $\alpha(t)$ be the angle between $\psi(t)$ and $\phi$. Then

$$1-\lambda=\frac1T\int_0^T\sin^2\alpha(t)\,dt .$$

*Step 1: this is at least $d$.* At the two moments the angles to $\phi$ are $\alpha_1$ and $\alpha_2$, with $\alpha_1+\alpha_2\ge\theta$ by the triangle inequality. Between them the state turns through some total angle $L\ge\theta$. After turning by $s$ from the first moment, its angle to $\phi$ is at least the largest of $\alpha_1-s$, $\alpha_2-(L-s)$ and $0$. Turning by $ds$ takes a time of at least $\hbar\,ds/\Delta E$. With $F(a)=\int_0^a\sin^2$, this gives

$$x\,(1-\lambda)\;\ge\;F(\alpha_1)+F(\alpha_2)-2F(h)$$

$$h=\max\!\Big(0,\frac{\alpha_1+\alpha_2-L}2\Big).$$

$F$ is convex between $0$ and $\pi/2$, so the right side is least when $\alpha_1=\alpha_2$. If $h=0$ it is then at least $2F(\theta/2)$. If $h>0$ it is at least $2F(\theta/2+h)-2F(h)$, which grows with $h$ because $\sin^2$ is increasing, so again it is at least $2F(\theta/2)$. Finally $2F(\theta/2)=(\theta-\sin\theta)/2$.

*Step 2: from $\lambda$ to entanglement.* If $\lambda\ge\frac12$, the roots of the other eigenvalues add up to at least the root of their sum, so

$$2^E\ge(\sqrt\lambda+\sqrt{1-\lambda})^2=1+2\sqrt{\lambda(1-\lambda)} .$$

This grows with $1-\lambda$ up to $\frac12$, so Step 1 gives the bound. If $\lambda<\frac12$, then $\operatorname{Tr}\sqrt{\bar\rho}\ge\operatorname{Tr}\bar\rho/\sqrt\lambda$ gives $2^E\ge1/\lambda>2$, which is more than the bound ever asks for.

*Reaching it.* Take the shortest path between the two moments, at full speed, and spend all the spare time at its middle. Both moments are then $\theta/2$ from the middle, every step above is an equality, and $\bar\rho$ has only two nonzero eigenvalues, $1-d$ and $d$. $\blacksquare$

::: {.fig data-fig="rest" data-cap="**Figure 1. The cheapest way to have two moments.** Exact. The gold dot is the state of the system. The two ends of the half circle can be told apart with certainty. On this drawing an angle between states appears doubled. The dot leaves one end, rests at the middle, and goes on to the other. Give it more energy or more time and it needs less entanglement."}
:::

## Any number of moments

Let the system pass through $k$ moments, every one distinct from every other. Define

$$G(\beta)=F(\beta)-F\big(\max(\beta-\tfrac\pi4,0)\big),$$

and let $R_k$ be the least value of

$$\sum_{i=1}^k\sin\beta_i\,\sqrt{w_i\,G(\beta_i)}\qquad\text{with}\quad\sum_i\cos^2\beta_i=1,$$

where $w_i=1$ for the first and last moment and $2$ for the rest.

**Theorem 2.** *With $D=R_k^2/x$, the entanglement obeys*

$$2^E\;\ge\;1+2\sqrt{D(1-D)}\quad\text{if }D\le\tfrac12,$$

*and $2^E\ge\max(2,D)$ otherwise. For $k=2$ this is Theorem 1.*

*Proof.* Let $\lambda$ and $\phi$ be the largest eigenvalue of $\bar\rho$ and its eigenvector, and let $P$ project onto everything perpendicular to $\phi$. Since $\bar\rho$ has $\phi$ as an eigenvector, $\operatorname{Tr}\sqrt{\bar\rho}=\sqrt\lambda+r$ with $r=\operatorname{Tr}\sqrt{P\bar\rho P}$.

*Step 1: each moment adds to $r$.* Give each moment $m_i$ its own window $W_i$ of the history, with no two overlapping. Then

$$r\;\ge\;\sum_i\sqrt{q_i},\qquad q_i=\frac1T\int_{W_i}|\langle m_i|P|\psi(t)\rangle|^2dt .$$

To see this, use the fact that $r$ is the lowest value of $\frac12\operatorname{Tr}(P\bar\rho P\,Y+Y^{-1})$ over positive operators $Y$ perpendicular to $\phi$. The moments are orthonormal, so $\operatorname{Tr}Y^{-1}\ge\sum_iu_i$ with $u_i=\langle m_i|PY^{-1}P|m_i\rangle$. By the Cauchy–Schwarz inequality, $\langle\psi|PYP|\psi\rangle\ge|\langle m_i|P|\psi\rangle|^2/u_i$. Adding up the windows gives at least $\frac12\sum_i(q_i/u_i+u_i)$, and each term is at least $\sqrt{q_i}$.

*Step 2: how large the $q_i$ must be.* Two distinct moments are at least $\pi/2$ of turning apart, so each can have the nearest $\pi/4$ of turning on either side, or on one side for the first and last. Let $\beta_i$ be the angle between $m_i$ and $\phi$. After turning by $s$ away from $m_i$, the overlap $|\langle m_i|P|\psi\rangle|$ is still at least $\sin\beta_i\sin(\beta_i-s)$, for $s\le\beta_i$. Hence $q_i\ge\sin^2\!\beta_i\,w_iG(\beta_i)/x$. The moments are orthonormal, so $\sum\cos^2\beta_i\le1$. The sum only shrinks as the angles do, so its least value is at $\sum\cos^2\beta_i=1$, and $r\ge R_k/\sqrt x=\sqrt D$.

*Step 3.* Also $r\ge\sqrt{1-\lambda}$, as in Theorem 1. If $\lambda<\frac12$ then $2^E\ge1/\lambda>2$. If $\lambda\ge\frac12$ and $D\le\frac12$, then $\sqrt\lambda+r$ is least when $1-\lambda=D$, which gives $\sqrt{1-D}+\sqrt D$. If $\lambda\ge\frac12$ and $D>\frac12$, both terms are at least $1/\sqrt2$, and $2^E\ge r^2\ge D$. $\blacksquare$

**How good is it?** For small entanglement the theorem says that the cost $(E\ln2)^2\,\Delta E\,T/\hbar$ is at least about $4R_k^2$. Two explicit histories give prices that are enough. In the *star*, the system rests in one state and goes out to each moment and back. In the *chain*, it goes straight from moment to moment and rests once on the way.

| Distinct moments | Proven floor | Best history found | Star | Chain |
|:--|:--|:--|:--|:--|
| 2 | 1.14 | 1.14 | 1.14 | 1.14 |
| 3 | 7.02 | 7.16 | 7.17 | 10.2 |
| 4 | 20.0 | 20.5 | 20.7 | 29.8 |
| 5 | 41.2 | 42.6 | 42.9 | 62.1 |
| 6 | 71.0 | 74.1 | 74.5 | 106 |
| 10 | 280 | not searched | 300 | 402 |
| 100 | 46,000 | not searched | 53,700 | 57,200 |

For large $k$ the floor approaches $(\pi+2)k^2\approx5.14k^2$ and the chain approaches $5.93k^2$. The true price of many moments therefore lies between the two, and grows as the square of their number.

::: {.fig data-fig="many" data-cap="**Figure 2. Resting between visits.** The star history, drawn as a map and not to scale. The gold dot rests in the middle and visits each moment in turn. The bar runs from the proven floor to the price of this history, so the true least price is somewhere in the light part."}
:::

## What it means

**A second moment costs three things.** For small entanglement the law for two moments takes a simple form,

$$(E\ln 2)^2\;\Delta E\;T\;\gtrsim\;(\pi-2)\,\hbar .$$

The familiar limit on energy and time says that a distinct moment needs $\Delta E\,T\ge\frac\pi2\hbar$. That is one end of the scale. The other two factors can be traded beyond it. To halve the entanglement, the product of energy spread and time must grow fourfold.

| $\Delta E\,T/\hbar$ | Least entanglement for two distinct moments |
|:--|:--|
| $\pi/2$, the least possible | 0.82 units |
| 5 | 0.55 units |
| 40 | 0.22 units |
| 300 | 0.09 units |
| $1.5\times10^{15}$: one electronvolt for one second | 0.00000004 units |

**Counting moments.** For many moments the price grows as $k^2$, so the number that can be had grows in step with the entanglement and with the square root of energy spread times time. One unit of entanglement, one electronvolt of spread and one second allow at most about 24 million distinct moments. A steady clock with one unit allows only two. The difference is what waiting buys.

**No entanglement, no second moment.** At $E=0$ the law cannot be met with any finite energy and time. The earlier paper proved that already. What is added is how the end is approached. As entanglement runs out, keeping even two moments apart takes a growing amount of energy or time, without limit.

**The cheapest history of two moments hardly moves.** It spends nearly all its time in one state that is neither of the two moments, and visits each only for an instant, at the ends. This is the state closest to both at once.

**Blurred moments cost much less.** If the two moments are only a small angle $\theta$ apart, $d$ is close to $\theta^3/12x$. Half the angle needs about an eighth of the energy and time for the same entanglement.

## Tests

Each theorem was derived by hand first. The pass rules were then committed to the repository before the test script had been run.

**Round one, two moments. All three tests failed as written.**

| Test | Result | What happened |
|:---|:---|:----------|
| **Bound:** does a search over paths in 2, 3 and 4 dimensions stay above the bound, and come within 3% of it in all 18 cases? | **Failed** | No path fell below the bound. The best came within 3% in 16 cases, and 3.5% and 5.7% above it in the other two. |
| **Resting:** in at least 90% of cases, does the best path spend most of its time near one state half way between the moments? | **Failed** | 12 of 18 cases, or 67%. Five misses were at $x$ of 2 or 3, where there is too little spare time to rest that long, which the rule overlooked. In the sixth, at $x=40$, the rest was slightly off centre. |
| **Three moments:** at $x=300$, do three distinct moments cost four times as much, in $(E\ln2)^2\Delta E\,T$, as two? | **Failed** | The best history found costs 5.9 times as much. |

The first failure is a weakness of the search, since the theorem names a path that reaches the bound. That path was checked separately, by averaging it directly, and agrees with the formula to one part in a billion. A further check drove 3,000 systems of two to five levels at random. None fell below the bound, and the closest came within 1.3%. That check was made after the tests and had no pass rule.

The third failure was the useful one. Three moments were dearer than the obvious guess, and looking for the reason led to Theorem 2, which puts the floor for three at 6.2 times the price of two.

**Round two, three to six moments. All three passed.**

| Test | Result | What happened |
|:---|:---|:----------|
| **Floor:** does a search over paths ever find a price below Theorem 2? | **Passed** | Never. |
| **Known shapes:** is the best path found within 3% of the cheaper of star and chain? | **Passed** | Within 0.9%, and always slightly cheaper than the star. So the star is very good but not perfect. |
| **Tightness:** is the best path found within 10% of the floor? | **Passed** | 1.9% above it for three moments, rising to 4.4% for six. |

The first checks the proof. The other two were open. As a second route, 6,000 histories with two to eight moments and any amount of spare time were averaged directly. None fell below Theorem 2, beyond a sampling error that shrinks to nothing as the sampling gets finer. The closest are two-moment histories, where the law is exact.

::: {.fig data-fig="price" data-cap="**Figure 3. The price of two moments.** The line is Theorem 1. Blue dots are the best histories found by a search that was not told the answer, in 2, 3 and 4 dimensions. The shaded region is ruled out."}
:::

## What is new and what is not

The ingredients are known. The limit on speed is due to Mandelstam and Tamm [@2], and its geometric form to Anandan and Aharonov [@4]. Margolus and Levitin found a companion limit that uses the average energy [@5].

The closest earlier result is by Boette and Rossignoli [@6]. For a system with a fixed energy operator and equally spaced readings, they found the least entanglement between system and time for given first and last states. It is reached by steady motion along the shortest path, and they connect that path to the Mandelstam–Tamm limit. Their measure is a different one, the quadratic entropy. Here the motion may be driven, so it can stop and wait, and that is what brings the time and the energy into the price. A recent paper by Cadoni, Sanna and Tuveri [@7] finds the energy spread needed for a distinguishable record within a given thermal time. We could read only its summary, which does not mention entanglement.

Limits on how many distinct states a system can pass through in a given time, for a given energy, are also known [@5]. They do not involve entanglement. Step 1 of the second proof is a cousin of Montanaro's bound on telling pure states apart [@8].

We found no earlier statement of either three-way inequality in several searches. The proofs are short, so they may exist under another name.

## Limits

- **It is a model.** The clock is ideal, runs evenly, and is not disturbed by the system. Nothing here shows that our universe is a still state of this kind.
- **It follows from standard quantum theory.** An experiment could check it, but success would not single out the inner simulation as a whole.
- **Driving is free here.** Stopping and starting the system needs an energy operator that changes with time. What runs that change, and what it costs, is left out. If the clock itself has to do it, the full price may be higher.
- **The law for three or more moments is not quite exact.** The true price is a little above the floor, by at most 16% when there are very many moments.
- **It has not been peer reviewed.**

## Conclusion

In a still universe, moments are not free. Entanglement, energy spread and elapsed time are joined by one exact inequality. Any of the three can be made small if the others are large enough, down to the known limit on energy and time, but entanglement can never reach zero. The number of distinct moments grows in step with the entanglement and with the square root of energy spread times time. The next question is whether a clock that does its own driving must pay more.

## Methods {.unnumbered}

Paths were made of 48 straight arcs, with rests allowed at every joint, and improved by gradient descent from four random starts per case. The search was not given the resting path. Its first version got stuck far above the bound in trial runs. The starting paths, a temporary smoothing term and the number of steps were then changed until it worked better, before the full test was run. The first full run stopped on an error while saving, and was repeated unchanged. The pass rules were not touched. In the three-moment test, six starts each in three and four dimensions agreed within 0.1% on the cost $2^E$. Everything can be reproduced with [`tests.py`](tests.py) (about two minutes) and [`check.py`](check.py) (about one) for two moments, and with [`many.py`](many.py) and [`many_check.py`](many_check.py) (under a minute each) for more. The search for three to six moments treats the limit of long times, where the price depends only on the moving part of the path.

## References {.unnumbered}

::: {#refs-list}
1. Page, D. N., & Wootters, W. K. (1983). Evolution without evolution: Dynamics described by stationary observables. *Physical Review D*, 27, 2885–2892.
2. Mandelstam, L., & Tamm, I. (1945). The uncertainty relation between energy and time in non-relativistic quantum mechanics. *Journal of Physics (USSR)*, 9, 249–254.
3. Vidal, G., & Werner, R. F. (2002). Computable measure of entanglement. *Physical Review A*, 65, 032314. [arXiv:quant-ph/0102117](https://arxiv.org/abs/quant-ph/0102117)
4. Anandan, J., & Aharonov, Y. (1990). Geometry of quantum evolution. *Physical Review Letters*, 65, 1697–1700.
5. Margolus, N., & Levitin, L. B. (1998). The maximum speed of dynamical evolution. *Physica D*, 120, 188–195. [arXiv:quant-ph/9710043](https://arxiv.org/abs/quant-ph/9710043)
6. Boette, A., & Rossignoli, R. (2018). History states of systems and operators. *Physical Review A*, 98, 032108. [arXiv:1806.00956](https://arxiv.org/abs/1806.00956)
7. Cadoni, M., Sanna, A. P., & Tuveri, M. (2026). Quantum speed limit in thermal time and the price of resolvable records. [arXiv:2612.36988](https://arxiv.org/abs/2612.36988)
8. Montanaro, A. (2007). On the distinguishability of random quantum states. *Communications in Mathematical Physics*, 273, 619–636. [arXiv:quant-ph/0607011](https://arxiv.org/abs/quant-ph/0607011)
:::
