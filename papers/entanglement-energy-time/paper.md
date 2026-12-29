## Abstract {.unnumbered}

In a universe that stands still as a whole, time can exist for those inside if one part, a clock, is entangled with the rest. [What Time Costs](../what-time-costs/index.html) showed that a clock which waits can buy distinct moments with very little entanglement. This paper asks what the waiting costs. The answer is an exact inequality between three quantities: the entanglement $E$ between the system and everything else, the system's largest spread in energy $\Delta E$, and the time $T$ that the clock shows. If the system passes through two moments that can be told apart with certainty, then

$$2^{E}\;\ge\;1+2\sqrt{d(1-d)}$$

$$d=\frac{\pi-2}{4}\,\frac{\hbar}{\Delta E\,T}.$$

When the entanglement is small this says that $(E\ln2)^2\,\Delta E\,T$ is at least about $(\pi-2)\hbar$. The bound is reached by one history: start at the first moment, rest half way, and end at the second. So entanglement can be made as small as we like, but only by paying in energy or in time, and with none at all nothing ever becomes distinct. The inequality is proven for any system and any driving, in a model with an ideal clock. Three tests with rules fixed in advance all failed as written. In the first, no history was found below the bound, but the search did not get close enough to it in 2 of 18 cases. The other two were guesses about matters the proof does not settle. We found no earlier statement of the inequality.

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

**Theorem.** *Suppose the system passes through two states an angle $\theta$ apart. Then*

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

## What it means

**One moment costs three things.** For small entanglement the law takes a simple form,

$$(E\ln 2)^2\;\Delta E\;T\;\gtrsim\;(\pi-2)\,\hbar .$$

The familiar limit on energy and time says that a distinct moment needs $\Delta E\,T\ge\frac\pi2\hbar$. That is one end of the scale. The other two factors can be traded beyond it. To halve the entanglement, the product of energy spread and time must grow fourfold.

| $\Delta E\,T/\hbar$ | Least entanglement for two distinct moments |
|:--|:--|
| $\pi/2$, the least possible | 0.82 units |
| 5 | 0.55 units |
| 40 | 0.22 units |
| 300 | 0.09 units |
| $1.5\times10^{15}$: one electronvolt for one second | 0.00000004 units |

**No entanglement, no second moment.** At $E=0$ the law cannot be met with any finite energy and time. The earlier paper proved that already. What is added is how the end is approached. As entanglement runs out, keeping even two moments apart takes a growing amount of energy or time, without limit.

**The cheapest history hardly moves.** It spends nearly all its time in one state that is neither of the two moments, and visits each only for an instant, at the ends. This is the state closest to both at once.

**Blurred moments cost much less.** If the two moments are only a small angle $\theta$ apart, $d$ is close to $\theta^3/12x$. Half the angle needs about an eighth of the energy and time for the same entanglement.

## Tests

The theorem was derived by hand first. The pass rules below were then committed to the repository before the test script had been run. **All three tests failed as written.**

| Test | Result | What happened |
|:---|:---|:----------|
| **Bound:** does a search over paths in 2, 3 and 4 dimensions stay above the bound, and come within 3% of it in all 18 cases? | **Failed** | No path fell below the bound. The best came within 3% in 16 cases, and 3.5% and 5.7% above it in the other two. |
| **Resting:** in at least 90% of cases, does the best path spend most of its time near one state half way between the moments? | **Failed** | 12 of 18 cases, or 67%. Five misses were at $x$ of 2 or 3, where there is too little spare time to rest that long, which the rule overlooked. In the sixth, at $x=40$, the rest was slightly off centre. |
| **Three moments:** at $x=300$, do three distinct moments cost four times as much, in $(E\ln2)^2\Delta E\,T$, as two? | **Failed** | The best history found costs 5.9 times as much. |

The first failure is a weakness of the search, since the theorem names a path that reaches the bound. That path was checked separately, by averaging it directly, and agrees with the formula to one part in a billion. A further check drove 3,000 systems of two to five levels at random. None fell below the bound, and the closest came within 1.3%. That check was made after the tests and had no pass rule.

The third failure is the useful one. Three moments are dearer than the obvious guess, and we have no formula for them yet.

::: {.fig data-fig="price" data-cap="**Figure 2. The price of two moments.** The line is the theorem. Blue dots are the best histories found by a search that was not told the answer, in 2, 3 and 4 dimensions. The shaded region is ruled out."}
:::

## What is new and what is not

The ingredients are known. The limit on speed is due to Mandelstam and Tamm [@2], and its geometric form to Anandan and Aharonov [@4]. Margolus and Levitin found a companion limit that uses the average energy [@5].

The closest earlier result is by Boette and Rossignoli [@6]. For a system with a fixed energy operator and equally spaced readings, they found the least entanglement between system and time for given first and last states. It is reached by steady motion along the shortest path, and they connect that path to the Mandelstam–Tamm limit. Their measure is a different one, the quadratic entropy. Here the motion may be driven, so it can stop and wait, and that is what brings the time and the energy into the price. A recent paper by Cadoni, Sanna and Tuveri [@7] finds the energy spread needed for a distinguishable record within a given thermal time. We could read only its summary, which does not mention entanglement.

We found no earlier statement of the three-way inequality in several searches. The proof is short, so it may exist under another name.

## Limits

- **It is a model.** The clock is ideal, runs evenly, and is not disturbed by the system. Nothing here shows that our universe is a still state of this kind.
- **It follows from standard quantum theory.** An experiment could check it, but success would not single out the inner simulation as a whole.
- **Driving is free here.** Stopping and starting the system needs an energy operator that changes with time. What runs that change, and what it costs, is left out. If the clock itself has to do it, the full price may be higher.
- **It covers two moments.** For three or more there is only a numerical search.
- **It has not been peer reviewed.**

## Conclusion

In a still universe, moments are not free. Entanglement, energy spread and elapsed time are joined by one exact inequality. Any of the three can be made small if the others are large enough, down to the known limit on energy and time, but entanglement can never reach zero. The next questions are the exact price of three or more moments, and whether a clock that does its own driving must pay more.

## Methods {.unnumbered}

Paths were made of 48 straight arcs, with rests allowed at every joint, and improved by gradient descent from four random starts per case. The search was not given the resting path. Its first version got stuck far above the bound in trial runs. The starting paths, a temporary smoothing term and the number of steps were then changed until it worked better, before the full test was run. The first full run stopped on an error while saving, and was repeated unchanged. The pass rules were not touched. In the three-moment test, six starts each in three and four dimensions agreed within 0.1% on the cost $2^E$. Everything can be reproduced with [`tests.py`](tests.py) (about two minutes) and [`check.py`](check.py) (about one).

## References {.unnumbered}

::: {#refs-list}
1. Page, D. N., & Wootters, W. K. (1983). Evolution without evolution: Dynamics described by stationary observables. *Physical Review D*, 27, 2885–2892.
2. Mandelstam, L., & Tamm, I. (1945). The uncertainty relation between energy and time in non-relativistic quantum mechanics. *Journal of Physics (USSR)*, 9, 249–254.
3. Vidal, G., & Werner, R. F. (2002). Computable measure of entanglement. *Physical Review A*, 65, 032314. [arXiv:quant-ph/0102117](https://arxiv.org/abs/quant-ph/0102117)
4. Anandan, J., & Aharonov, Y. (1990). Geometry of quantum evolution. *Physical Review Letters*, 65, 1697–1700.
5. Margolus, N., & Levitin, L. B. (1998). The maximum speed of dynamical evolution. *Physica D*, 120, 188–195. [arXiv:quant-ph/9710043](https://arxiv.org/abs/quant-ph/9710043)
6. Boette, A., & Rossignoli, R. (2018). History states of systems and operators. *Physical Review A*, 98, 032108. [arXiv:1806.00956](https://arxiv.org/abs/1806.00956)
7. Cadoni, M., Sanna, A. P., & Tuveri, M. (2026). Quantum speed limit in thermal time and the price of resolvable records. [arXiv:2612.36988](https://arxiv.org/abs/2612.36988)
:::
