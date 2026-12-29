## Abstract {.unnumbered}

[An Observer's Time](../an-observers-time/index.html) asked how many moments one observer in a closed universe can tell apart. Here there are several observers. Can each of them tell the time? Do they need each other? In the same simple model, a group that holds a share $d_G$ of the records, with $d_R$ held by everyone else, can tell apart

$$A\;\to\;\Big(1+\sqrt{d_G/d_R}\Big)^2$$

moments. With much less than half of the total entanglement that is 1, which means no time at all. With more than half, it grows very fast. Two equal observers can each tell apart only about four moments, however large they are. If they talk, the number can grow to about the size of one observer's record, and it can never pass four times that size. With one joint measurement it is the square of that size. Records can also be shared, as most real ones are. Then the shared part drops out of the count. Someone who holds one copy of a record while another copy is out of reach can tell apart at most $2\ln M+2$ of $M$ moments, however rich the record is. If every holder takes part, talking brings the full count back. So in this model time belongs to the whole group and not to any one member. The proofs are short. They rest on a toy model, not on an accepted theory of quantum gravity. Of eleven tests with rules fixed in advance, nine passed and two failed as written. The step at one half follows from known results about random states. We found no earlier statement of the counts, or of what they say about time.

## The question

[The Inner Simulation](../../paper.html) proposes that each of us lives in a version of reality of our own, and that these versions agree. Both halves can be tested in a model.

Recent work suggests that a closed universe has only one state unless an observer is included [@1; @2]. [An Observer's Time](../an-observers-time/index.html) counted the moments that a single observer can then tell apart. The answer was $2^E$, where $E$ is the entanglement between the observer's record and its surroundings. That paper had one observer, with everything else treated as matter. Our world has many.

> **If several observers share one closed universe, does each of them have time, or only all of them together?**

## The model

As before, we use the simplest model of Harlow, Usatyuk and Zhao [@1]. Every record of every observer is copied into the surroundings. The rules of gravity are replaced by one large random matrix.

Now split the observers into a group $G$ and the rest $R$. The group's record reads $i$ with weight $p_i$. The rest's record reads $j$ with weight $q_j$. We take the two records to be independent. A moment $m$ of the universe becomes

$$x_m=\sum_{i,j}\sqrt{p_iq_j}\;w_{ijm}\,|i\rangle|j\rangle ,$$

where the numbers $w_{ijm}$ are real, independent and random, with average square 1. The group may measure only its own side.

A history has $M$ moments, all equally likely. $A$ is $M$ times the group's best chance of naming the right one. If $A=1$, all moments look the same to it. As before, $2^{E(G)}=(\sum_i\sqrt{p_i})^2$, which is $d_G$ when the group's $d_G$ records are equally likely.

::: {.fig data-fig="share" data-cap="**Figure 1. The turn at one half.** Ten units of record are shared between a group (gold) and everyone else (blue). The curve is the law of Section 3. The black bars are computed for five equal observers of two units each, in groups of one to four. The true value lies inside each bar."}
:::

## What a group can tell

**Theorem 1.** *Let the records be equally likely, $d_G$ for the group and $d_R$ for the rest. As both grow, for a history much longer than $d_G$ but not exponentially long in $d_G$ or $d_R$,*

$$\frac{A}{\big(1+\sqrt{d_G/d_R}\big)^2}\to1 .$$

*Proof.* Let $\rho_m$ be the group's part of $x_m$, scaled to total weight one, and let $\lambda_m$ be its largest eigenvalue.

*Not more.* Every $\rho_m$ is at most $\lambda_m$ times the identity. Whatever measurement $\{\Pi_m\}$ is used,

$$\sum_m\operatorname{Tr}\Pi_m\rho_m\le\max_m\lambda_m\sum_m\operatorname{Tr}\Pi_m=d_G\max_m\lambda_m .$$

The matrix of numbers $w_{ijm}$ for one moment has $d_G$ rows and $d_R$ columns. Its largest singular value is at most $\sqrt{d_G}+\sqrt{d_R}+t$, except with probability $e^{-t^2/2}$ [@3]. Its total weight is close to $d_Gd_R$. So for all moments at once $d_G\lambda_m$ is at most $(1+\sqrt{d_G/d_R})^2$, up to a part that vanishes, as long as the number of moments is not exponentially large.

*Not less.* Let $u_m$ be the top eigenvector of $\rho_m$. These directions are independent and point anywhere with equal chance. When $M$ is much larger than $d_G$, the sum of $\frac{d_G}M|u_m\rangle\langle u_m|$ is close to the identity, so after shrinking it slightly it is part of a valid measurement. That measurement gives $A$ close to $d_G$ times the average of $\lambda_m$. The largest singular value reaches $\sqrt{d_G}+\sqrt{d_R}$ in the limit, so the two sides meet. $\blacksquare$

Three cases say most of it.

- **A small minority:** $A\to1$. The group can tell nothing.
- **Exactly half:** $A\to4$. This does not depend on how large the records are.
- **A large majority:** $A\to d_G/d_R$. What the rest holds is taken away from the count.

**Theorem 2 (uneven records).** *Keep the rest $R$ fixed and let the group's record grow so that no single weight in it matters. For a long but not exponentially long history,*

$$A\;\to\;2^{E(G)}\max_jq_j=2^{\,E(G)-S_{\min}(R)} .$$

Here $S_{\min}(R)=-\log_2\max_jq_j$ is the min-entropy of the records held by the rest.

*Proof.* Write $x_m=\sum_j\sqrt{q_j}\,|x_{jm}\rangle|j\rangle$. The group sees the mixture of the states $x_{jm}$ with weights $q_j$.

*Not less.* The group may act as if it always had the most likely $j$. That state alone is worth $2^{E(G)}$ by the theorem of the earlier paper, and it is there with weight $\max_jq_j$.

*Not more.* Let $S=\sum_i\sqrt{p_i}$ and let $K$ be diagonal with entries $S\sqrt{p_i}$, so $\operatorname{Tr}K=2^{E(G)}$. The eigenvalues of $K^{-1/2}\rho_mK^{-1/2}$ are those of the $d_R\times d_R$ matrix with entries

$$\sqrt{q_jq_k}\;\sum_i\frac{\sqrt{p_i}}S\,w_{ijm}w_{ikm},$$

up to the scaling of $\rho_m$. The sum tends to 1 for $j=k$ and to 0 otherwise. So the largest eigenvalue tends to $\max_jq_j$, for all moments at once, and $\rho_m\le(1+\delta)\max_jq_j\,K$ with $\delta\to0$. Summing over the measurement as before gives the claim. $\blacksquare$

**Theorem 3 (a minority sees nothing, for any records).** *For any weights and any number of moments, the group's chance $P$ of naming the right one obeys, on average,*

$$P\le\frac1M+\frac1{\sqrt2}\Big(2^{\frac12[S_{2/3}(G)-S_2(R)]}+2^{-\frac12[S_2(G)+S_2(R)]}\Big).$$

*Proof.* Let $\rho_0$ be diagonal with entries $p_i$. It does not depend on $m$, so using it in place of $\rho_m$ gives a chance of exactly $1/M$. The chance therefore exceeds $1/M$ by at most half the average size $\|\rho_m-\rho_0\|_1$. Before scaling, the entries of $X=\rho_m-\rho_0$ have average square at most $2p_ip_k\,2^{-S_2(R)}$. For any weights $\sigma_i$ that add up to one, the Cauchy–Schwarz inequality gives $\|X\|_1^2\le\sum_{ik}X_{ik}^2/\sqrt{\sigma_i\sigma_k}$. The best choice is $\sigma_i\propto p_i^{2/3}$, which gives the first term. The second term pays for the scaling, since the total weight differs from one by $\sqrt2\,2^{-\frac12[S_2(G)+S_2(R)]}$ on average or less. $\blacksquare$

The Rényi entropies $S_{2/3}$ and $S_2$ are both ordinary measures of how much is recorded. In short, a group whose records are outweighed by the others' is left with guessing.

## What talking can do

Suppose $G$ and $R$ each measure their own side, as often as they like, and send each other ordinary messages.

**Theorem 4.** *With any local measurements and any messages, for equally likely records and a history that is not exponentially long,*

$$A\;\le\;\big(\sqrt{d_G}+\sqrt{d_R}\big)^2$$

*in the limit of large records.*

*Proof.* Any such procedure ends in a measurement built from products $|\alpha\rangle|\beta\rangle$ [@4]. No product overlaps $x_m$ by more than its largest squared singular value, which tends to $(\sqrt{d_G}+\sqrt{d_R})^2/(d_Gd_R)$ as in Theorem 1. The whole measurement has trace $d_Gd_R$. Multiply the two. $\blacksquare$

For two equal observers with $d$ records each:

| What they do | Moments they can tell apart |
|:---|:----------|
| Each alone | about $4$ |
| Talk | up to $4d$ at most, and at least about $d$ with one simple message |
| Measure together | about $d^2$ |

The simple message is this. One observer reads its record and says what it found. The other then has a state of its own that depends on the moment, and guesses from that. We do not know the best that talking can do between $d$ and $4d$.

::: {.fig data-fig="talk" data-cap="**Figure 2. Alone, talking, together.** Computed for two equal observers with 16 records each and a history of 4,096 moments."}
:::

## Shared records

So far no two observers hold the same fact. Real records are not like that. Light, air and memory make many copies of one event. Now let an entry $c$, with weight $r_c$, be held both by the group and by someone outside it:

$$x_m=\sum_{c,i,j}\sqrt{r_cp_iq_j}\;w_{cijm}\,|c,i\rangle|c,j\rangle .$$

**Theorem 5 (what is shared drops out).** *Let no single shared weight $r_c$ matter. What the group can tell alone is then the same as if the shared part of the record did not exist. If the whole record is shared, the group can tell apart*

$$A\;\to\;g(M)\le2\ln M+2$$

*moments, where $g(M)$ is the average of the largest of $M$ squared normal numbers.*

*Proof.* The outside copy marks every $c$, so the group sees no interference between different values of $c$. Its state $\rho_m$ falls apart into separate blocks. The best measurement can then be chosen block by block, and the counts add up. Block $c$ is a fresh copy of the case with no shared part, multiplied by $r_c$. The weights $r_c$ add up to one. The total weight of $x_m$ is close to one when no $r_c$ matters. If nothing is private, block $c$ is the single number $r_cw_{cm}^2$, and the best guess is the moment for which it is largest. The chance that a squared normal number exceeds $t$ is at most $e^{-t/2}$, which gives $2\ln M+2$. $\blacksquare$

The size of the record does not appear. A diary and a planet's worth of diaries give the same count. With two moments, the best guess is right 82% of the time. With a million, the group can tell apart about 25. With every Planck time since the Big Bang, about $8\times10^{60}$ of them, it is about 276.

Two people who each hold a copy of the same record always read the same entry, so they always make the same guess. They agree perfectly, and they are nearly always wrong.

**Theorem 6 (everyone together, by talking).** *If a record is shared by any number of holders and all of them take part, local measurements and messages give the full joint count.*

*Proof.* Let every holder but one measure in the Fourier basis, whose vectors spread evenly over all $c$. Each result $k$ is equally likely and only multiplies the part $c$ of the state by a known phase $e^{-2\pi ikc/d}$. The holders say their results. The last one undoes the phases and is left with $\sum_c\sqrt{r_c}\,w_{cm}|c\rangle$, which is the state of a single unshared record. $\blacksquare$

This recovery is a known effect. Phases that leak into the surroundings can be restored from a suitable measurement there [@9]. What counts here is that *every* copy is needed. One holder who stays away is enough to undo it.

**Theorem 7 (a faint copy).** *Let one outside copy be faint, so that its states for any two entries overlap by $s$. With $0\le s\le1$ and $E$ the entanglement of the record, for a long history,*

$$\max\big(s\,2^E,\;g(M)\big)\;\le\;A\;\le\;s\,2^E+(1-s)\,g(M).$$

*Proof.* The group's state is $s$ times the state with no outside copy plus $1-s$ times the state with a perfect one. The best chance of a mixture is at most the mixture of the best chances, which gives the right side. Using the measurement that is best for the first part gives $s\,2^E$. Reading the entry gives $g(M)$, since a copy of any strength leaves the odds of each entry unchanged. $\blacksquare$

Several faint copies multiply their overlaps. So each one lowers the count from $2^E$ to $2^{E-\log_2(1/s)}$, which costs $\log_2(1/s)$ units of entanglement. A speck of light whose states for two entries overlap by one half costs exactly one unit. That goes on until only $g(M)$ is left.

::: {.fig data-fig="leak" data-cap="**Figure 3. Time leaks away.** A record of 20 units and a history of a billion moments. Each escaping copy has overlap one half. The curve is $s\,2^E$ until it meets the floor $g(M)\approx38$. The true value is never more than twice the curve."}
:::

## What it means

**Time is shared, in this model.** One observer in a universe otherwise made of matter has a time of its own. Put a second, larger observer beside it, whose records it cannot read, and that time is gone. It has not been destroyed. It is held by the two of them together.

**This corrects a reading of the earlier paper.** *An Observer's Time* said that time belongs to the observer. That holds when there is one. With several, time belongs to the group that holds the majority of the records, counting only what nobody else has a copy of.

**What it says about the theory.** The model does not support a fully private world for each of us. An observer cut off from all other records would have no time, unless it held most of them and no copies were out of its reach. It does support the other half of the idea, that a common reality comes from comparing records. Here comparing is what makes time readable at all.

**A mistake in the first version.** The first version of this paper said that we would not notice any of this, because everyday records are public and reading one puts it on your side. Theorem 5 shows that this is wrong. Reading a public record gives you a copy. Others still hold theirs, so the record counts for almost nothing.

**Why we do notice time.** In this model every entry of the record has the same odds in every moment. Only the hidden pattern of the numbers $w$ changes. Real records are not like that. They have dates in them. If each moment writes its own entry, anyone with a copy can read the date, all copies agree, and no entanglement has to be kept together. So there are two kinds of time here. One is written down, public and easy to share. The other lies only in the pattern as a whole, and it is lost as soon as one copy goes missing. The theorems are about the second kind.

## Tests

The rules for each round were committed to the repository before its first run. Every count is bracketed by a real measurement, which gives a low value, and a proven ceiling, which gives a high value.

**Round one. Four passed and one failed as written.**

| Test | Result | What happened |
|:---|:---|:----------|
| **The law:** both values within 10% for shares $d_G,d_R$ of 64 and 256, 128 and 128, 256 and 64? | **Passed** | 2.17 to 2.36 (law 2.25), 3.84 to 4.16 (law 4), and 8.59 to 9.23 (law 9). |
| **A minority with two moments:** is $A-1$ within 5% of $\frac{4\sqrt2}{3\pi}\sqrt{d_G/d_R}$? | **Passed** | 0.152 against 0.150. |
| **Uneven records:** both values within 10% of Theorem 2, for four pairs with $d_G=512$? | **Failed** | The measurements were within 3%. The ceilings were 8% to 18% too high. |
| **Talking:** does one message give three times what either has alone, and less than a quarter of the joint count? | **Passed** | 32 against at most 4.8 alone and 252 together. |
| **Five equal observers:** both values within 15% for groups of one to four? | **Passed** | The largest miss was 14.5%, for a group of two. |

The proof of Theorem 2 needs a large group, and the ceiling depends on the largest of many small fluctuations. So the miss should shrink with size. That was the second round.

**Round two. Both passed.**

| Test | Result | What happened |
|:---|:---|:----------|
| **Ceilings:** do they fall at each step $d_G=128$, 512, 2048, to below 10%? | **Passed** | From between 21% and 46%, to between 8% and 18%, to between 3% and 6%. |
| **Measurements:** at least 97% of the formula at 128 and 512? | **Passed** | 98.8% or more. |

At $d_G=2048$ the measurements reach only 94% of the formula. That is expected, because the history was then only four times longer than the record.

**Round three, on shared records. Three passed and one failed as written.**

| Test | Result | What happened |
|:---|:---|:----------|
| **Fully shared:** is the count within 5% of $g(M)$ for three kinds of record with 1,024 entries, and for smaller even ones? | **Failed** | Within 1.3% at 1,024 entries and 2.2% at 256. At 64 entries it was 7.7% too low, because there single entries still matter. |
| **Partly shared:** does a shared part of 16 entries change the values by less than 5%? | **Passed** | 0.1% for the low value and 3.7% for the high one. |
| **Talking:** do two holders of one record get the full joint count? | **Passed** | 63.0543 both ways. |
| **A faint copy:** do the counts respect Theorem 7 for $s=0.5$, $0.1$ and $0.02$? | **Passed** | 33.3, 11.5 and 11.3, all between the two bounds. |

## What is new and what is not

The model is due to Harlow, Usatyuk and Zhao [@1]. They also discuss two observers of different size, and argue that a large one may treat a small one as matter with only tiny errors.

The step at one half is not new as mathematics. Page showed that the smaller part of a random state carries almost no information about the whole [@5]. Blume-Kohout and Zurek showed that when an environment is in a random state, an observer learns almost nothing until about half of it is captured [@6]. The size of the largest singular value is also standard [@3].

That a copy in the surroundings destroys interference is the core of the theory of decoherence, and that many copies make a fact public is Zurek's quantum Darwinism [@6].

What this paper adds is the count of moments for each group, with the exact form of the step, the value four for two equal observers, the rule for uneven records, the ceiling on talking, the rules for shared records and faint copies, and the application to time in a closed universe. We found no earlier statement of these in several searches. Other recent papers treat more than one observer or clock in a closed universe [@7; @8], but as far as we could read them they do not count what each can tell. We could read some of them only in part.

## Limits

- **It is a toy model.** Gravity is replaced by a random matrix. No one knows whether our universe is closed, or whether the counting argument behind the model is right.
- **The records carry no dates.** Their odds are the same in every moment. Ordinary clocks and diaries work in another way, as Section 6 explains.
- **There is a rival rule.** Abdalla, Antonini, Iliesiu and Levine include the observer in a different way [@2]. [An Observer's Time](../an-observers-time/index.html) compares the two. Under the other rule the universe's own space counts as one more holder of records, and a very large one.
- **"Moment" has a narrow meaning:** a state that can be told apart from others. It says nothing about how time feels.
- **It has not been peer reviewed.**

## Conclusion

In a simple model of a closed universe, no observer has time alone unless it holds most of the records, with no copies elsewhere. Two equals can each tell about four moments apart, and together they can tell apart as many as they could ever need. The universe keeps its time in what its observers know together.

## Methods {.unnumbered}

The low value uses the measurement built from the top eigenvectors, made complete. The high value uses the smallest of 60 operators that lie above every state. "Linear" weights are proportional to the entry number and "thermal" weights fall exponentially. In the uneven tests the rest has 8 records. Each value comes from one random history of 4,096 or 8,192 moments, except the two-moment test, which averages 200. The second round first stopped for lack of memory before giving any result. Its largest case was then run in single precision, with the rules unchanged. Everything can be reproduced with [`tests.py`](tests.py) (about a minute), [`round_two.py`](round_two.py) (about seven minutes) and [`shared.py`](shared.py) (half a minute).

## References {.unnumbered}

::: {#refs-list}
1. Harlow, D., Usatyuk, M., & Zhao, Y. (2026). Quantum mechanics and observers for gravity in a closed universe. *Journal of High Energy Physics*, 02 (2026) 108. [arXiv:2501.02359](https://arxiv.org/abs/2501.02359)
2. Abdalla, A. I., Antonini, S., Iliesiu, L. V., & Levine, A. (2025). The gravitational path integral from an observer's point of view. *Journal of High Energy Physics*, 05 (2025) 059. [arXiv:2501.02632](https://arxiv.org/abs/2501.02632)
3. Davidson, K. R., & Szarek, S. J. (2001). Local operator theory, random matrices and Banach spaces. In *Handbook of the Geometry of Banach Spaces*, Vol. 1, 317–366. Elsevier.
4. Bennett, C. H., DiVincenzo, D. P., Fuchs, C. A., Mor, T., Rains, E., Shor, P. W., Smolin, J. A., & Wootters, W. K. (1999). Quantum nonlocality without entanglement. *Physical Review A*, 59, 1070–1091. [arXiv:quant-ph/9804053](https://arxiv.org/abs/quant-ph/9804053)
5. Page, D. N. (1993). Average entropy of a subsystem. *Physical Review Letters*, 71, 1291–1294. [arXiv:gr-qc/9305007](https://arxiv.org/abs/gr-qc/9305007)
6. Blume-Kohout, R., & Zurek, W. H. (2006). Quantum Darwinism: Entanglement, branches, and the emergent classicality of redundantly stored quantum information. *Physical Review A*, 73, 062310. [arXiv:quant-ph/0505031](https://arxiv.org/abs/quant-ph/0505031)
7. Wei, Z. (2025). Observers and timekeepers: From the Page-Wootters mechanism to the gravitational path integral. [arXiv:2506.21489](https://arxiv.org/abs/2506.21489)
8. Higginbotham, K. (2025). Helping observers in closed universes reach their full potential. [arXiv:2512.17993](https://arxiv.org/abs/2512.17993)
9. Gregoratti, M., & Werner, R. F. (2003). Quantum lost and found. *Journal of Modern Optics*, 50, 915–933. [arXiv:quant-ph/0209025](https://arxiv.org/abs/quant-ph/0209025)
:::
