## Abstract {.unnumbered}

In a universe that stands still as a whole, time can exist for those inside if one part, a clock, is entangled with the rest. [What Time Costs](../what-time-costs/index.html) showed that a clock which waits can buy distinct moments with very little entanglement. This paper asks what the waiting costs in energy. The answer is a limit on three quantities at once: the entanglement $E$ between the system and everything else, the spread in energy $s$, and the time $T$ that the clock shows. To pass through two moments that can be told apart with certainty, when entanglement is scarce, they must satisfy

$$E\ln2\;\cdot\;s\;\cdot\;T\;\gtrsim\;2(2-\sqrt2)\,\hbar .$$

The exact form for any amount of entanglement is given, and one history reaches it. Here the whole universe obeys a single fixed law and the clock does all the driving itself, so $s$ is the clock's own spread in energy as well as the system's. For $k$ moments, when $k$ is large,

$$k\;\lesssim\;\frac12\left(\frac{E\ln2\;s\,T}{\hbar}\right)^{2/3},$$

and an explicit history comes within 6% of this count. If instead the *largest* spread the system ever has is limited, a second pair of laws holds, with different powers. With no entanglement at all nothing ever becomes distinct. A lowest energy, which every real clock has, does not raise the price. But no such law exists for the clock's *average* energy: both it and the entanglement can be made as small as we like. The laws are proven in a model with an idealised clock. A small experiment that could show a clock waiting is worked out, and it needs a very clean laboratory. Of seventeen tests with rules fixed in advance, ten passed and seven failed as written, and none contradicts the proofs. We found no earlier statement of these laws.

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

## The clock's own bill

So far the driving was free. Something had to start and stop the system, and the largest spread $\Delta E$ took no account of it. Now let the whole universe obey one fixed law, with nothing outside it. The still state satisfies $H|\Psi\rangle=0$ with

$$H=H_C+V$$

$$V=\int|t\rangle\langle t|\otimes H_S(t)\,dt .$$

$H_C=-i\hbar\,\partial_t$ moves the clock on, and $V$ lets the clock's reading decide what is done to the system [@9]. Then $H_C|\Psi\rangle=-V|\Psi\rangle$, so the clock's spread in energy equals the spread in $V$. **Whatever the system uses, the clock must hold.** Call this common spread $s$. Its square is at least the average of $\Delta E(t)^2$ over the history. Resting costs the clock nothing. Write $y=sT/\hbar$.

**Theorem 3.** *If the system passes through two states an angle $\theta$ apart, then for every $c\ge0$*

$$2^E\ge1+2\sqrt{e(1-e)},$$

$$e=\frac{4I_c^2}{y^2}-c$$

$$I_c=\int_0^{\theta/2}\!\!\sqrt{\sin^2\!a+c}\;da,$$

*whenever $0\le e\le\frac12$. With the best choice of $c$ this is exact: some history reaches it.*

*Proof.* As in Theorem 1, let $\alpha(t)$ be the angle to the main eigenvector of $\bar\rho$, so $1-\lambda$ is the average of $\sin^2\alpha$. Let $v(t)$ be the rate of turning, so $T\int v^2dt\le y^2$. By the Cauchy–Schwarz inequality,

$$(1-\lambda+c)\,y^2\;\ge\;\Big(\int\!\sqrt{\sin^2\!\alpha+c}\;v\,dt\Big)^2\ge\;4I_c^2 .$$

The last step is Step 1 of Theorem 1 with $\sqrt{\sin^2\!a+c}$ in place of $\sin^2\!a$. All it needs is a function that increases with $a$. Step 2 of Theorem 1 then finishes the proof. Equality holds for the shortest path, with the middle state as the eigenvector and with $v$ proportional to $\sqrt{\sin^2\!\alpha+c}$. As $c$ goes from large to small, this covers every $y$ from $\theta$ upwards. $\blacksquare$

For large $y$ the best $c$ is almost zero. Then $\sqrt e=4\sin^2(\theta/4)/y$, which for distinct moments is $(2-\sqrt2)/y$, and

$$E\ln2\;\cdot\;s\,T\;\approx\;2(2-\sqrt2)\,\hbar\approx1.17\,\hbar .$$

At the other end, large $c$ gives back the Mandelstam–Tamm limit $y\ge\theta$.

A universe that is still at every reading, with no first or last one, must also bring the system back to where it began. It then makes the trip twice, and $I_c$ is doubled. The constant becomes $2.34\,\hbar$.

::: {.fig data-fig="drive" data-cap="**Figure 3. How the cheapest history spends its energy.** Exact. Above, where the system is, from the first moment to the second. Below, the energy spread in use, which the clock must supply. The system creeps while it is near the middle and hurries at the ends, so almost all the energy goes into reaching the two moments."}
:::

**Theorem 4.** *Let the system pass through $k$ moments, every one distinct from every other. Let $Q_k$ be the least value of*

$$\Big(\sum_{i=1}^kc_i^{2/3}\Big)^{3/2}\qquad\text{with}\quad\sum_i\cos^2\beta_i=1,$$

$$c_i=w_i\sin\beta_i\big(\cos(\max(\beta_i-\tfrac\pi4,0))-\cos\beta_i\big).$$

*Then Theorem 2 holds with $D=Q_k^2/y^2$.*

*Proof.* Keep Step 1 of Theorem 2, which gives $r\ge\sum\sqrt{q_i}$. Let $S_i=\int_{W_i}v^2dt$. Within the window of $m_i$ the overlap is at least $\sin\beta_i\sin(\beta_i-s')$ after turning by $s'$, so by Cauchy–Schwarz $T\,q_iS_i\ge c_i^2$. The windows share one supply, $T\sum S_i\le y^2$. By Hölder's inequality $\sum c_i^{2/3}\le\big(\sum c_i/\sqrt{S_i}\big)^{2/3}\big(\sum S_i\big)^{1/3}$, so $r\ge Q_k/y$. Step 3 is unchanged. $\blacksquare$

For small entanglement this says $E\ln2\cdot sT/\hbar\ge2Q_k$. For large $k$ the floor approaches $2\sqrt2\,k^{3/2}$, while the chain at steady speed costs $3.05\,k^{3/2}$.

| Distinct moments | Proven floor for $E\ln2\cdot sT/\hbar$ | Best history found |
|:--|:--|:--|
| 2 | 1.17 | 1.17 |
| 3 | 3.81 | 4.39 |
| 4 | 8.70 | 9.77 |
| 5 | 15.1 | 16.8 |
| 6 | 22.5 | 25.1 |

## Clocks with a lowest energy

The clock so far could hold any energy, positive or negative. Every real clock has a lowest energy. Two questions follow. Does that raise the price? And could the price be stated in the clock's *average* energy above its lowest, which is what one would call its energy in daily life?

With a lowest energy, the readings of the clock can no longer all be perfectly distinct. We keep the usual meaning of a reading, $|t\rangle=\sum_n e^{-iE_nt/\hbar}|n\rangle$ up to a constant, and call two moments distinct when the states of the *system* found at those two readings are perfectly distinct.

**The spread law survives.** Theorems 3 and 4 use only how $\psi(t)$ changes with the reading and never ask the sign of the energy. So they hold for a clock with a lowest energy, if all readings are equally likely. The price is no higher either. Take the best closed history, smooth it slightly, and drop its negligible high frequencies. Then raise all its energies by the same amount until none is below the lowest. The spread, the entanglement and the moments are unchanged. So the floor of $2.34\,\hbar$ for a closed loop can still be approached as closely as we like, by a clock that sits well above its lowest energy.

**The average obeys no such law.**

**Theorem 5.** *Let $m$ be the clock's average energy above its lowest. There are still universes with equally likely readings and two perfectly distinct moments in which both $E$ and $mT/\hbar$ are as small as we like.*

*Proof.* Put the clock on a ring, let $z=e^{-2\pi it/T}$, and for $r<1$ let

$$f(z)=\frac{\log(1-rz)}{\log(1-r)}$$

$$b(t)=N\,[f(z)-f(-z)] .$$

Only energies at or above the lowest appear in $b$. It has two opposite peaks, at $t=0$ and $t=T/2$. Choose $N$ so that $|b|^2=\frac12$ there. Let $a(t)$ be the function with $|a|^2=1-|b|^2$ that also has no energies below the lowest. One exists, since $|a|^2\ge\frac12$. Because $b$ changes sign after half a turn and $|b|$ does not, $a$ is the same at the two peaks, so the states $(a,b)$ there are perfectly distinct.

Write $\Lambda=\log\frac1{1-r}$. The coefficients of $f$ are $r^n/n\Lambda$. The weight of $b$ is therefore of order $1/\Lambda^2$, and so $E$ is at most of order $1/\Lambda$. The average energy of $b$ is of order $\sum_n n\,(r^n/n\Lambda)^2\approx1/\Lambda$. That of $a$ is at most a fixed multiple of it, by Carleson's formula [@11], because $\log|a|$ is a smooth function of $|b|$. As $r\to1$, all of these vanish. $\blacksquare$

| Width of the peaks | Entanglement | $mT/\hbar$ | Spread, $sT/\hbar$ |
|:--|:--|:--|:--|
| 1 in 256 | 0.57 units | 1.04 | 14 |
| 1 in 4,096 | 0.43 units | 0.77 | 39 |
| 1 in 65,536 | 0.34 units | 0.60 | 123 |
| 1 in 1,048,576 | 0.28 units | 0.50 | 404 |

For a system with a fixed energy operator, a distinct state needs $mT/\hbar\ge\pi/2$, the Margolus–Levitin limit [@5]. Here $mT/\hbar$ is already less than a third of that. It was known that this limit fails when the energy operator changes with time [@12]. What is added is that entanglement can vanish along with the average energy, for a clock that has a lowest energy and runs evenly. The spread pays: it grows without limit, as Theorem 3 demands. **What time costs in energy is spread, not average.**

::: {.fig data-fig="spike" data-cap="**Figure 4. Cheap on average.** Exact shapes, with computed values. The curve shows how far the system is from its usual state during one turn of the clock. As the two visits get sharper, the entanglement and the average energy both fall, while the spread in energy soars."}
:::

**When some readings are rare.** A real clock need not show all readings equally often. Let $p$ be the chance per unit time of finding a given reading, at the rarer of the two moments.

**Theorem 6.** *For any clock, whatever its energies, if the chance of a reading dies away at both ends of time, then $2^E\ge1+2\sqrt{e(1-e)}$ with $e=(\hbar p/2s)^2$, whenever $e\le\frac12$.*

*Proof.* Shift all energies so that their mean is zero. Let $b(t)$ be the part of $\psi(t)$ perpendicular to the main eigenvector. Then $1-\lambda=\int|b|^2dt$ and $s^2\ge\hbar^2\int|\dot b|^2dt$. By Cauchy–Schwarz, $\sqrt{1-\lambda}\;s/\hbar\ge\int|b||\dot b|\,dt$. This is at least the greatest value of $|b|^2$, since $|b|^2$ rises from zero and falls back. The angles of two distinct moments to the eigenvector add up to at least $\pi/2$, so at one of them $|b|^2\ge p/2$. Step 2 of Theorem 1 finishes the proof. $\blacksquare$

When entanglement is scarce this reads $E\ln2\cdot s\ge\hbar p$. A moment that is seldom read can be cheap. This bound is safe but probably not the best possible: among 3,361 random histories the closest was more than three times above it.

## A test someone could run

Waiting is what makes moments cheap, so the thing to look for is a clock that waits. There is a sharp sign of it. [What Time Costs](../what-time-costs/index.html) proved that a steady clock obeys $A\le2^E$, where $A$ is twice the chance of telling two moments apart and $E$ is the clock's entanglement with everything else. So a result with

$$W=A-2^E>0$$

rules out every steady clock, whatever else is going on.

The smallest setup is a clock with three equally spaced levels, $n=-1,0,1$, and one qubit. Prepare the state $\sum_n|n\rangle\otimes c_n$ with

$$c_0=\big(\sqrt{1-2q},\,0\big)$$

$$c_{\pm1}=\sqrt{\tfrac q2}\,\big(\pm1,\,1\big).$$

All readings are equally likely for any $q$ up to $\frac14$. Compare the readings half a turn apart. A direct calculation gives

$$A=1+4\sqrt{q(\tfrac12-q)},$$

$$2^E=1+2\sqrt{q(1-q)}.$$

At $q=\frac14$ the two moments are perfectly distinct and $W=0.134$. The strongest signal is at $q=0.129$, where they are slightly blurred and $W=0.205$.

**What to measure.** Read the clock in the basis of the two readings and guess which one it was from the qubit. That gives $A$. In separate runs, read the clock's levels in any fixed basis and add up the square roots of the frequencies. The square of that sum is never below $2^E$, apart from counting errors. So a poor choice of basis can hide the effect but cannot fake it.

**What it takes.** The signal is fragile. If the state is mixed with a fraction $1-v$ of pure noise, $W$ stays positive only for $v$ above $0.984$, which is a state fidelity of about 98.7%. Noise is entanglement with the surroundings, and this test counts all of it.

| Purity $v$ | Best signal $W$ |
|:--|:--|
| 1 | 0.205 |
| 0.995 | 0.093 |
| 0.99 | 0.044 |
| 0.985 | 0.004 |
| 0.98 | none |

At $v=0.995$, a simulation with 30,000 useful runs gives $W=0.094\pm0.013$, counting errors only. For comparison, a two-qutrit gate reported in 2022 reached a fidelity of 97.3% [@13]. The test is therefore demanding, and close to what laboratories have done. The photon experiment of 2014 [@14] showed time from entanglement with a clock that does not wait, so it could not see this.

A result of $W>0$ would confirm a prediction of standard quantum theory for a universe whose clock waits. It would not show that our universe is of this kind.

::: {.fig data-fig="lab" data-cap="**Figure 5. How clean must it be?** Exact. The upper bar is how well the two moments can be told apart. The lower bar is what a steady clock could manage with the same entanglement. The test succeeds when the upper bar is longer."}
:::

## What it means

**A clock that drives pays exactly what it delivers.** There is no extra charge for control in this model. The clock's spread in energy matches what the system uses, no more and no less. The two pairs of laws answer different questions. Theorems 1 and 2 apply when the system can only ever be driven so hard. Theorems 3 and 4 apply when short bursts are allowed and the whole bill is what counts.

**A second moment costs three things.** For small entanglement, and a limit on the largest spread, the law for two moments takes a simple form,

$$(E\ln 2)^2\;\Delta E\;T\;\gtrsim\;(\pi-2)\,\hbar .$$

The familiar limit on energy and time says that a distinct moment needs $\Delta E\,T\ge\frac\pi2\hbar$. That is one end of the scale. The other two factors can be traded beyond it. To halve the entanglement, the product of energy spread and time must grow fourfold.

| $\Delta E\,T/\hbar$ | Least entanglement for two distinct moments |
|:--|:--|
| $\pi/2$, the least possible | 0.82 units |
| 5 | 0.55 units |
| 40 | 0.22 units |
| 300 | 0.09 units |
| $1.5\times10^{15}$: one electronvolt for one second | 0.00000004 units |

**Counting moments.** With a limit on the largest spread, the price of many moments grows as $k^2$, so the number that can be had grows in step with the entanglement and with the square root of energy spread times time. One unit of entanglement, one electronvolt of spread and one second allow at most about 24 million distinct moments. A steady clock with one unit allows only two. The difference is what waiting buys.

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

**Round three, the clock's own bill. Two passed and two failed as written.**

| Test | Result | What happened |
|:---|:---|:----------|
| **Two moments:** does a search stay within 1% below and 3% above Theorem 3, in all 10 cases? | **Passed** | Always above it, and never by more than 0.3%. |
| **Many moments:** does a search ever find a price below Theorem 4? | **Passed** | Never. |
| **Tightness:** for three to six moments, is the best history found within 10% of Theorem 4? | **Failed** | It is 12% to 15% above. |
| **One fixed law:** on a clock with 256 readings, does a fixed $H$ hold the best closed history still, to one part in a million? | **Failed** | It was off by 8%. |

The third says that Theorem 4 is not the whole story for a few moments. All four starts of the search agreed, so the true price is probably the higher one.

The fourth failed because of the finite clock. The best history turns back sharply at each moment, and a clock with few readings cannot follow a sharp turn. Checked afterwards, the error shrinks in step with the number of readings, down to 0.08% at 16,384. A history with smooth turns is held still by one fixed law to one part in $10^{14}$ with 256 readings. Clock and system then have equal spreads.

**Round four, clocks with a lowest energy. All three passed.**

| Test | Result | What happened |
|:---|:---|:----------|
| **No surcharge:** do raised histories come within 3% of the closed-loop law, and never go below it? | **Passed** | Within 1.2%, and closer the less they are smoothed. |
| **Average energy:** in the family of Theorem 5, do entanglement and average energy both fall at every step, ending well below the old limits? | **Passed** | Both fall. At the end $mT/\hbar=0.50$ and the product with entanglement is $0.097$. |
| **How fast:** does that product fall as $1/\Lambda^2$, within 15% in the power? | **Passed** | Only just. The measured power is 1.70, and the fall is still steepening. |

**Round five, the laboratory test. Two passed and two failed as written.**

| Test | Result | What happened |
|:---|:---|:----------|
| **Best state:** is the state with $q=\frac14$, found by hand, the best with three levels? | **Failed** | Slightly blurred moments do better, 0.205 against 0.134. |
| **Robust:** does some state with up to five levels survive 5% noise? | **Failed** | None found. The best survives 1.6%, and more levels did not help. |
| **Law:** does every state found obey Theorem 3? | **Passed** | All of them, with room to spare. |
| **No false alarms:** do 20,000 random steady clocks, with random noise, ever give $W>0$? | **Passed** | Never. |

::: {.fig data-fig="price" data-cap="**Figure 6. The price of two moments.** The line is Theorem 1. Blue dots are the best histories found by a search that was not told the answer, in 2, 3 and 4 dimensions. The shaded region is ruled out."}
:::

## What is new and what is not

The ingredients are known. The limit on speed is due to Mandelstam and Tamm [@2], and its geometric form to Anandan and Aharonov [@4]. Margolus and Levitin found a companion limit that uses the average energy [@5].

The closest earlier result is by Boette and Rossignoli [@6]. For a system with a fixed energy operator and equally spaced readings, they found the least entanglement between system and time for given first and last states. It is reached by steady motion along the shortest path, and they connect that path to the Mandelstam–Tamm limit. Their measure is a different one, the quadratic entropy. Here the motion may be driven, so it can stop and wait, and that is what brings the time and the energy into the price. A recent paper by Cadoni, Sanna and Tuveri [@7] finds the energy spread needed for a distinguishable record within a given thermal time. We could read only its summary, which does not mention entanglement.

Miyadera studied a clock that controls another system through one fixed law, as here, and related the clock's spread in energy to how quickly it can act [@9]. That paper notes that clock and system become entangled, but puts no number on it. Lautenbacher and colleagues bound how fast such a clock degrades [@10].

Limits on how many distinct states a system can pass through in a given time, for a given energy, are also known [@5]. They do not involve entanglement. Step 1 of the second proof is a cousin of Montanaro's bound on telling pure states apart [@8].

We found no earlier statement of these three-way laws in several searches. The proofs are short, so they may exist under another name.

## Limits

- **It is a model.** The clock is ideal, runs evenly, and is not disturbed by the system. Nothing here shows that our universe is a still state of this kind.
- **It follows from standard quantum theory.** An experiment could check it, but success would not single out the inner simulation as a whole.
- **The clock is still idealised.** It may have a lowest energy, but nothing disturbs it, and it reaches the best price only when it sits well above that lowest energy. The least price for a clock near its lowest energy is not known here.
- **The laws for three or more moments are not quite exact.** The true price is a little above the floor. For very many moments it is at most 16% above in Theorem 2 and 8% above in Theorem 4.
- **It has not been peer reviewed.**

## Conclusion

In a still universe, moments are not free. Entanglement, energy spread and elapsed time are tied together, and for two moments the law is exact. When entanglement is scarce, the product of all three has a floor of about $1.17\,\hbar$. A clock that does its own driving pays just what it delivers. Entanglement can be made as small as we like if there is enough energy or time, but it can never reach zero. The same law holds for clocks with a lowest energy, but only for the spread in energy. The average can be as small as we like. A three-level clock and one qubit are enough to see waiting at work, if the state can be made about 99% pure.

## Methods {.unnumbered}

Paths were made of 48 straight arcs, with rests allowed at every joint, and improved by gradient descent from four random starts per case. The search was not given the resting path. Its first version got stuck far above the bound in trial runs. The starting paths, a temporary smoothing term and the number of steps were then changed until it worked better, before the full test was run. The first full run stopped on an error while saving, and was repeated unchanged. The pass rules were not touched. In the three-moment test, six starts each in three and four dimensions agreed within 0.1% on the cost $2^E$. Everything can be reproduced with [`tests.py`](tests.py) (about two minutes) and [`check.py`](check.py) (about one) for two moments, and with [`many.py`](many.py) and [`many_check.py`](many_check.py) (under a minute each) for more. The search for three to six moments treats the limit of long times, where the price depends only on the moving part of the path. Theorems 3 and 4 are tested by [`clock.py`](clock.py) (about a minute and a half) and checked by a second route in [`clock_check.py`](clock_check.py). Theorems 5 and 6 are covered by [`ground.py`](ground.py) and [`ground_check.py`](ground_check.py), under half a minute each, and the laboratory test by [`lab.py`](lab.py) and [`lab_check.py`](lab_check.py). The test of one fixed law was meant to run at $y=12$. A limit on the range of $c$ in the script stopped it at about $7.8$, which does not affect why it failed.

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
9. Miyadera, T. (2011). Time-energy uncertainty relation for a quantum clock as a control device. [arXiv:1108.3518](https://arxiv.org/abs/1108.3518)
10. Lautenbacher, L., Spaventa, G., Cilluffo, D., Huelga, S. F., & Plenio, M. B. (2024). Physically constrained quantum clock-driven dynamics. [arXiv:2409.02857](https://arxiv.org/abs/2409.02857)
11. Carleson, L. (1960). A representation formula for the Dirichlet integral. *Mathematische Zeitschrift*, 73, 190–196.
12. Hörnedal, N., & Sönnerborn, O. (2023). Closed systems refuting quantum-speed-limit hypotheses. *Physical Review A*, 108, 052421. [arXiv:2303.09423](https://arxiv.org/abs/2303.09423)
13. Goss, N., et al. (2022). High-fidelity qutrit entangling gates for superconducting circuits. *Nature Communications*, 13, 7481. [arXiv:2206.07216](https://arxiv.org/abs/2206.07216)
14. Moreva, E., et al. (2014). Time from quantum entanglement: An experimental illustration. *Physical Review A*, 89, 052122. [arXiv:1310.4691](https://arxiv.org/abs/1310.4691)
:::
