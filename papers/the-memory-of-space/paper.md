## Abstract {.unnumbered}

Suppose that the world is only events and which of them could have caused which. There are no clocks, no rulers and no positions. How much has to be remembered for that order to look like space and time? We scatter $n$ events evenly at random in a region of flat spacetime with $d$ dimensions of space, and keep only their causal order. We prove that the order of these unnamed events holds

$$d\;n\log_2n$$

bits, up to smaller terms. Time alone needs nothing. **Each dimension of space costs every event another $\log_2n$ bits.** So the number of dimensions can be read from the size of the shortest record of what could have caused what. No set of marks that lets a reader recover the order can be shorter on average, and marks of about $2(d+1)\log_2n$ bits are enough. All four tests with rules fixed in advance passed. The result rests on proof. A closely related law for random networks was found in 2026 by Vippathalla, Coon and Badiu, and the *number* of named orders that fit into flat spacetime has been known since 1988, so the method is not new. We found no earlier statement of the law for scattered, unnamed events, or of its reading that time is free and space is not. A last section, which is theory, asks what this means for a universe with a limited memory.

## The question

[Which Came First?](../which-came-first/index.html) ended with a clue. Telling the order of two events that never touched costs as much energy as telling the time. But if events *touch*, order comes free. Each event can carry a mark of what it has met.

So imagine a world of contacts only. Events touch, and leave marks. Nobody has a clock or a ruler. All that can be known about two events is whether one could have caused the other.

> **How much must the events remember, for their order to look like a world with space in it?**

This is not a strange idea in physics. Hawking, King, McCarthy and Malament showed that causal order holds all the geometry of spacetime except its scale [@1; @2]. Bombelli, Lee, Meyer and Sorkin proposed that spacetime *is* such an order, with a finite number of events in each region, and that counting them supplies the scale [@3]. We ask how many bits it takes to write that order down.

## The result

Take a bounded region of flat spacetime with $d$ dimensions of space and one of time. Scatter $n$ events in it evenly at random. Keep, for every pair, one of three facts: the first could have caused the second, the second could have caused the first, or neither.

**Theorem.** *The entropy of the order of $n$ unnamed events is*

$$H=d\,n\log_2n+o(n\log n).$$

*If the events have names, it is $(d+1)\,n\log_2n+o(n\log n)$.*

Entropy is the least average number of bits in which the order can be written, by any method. "Unnamed" means that we care only about the pattern. A list of names adds $\log_2n!$ bits that say nothing about the world.

*Proof that at least this much is needed.* Add the events one at a time. Given the places of the first $k-1$ events, a new event at $X$ falls into a class of places that all have the same relations to them. The entropy of the order is at least the sum of the entropies of these choices, because knowing the places of the earlier events can only make the next choice easier to describe.

How large is such a class? Two places $X$ and $X'$ are told apart by an event that falls where their light cones differ. For $X$ in the inner part of the region, that part of spacetime has a share of at least $c\,|X-X'|$ of the whole. Close to $X$ this holds because shifting a light cone in any direction sweeps out a volume in proportion to the shift. Further away it holds because no two places have the same cones. So the chance that none of $k-1$ random events tells them apart is at most $e^{-c(k-1)|X-X'|}$. The average volume of the class of $X$ is therefore at most

$$C\int_0^\infty e^{-c(k-1)r}\,r^{d}\,dr\;\le\;\frac{C'}{k^{d+1}} .$$

The logarithm is concave, so the entropy of the choice is at least $(d+1)\log_2k$ minus a constant, times the share of events in the inner part. That share can be taken as close to one as we like. Adding up over $k$ gives $(d+1)\,n\log_2n$ for named events. Taking the names away removes at most $\log_2n!$ bits, which is $n\log_2n$ up to smaller terms.

*Proof that no more is needed.* The order, together with the order of the times of all events, is fixed by the signs of about $n^2$ polynomials of degree two, in the $(d+1)n$ coordinates. Warren's theorem says that such signs can form at most $(Cn)^{(d+1)n}$ patterns [@4]. So both together hold at most $(d+1)\,n\log_2n$ bits, up to a multiple of $n$. Now let the names be given at random. Which name comes at which place in time is then a random list, independent of everything else, and holds $\log_2n!$ bits by itself. What is left for the unnamed order is at most $d\,n\log_2n$. $\blacksquare$

::: {.fig data-fig="cell" data-cap="**Figure 1. Finding a place by order alone.** One dimension of space across, time up. Each blue event sends out its light lines. The gold event is somewhere in the gold cell: everywhere in it, the relations to all blue events are the same. More events make the cell smaller, and it takes more bits to say which cell it is."}
:::

**In words.** Every new event has to say where it belongs among those already there. In a world with only time, its place in the line is the whole story. If the events have no names, a line of $n$ events always looks the same, and nothing needs to be remembered. Each dimension of space adds a free choice that is as large as the choice of a place in time. That choice has to be written down.

**A second look, for one dimension of space.** Here the order of random events in a diamond is that of a random list of $n$ numbers. It is known that such a pattern comes from only a few lists on average [@5]. So the entropy is $\log_2n!$ minus about a bit or two, which is $n\log_2n$ to leading order, as the theorem says for $d=1$. For 8 events we counted all 40,320 lists and found $13.67$ bits, where $\log_2 8!$ is $15.30$.

::: {.fig data-fig="slopes" data-cap="**Figure 2. The measured price of a place.** Bits needed to place one new event among $k$ others, measured with random events in 1, 2 and 3 dimensions of space. The slopes are 2.00, 3.00 and 4.05. One unit of each slope is time."}
:::

## Marks

Suppose that every event carries a mark, and that a reader gets all the marks in a random pile. The reader must recover the order from the marks alone.

**At least.** By the theorem, the marks need $d\log_2n$ bits on average. No code can do better.

**Enough.** Let each event carry its own coordinates, rounded to a little more than $2\log_2n$ bits each. The order is then recovered without a single mistake in nearly every case, because hardly any two events lie so close to each other's light cone that rounding matters. This takes about $2(d+1)\log_2n$ bits.

In distributed computing, the same task is done by *vector clocks*, which give every message a list with one number for each process [@6; @7]. Such lists are long because they work for any order at all. An order that comes from a space with few dimensions needs far less.

**Space makes the record short, not long.** Among all orders of $n$ events, a typical one needs about $n^2/4$ bits, as Kleitman and Rothschild showed [@8]. It looks nothing like a spacetime. An order from a world like ours needs only $3\,n\log_2n$. For a million events that is 60 million bits in place of 250 billion.

## What it means

**A dimension is a unit of memory.** We are used to thinking of dimensions as directions in which one can move. Here a dimension is something that can be counted without moving: one more share of $\log_2n$ bits that every event must hold.

**Time and space are different kinds of thing.** In this count time is what remains when nothing is remembered. Space is what is remembered on top of it. The earlier papers found another difference, that [telling where costs half as much energy as telling when](../the-price-of-an-event/index.html). The two do not contradict each other. One is a price in energy to announce, the other a price in memory to hold.

**What it says about the theory.** [The Inner Simulation](../../paper.html) says that each of us renders space and time. The result does not prove that. We started from events that were scattered in a real space, and asked what their order holds. It does show what a renderer would need: a list of contacts, and nothing else. From $3\log_2n$ bits an event a three-dimensional world can be drawn, and the reader can tell that it is three-dimensional. It also gives the theory something it can be held to. A rendered world with three dimensions of space cannot run on less.

## A universe with a limited memory

This section is theory.

If events lay a Planck length apart, there would have been about $10^{244}$ of them in the part of the universe that we can see, for its whole age so far. The logarithm of that is 811. So each event would have to hold about **2,400 bits** for the order to be complete.

But there is thought to be a limit on how much a region can hold. It is the area of its surface in Planck units, divided by $4\ln2$ [@9]. The order of everything would need far more. One reader with the best possible memory could hold the order only of events that lie at least

$$\ell\approx0.3\text{ millimetres}$$

apart, in space and in the time light needs for that distance. Finer order may exist, but no single memory inside could contain all of it. The length grows as the square root of the size of the universe times the Planck length. The same combination is known from other arguments about the number of fields and particles that fit into a region before it becomes a black hole [@10]. So the size is familiar, and only the way to it is different.

::: {.fig data-fig="bars" data-cap="**Figure 3. What each event must remember.** Bits for each unnamed event, from the theorem, leaving out the smaller terms. The largest number on the slider is one event for each Planck cell of the visible universe so far."}
:::

## Tests

The rules were committed to the repository before the first run. All four passed.

| Test | Result | What happened |
|:---|:---|:----------|
| **Bits to place a new event** among 64 to 4,096 others: does the slope match $d+1$ within 6%? | **Passed** | 2.00, 3.00 and 4.05 for $d=1,2,3$. |
| **The step in the proof:** does the *average volume* of a class shrink with the same power, within 12%? | **Passed** | 1.98, 2.96 and 4.05. |
| **Exact count** for one dimension of space: is the entropy for 8 events between 1.2 and 2.2 bits below $\log_2 8!$? | **Passed** | 1.63 below. |
| **Rounded marks:** do they give the order of 200 events without a mistake in at least 80% of cases? | **Passed** | 98%, 100% and 99% for $d=1,2,3$. |

## What is new and what is not

Vippathalla, Coon and Badiu studied random networks in which points are linked if they are close [@11]. They proved that the named network holds $d\,n\log n$ bits on a closed space with $d$ dimensions, and that the unnamed one holds at least $(d-1)\,n\log n$. Our lower bound uses the same kind of argument. Sauermann proved a general theorem that counts patterns of this type [@12]. One of its examples, circles inside circles, is the causal order for two dimensions of space, and its count agrees with ours. Alon and Scheinerman used Warren's theorem to bound the number of named orders of this kind [@13]. The survey of Brightwell and Luczak gives the count for flat spacetime, $n^{Dn(1+o(1))}$ in $D$ dimensions, and notes how small it is beside the number of all orders [@14]. That count is the largest value that the entropy of named events could have.

What this paper adds is that randomly scattered events reach this value, the matching law for unnamed events, the finding that time is the part that comes free, and the consequences for marks. We found no earlier statement of these in several searches. Other ways to read the dimension from a causal order are well known, such as counting related pairs [@3]. This one reads it from the size of the record.

## Limits

- **Flat spacetime and evenly scattered events.** The lower bound should carry over to smooth curved regions, but we have not proved the upper bound there.
- **Leading order.** The smaller terms are proportional to $n$ and matter when $n$ is small.
- **The space is put in by hand.** We do not explain why a world of contacts should look like space at all. Nearly all orders do not.
- **The last section is an estimate.** The memory limit is widely believed but not proven, and the universe expands.
- **It has not been peer reviewed.**

## Conclusion

Strip the world down to what could have caused what. What remains is a record, and its length tells how many dimensions space has. Time is the line that is there without any record. Space is what the events remember.

## Methods {.unnumbered}

For the first two tests we placed an event in the inner part of a box, scattered $k$ others, and measured the volume of its class with 60,000 trial points whose distances were spread evenly on a logarithmic scale, for 80 events at each of four values of $k$. The exact count sorts all lists of up to 8 numbers by the pattern they give. Everything can be reproduced with [`tests.py`](tests.py), in about five minutes on four processors.

## References {.unnumbered}

::: {#refs-list}
1. Hawking, S. W., King, A. R., & McCarthy, P. J. (1976). A new topology for curved space-time which incorporates the causal, differential, and conformal structures. *Journal of Mathematical Physics*, 17, 174–181.
2. Malament, D. B. (1977). The class of continuous timelike curves determines the topology of spacetime. *Journal of Mathematical Physics*, 18, 1399–1404.
3. Bombelli, L., Lee, J., Meyer, D., & Sorkin, R. D. (1987). Space-time as a causal set. *Physical Review Letters*, 59, 521–524.
4. Warren, H. E. (1968). Lower bounds for approximation by nonlinear manifolds. *Transactions of the American Mathematical Society*, 133, 167–178.
5. Winkler, P. (1991). Random orders of dimension 2. *Order*, 7, 329–339.
6. Mattern, F. (1989). Virtual time and global states of distributed systems. In *Parallel and Distributed Algorithms*, 215–226.
7. Charron-Bost, B. (1991). Concerning the size of logical clocks in distributed systems. *Information Processing Letters*, 39, 11–16.
8. Kleitman, D. J., & Rothschild, B. L. (1975). Asymptotic enumeration of partial orders on a finite set. *Transactions of the American Mathematical Society*, 205, 205–220.
9. Bousso, R. (2002). The holographic principle. *Reviews of Modern Physics*, 74, 825–874. [arXiv:hep-th/0203101](https://arxiv.org/abs/hep-th/0203101)
10. Cohen, A. G., Kaplan, D. B., & Nelson, A. E. (1999). Effective field theory, black holes, and the cosmological constant. *Physical Review Letters*, 82, 4971–4974. [arXiv:hep-th/9803132](https://arxiv.org/abs/hep-th/9803132)
11. Vippathalla, P. K., Coon, J. P., & Badiu, M.-A. (2026). On the entropy of a random geometric graph. [arXiv:2601.10778](https://arxiv.org/abs/2601.10778)
12. Sauermann, L. (2021). On the speed of algebraically defined graph classes. *Advances in Mathematics*, 380, 107593. [arXiv:1908.11575](https://arxiv.org/abs/1908.11575)
13. Alon, N., & Scheinerman, E. R. (1988). Degrees of freedom versus dimension for containment orders. *Order*, 5, 11–16.
14. Brightwell, G., & Luczak, M. (2015). The mathematics of causal sets. [arXiv:1510.05612](https://arxiv.org/abs/1510.05612)
:::
