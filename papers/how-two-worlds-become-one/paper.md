## Abstract {.unnumbered}

Two readers each have a private record of events and of which could have caused which. Some events, $s$ of them, are in both records. The readers have never compared their private events directly. Do the two records describe one world? We take events scattered evenly in flat spacetime with $d$ dimensions of space, and ask how much is left open about the relation between a private event of one reader and a private event of the other. If only the order is known, we prove that the open part is at most

$$h(s)\le(d+1)\,\frac{\log_2s}{s}$$

bits for large $s$, and that it cannot fall faster than $1/s$ in total. If the places of the shared events are known as well, the chance that two worlds fit all the records and still disagree about such a pair is of order $1/s$, in every dimension. In one dimension of space it is $2/s$. So private worlds merge quickly, and at the same rate in any number of dimensions, but they never merge completely. The results rest on proof. Of six tests with rules fixed in advance, two passed and four failed as written. None went against the proofs, and one of them showed that a formula we had claimed for order alone holds only when places are known. That a prediction improves as $1/s$ is a familiar pattern in the theory of learning. We found no earlier statement of the law for causal order, or of the question.

## The question

[The Inner Simulation](../../paper.html) says that each of us lives in a private rendering of the world, and that the common world comes from comparing. That raises a plain question.

> **How much must two people have in common before their private worlds are one world?**

[The Memory of Space](../the-memory-of-space/index.html) removed clocks, rulers and positions and kept only what could have caused what. We use the same setting here, with two readers in place of one.

## The rules

Events are scattered evenly at random in a region of flat spacetime. Two events are related in one of three ways: the first could have caused the second, the second could have caused the first, or neither.

- **Shared events.** There are $s$ of them. Both readers know them by name, and know how they are related.
- **Private events.** Each reader has events that the other never saw. A reader knows how their own private events relate to the shared ones.
- **The open question.** Take a private event $a$ of one reader and a private event $b$ of the other. How are $a$ and $b$ related?

Sometimes the answer follows. If $a$ comes before a shared event and that one comes before $b$, then $a$ comes before $b$. More often it has to be worked out from the whole pattern. And sometimes the pattern leaves it open.

::: {.fig data-fig="merge" data-cap="**Figure 1. Two private worlds.** One dimension of space across, time up. Blue events belong to one reader, gold ones to the other, and dark ones are shared. A line joins every blue and gold pair whose relation is still open. With more shared events the lines vanish, but not all of them."}
:::

## Order alone

Let $h(s)$ be the average number of bits still missing about the relation of $a$ and $b$, when the readers pool everything they know and use order only.

**Theorem 1.** *For large $s$,*

$$h(s)\le\big(1+o(1)\big)\,(d+1)\,\frac{\log_2s}s,$$

*and the sum of $h(s)$ over all $s<k$ is at least $\big(1-o(1)\big)(d+1)\log_2k$.*

*The best guess about $a$ and $b$ is therefore wrong with a chance of at most $h(s)/2$.*

*Proof.* We use the earlier result that the order of $n$ named events holds $H_n=(d+1)\,n\log_2n+o(n\log n)$ bits [@1].

*Not more.* Take $N$ events with known order and add one more, $a$. This adds $H_{N+1}-H_N$ bits. Reveal the relations of $a$ to the others one by one. Each new one is easier to predict than the last, because more is known, and all events are alike. So the last one holds no more than the average, $(H_{N+1}-H_N)/N$. But the last one is exactly our question: the relation of $a$ to an event $b$, when both are already compared with the other $N-1$. So $h(N-1)\le(H_{N+1}-H_N)/N$. Also, $h(s)$ never grows with $s$. Adding up over $N$ from $S$ to $(1+\eta)S$ gives $h\big((1+\eta)S\big)\le\big(H_{(1+\eta)S}-H_S\big)/(\eta S^2)$ up to smaller terms, which is $(d+1)\log_2S/S$ up to smaller terms. Then let $\eta$ go to zero slowly.

*Not less.* The $k$-th event brings at least $(d+1)\log_2k$ bits, up to smaller terms, as shown in the same paper. Revealed one by one, its relation to the $j$-th event holds at most $h(j-1)$, because at least $j-1$ events are already compared with both. Adding up gives the claim. The bound on the best guess is a standard one: its error is at most half of the missing bits. $\blacksquare$

The upper bound says that the two worlds merge. The lower bound says that they cannot do so much faster. If $h(s)$ fell faster than $1/s$ by any power, its sum would stay finite. It has to grow with the logarithm.

## When places are known

Now let the readers also know *where* the shared events are, for example because they have clocks and rulers there. Their private events are still known only through relations to these.

Think of every way to place $a$ and $b$ that fits all the records. Draw two such worlds at random. Let $D(s)$ be the chance that they disagree about $a$ and $b$.

**Theorem 2.** *For events in the inner part of the region, $D(s)$ lies between $c/s$ and $C/s$, where $c$ and $C$ depend only on $d$ and on the shape of the region.*

*Proof.* Let $a'$ be a second place that fits all that is known about $a$. If $a'$ is a distance $r$ from $a$, then no shared event lies where the light cones of $a$ and $a'$ differ. That part of spacetime has a share of at least $c_1r$ [@1]. Covering all places at distance $r$ by small balls of size about $1/s$ shows that the chance of having any such $a'$ further away than $r$ is at most $C_1(1+rs)^{d+1}e^{-c_1rs}$. So the average distance is at most $C_2/s$. Swapping $a$ for $a'$ changes the relation to a random $b$ only if $b$ lies where the two light cones differ, which has a chance of at most $C_3/s$. Now swap $b$ for its own stand-in $b'$. Since $a'$ is by itself a random event, the same bound holds. Together they give $C/s$.

For the other side, let $b$ lie within $1/s$ of the light cone of $a$. This has a chance of about $1/s$. Reflect $b$ to the other side of the cone. With a fixed chance no shared event tells the two places apart. Then both fit equally well, up to small corrections, and their relations to $a$ differ. $\blacksquare$

**Theorem 3.** *For one dimension of space, in a diamond-shaped region,*

$$D(s)=2q(1-q)+\tfrac12q^2,\qquad q=\frac1{s+2},$$

*which is close to $2/s$.*

*Proof.* Use the two light directions as coordinates. Each event is then a pair of independent random numbers. The relation of $a$ and $b$ depends on which is larger, in each coordinate. The shared events cut each coordinate into $s+1$ intervals. The order of $a$ and $b$ in a coordinate is open only if both lie in the same interval, which has a chance of $\frac2{s+2}$. Then two random worlds differ half of the time, so $q=\frac1{s+2}$. If just one coordinate flips, the relation changes. If both flip, it changes half of the time, because "neither" goes over into "neither". $\blacksquare$

::: {.fig data-fig="rate" data-cap="**Figure 2. How fast two worlds merge.** Measured in 1, 2 and 3 dimensions of space. Gold: twice the chance that a stand-in changes one relation, which bounds the disagreement when places are known. Blue: how often a simple reader is wrong who knows only the order."}
:::

**In numbers.** If places are known, and space has three dimensions, the chance of disagreement is about $3/s$ in our simulations. With 30 shared events the two worlds agree on some 91% of all private pairs. With 100 it is 97%, and with 3,000 it is 99.9%.

**The dimension hardly matters.** One might expect that a world with more dimensions takes many more shared events to pin down. The *place* of an event is indeed harder to find by looking for a nearby neighbor. But relations depend on light cones, and those are surfaces with only one dimension less than spacetime. The rate $1/s$ is the same for all.

## What it means

**Nothing shared, nothing common.** Without shared events, the two records say nothing about each other. Each is a complete world by itself.

**A little goes a long way.** The two readers have no need to compare everything. Two people with a million private events each have a million million pairs of events to agree on. With a thousand shared events whose places they know, all but about three in a thousand of those pairs are settled, although nobody ever compared them.

**It never ends.** The open part is never zero. With $m$ private events on each side, about $3m^2/s$ pairs stay open. To have fewer than one of them, the readers must share far more events than they have in private. Then there is hardly anything private left.

**What it says about the theory.** The Inner Simulation claims that a common world comes from comparing private ones. This paper does not prove that, because it starts from events in one real space. It shows that the idea *works* as arithmetic. Private records of cause and effect, with a small overlap, are enough to fix nearly all of a common world. It also says what remains. At any finite overlap there are several common worlds that fit equally well, and they differ in small things: whether this could just have caused that. For those pairs, there is no fact in the records.

## Tests

The rules for each round were committed to the repository before its first run.

**Round one. One passed and three failed as written.**

| Test | Result | What happened |
|:---|:---|:----------|
| **Theorem 3** by simulation, for 6, 30 and 126 shared events. | **Passed** | Within one standard error each time. |
| **The rate $1/s$** in 1, 2 and 3 dimensions of space, from counted disagreements. | **Failed** | Slopes of $-1.09$, $-0.83$ and $-1.18$, where $-1\pm0.12$ was asked. At the largest $s$ there were only 1 to 4 cases to count. |
| **A simple reader with order only,** who treats $a$ like the shared event that looks most like it: does the error fall as $s^{-1/(d+1)}$, within 25%? | **Failed** | It always fell, with powers $0.53$, $0.39$ and $0.33$. The last is faster than the expected $0.25$. |
| **Order alone, exact,** for 1 to 5 shared events and one dimension of space: is $h$ within 25% of the value for known places? | **Failed** | 27% above it at 5 events. We had claimed that the two are the same. For few events they are not. |

**Round two. One passed and one failed as written.**

| Test | Result | What happened |
|:---|:---|:----------|
| **The rate $1/s$ again,** with 4,000 private events for each stand-in. | **Passed** | Slopes of $-0.99$, $-0.97$ and $-0.95$. |
| **Do the two methods agree?** | **Failed** | The second gives 23% to 48% more. It counts each swap by itself, and two swaps can cancel. In one dimension of space the ratio should be $\frac43$ for large $s$, and we found 1.23. |

So the numbers $3/s$ above come from the counts in round one, and the second method only gives an upper limit of about $4$ to $5$ over $s$ for three dimensions of space.

## What is new and what is not

That a learner who has seen $s$ examples errs on the next with a chance of about $1/s$ is well known when there is a fixed list of possible rules of limited richness. Haussler, Littlestone and Warmuth gave the classic form [@2]. With places known, Theorem 2 is an example of this pattern. With order alone there is no such fixed list, and Theorem 1 takes another route, through the size of the record. Díaz, McDiarmid and Mitsche showed how to recover hidden places from a network or from rankings [@3], and others have built ways to place causal orders in spacetime [@4]. We found no work on joining two records through shared events.

What this paper adds is the question, the law for order alone with its factor $d+1$, the exact value for one dimension of space, and the finding that the rate is the same in every dimension.

## Limits

- **One real world is assumed.** Both readers draw their events from the same flat spacetime.
- **The records contain no mistakes.** With mistakes, shared events would also have to be used to correct them.
- **Theorem 1 is for large $s$.** The logarithm in it may not be needed.
- **Theorem 2 leaves out the edges** of the region, where few shared events can help.
- **It has not been peer reviewed.**

## Conclusion

Two private worlds become one through what they share. Each shared event does as much good in a world of many dimensions as in a world of few. A handful settles most of what is common, a great many settle nearly all, and something always stays open.

## Methods {.unnumbered}

Stand-ins were drawn from all places with the same relations to the shared events, with trial points spread evenly on a logarithmic scale of distance. The exact values for order alone list all orders of up to seven events. Everything can be reproduced with [`tests.py`](tests.py) (five minutes on four processors) and [`tests_two.py`](tests_two.py) (half a minute).

## References {.unnumbered}

::: {#refs-list}
1. Cox, K. (2026). [The Memory of Space](../the-memory-of-space/index.html).
2. Haussler, D., Littlestone, N., & Warmuth, M. K. (1994). Predicting {0,1}-functions on randomly drawn points. *Information and Computation*, 115, 248–292.
3. Díaz, J., McDiarmid, C., & Mitsche, D. (2018). Learning random points from geometric graphs or orderings. [arXiv:1809.09879](https://arxiv.org/abs/1809.09879)
4. Johnston, S. (2025). Simpler embeddings of causal sets into Minkowski spacetime. [arXiv:2502.09701](https://arxiv.org/abs/2502.09701)
:::
