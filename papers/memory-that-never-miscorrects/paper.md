## Abstract {.unnumbered}

Radiation flips bits in computer memory. The commonest hit flips one bit, and the next commonest flips two bits side by side. Memory chips guard against both with error-correcting codes, and the best of them, called *zero-miscorrection* codes, also promise never to "repair" the wrong bits when two bits far apart flip. Every bit of protection costs a column of memory cells in every word, so the question is how few check bits such a code needs. Nobody knows. The best published designs use **10 check bits for 32 data bits** and 11 for 64, and no one has shown that fewer is impossible. We show that **9 check bits are enough for 32 data bits**, and in fact for up to 37. We also give a code for 128 data bits with 12 check bits, and our codes catch every hit on three neighbouring bits as well. The idea is to drop a rule that the best published designs keep, that each column of the code must have an odd number of ones. By exhaustive computer search we prove that **8 data bits need 7 check bits and 16 data bits need 8**, so our codes for those sizes cannot be beaten, and we find the exact longest codes for up to 7 check bits. Every code is listed in full and checked by a separate program that shares no code with the searches. The results rest on computer search and computer proof, and on a literature search that could have missed something. They have not been peer reviewed.

## The problem

When a particle from space or from the chip's own packaging passes through a memory cell, it can flip the bit stored there. In older chips such a hit flipped one cell. Cells are now so small that one particle often flips two or three cells next to each other [@1]. These are called multiple-cell upsets.

Memories protect each word with extra **check bits**. Together, the data bits and check bits form a codeword. When the word is read back, a small circuit computes a pattern called the *syndrome*. If no bit flipped, the syndrome is zero. If bits flipped, the syndrome is a fingerprint of which ones, and the circuit flips them back.

The workhorse code, found in almost every server, corrects one flipped bit and detects two (SEC-DED) [@2]. To also correct two neighbouring flips, designers use SEC-DED-DAEC codes ("double adjacent error correction") [@3]. These have a known flaw. Their fingerprints for two *neighbouring* flips are reused by some pairs of flips that are *far apart*. When such a pair is hit, the circuit "repairs" the wrong two bits. Now four bits are wrong, and nothing warns anyone. Two widely cited designs do this for 53% and 55% of all far-apart pairs, by one count [@4]. A code we built the usual way did it for 58.9%.

::: {.fig data-fig="strike" data-cap="**Figure 1. The same hits, two codes.** Both rows use real codes from this paper's files. When two cells far apart flip, the usual code often 'repairs' two wrong cells and reports nothing. The code from this paper never does: it flags the word as damaged instead. It also repairs every single flip and every pair side by side. Press the buttons to choose the hit."}
:::

For cars, aircraft and medical devices, a silent wrong answer is far worse than a reported error. So a stricter kind of code has been designed, with **zero miscorrection**: it corrects every single flip and every neighbouring pair, and flags every other double flip as an error it cannot fix [@4; @5; @6]. The price is more check bits. Designs built from Latin squares need 23 or 24 check bits for 64 data bits, by the count in [@4] (see also [@5]). Jun found one with 10 check bits for 32 data bits in 2022 [@6]. In 2026, Chen, Liu, Yuan and Guo used a computer search to find codes with 10 check bits for 32 data bits and 11 for 64 [@4]. They estimated the fewest check bits needed, but state no proof that their numbers are the least.

> **How few check bits can a zero-miscorrection code have?**

## The rule in one line

A code is a table $H$ with $r$ rows, one per check bit, and $n$ columns, one per stored bit. Each column is a string of $r$ zeros and ones, and a flip in position $i$ changes the syndrome by column $i$. Adding strings here means comparing bit by bit, with $1+1=0$.

**Theorem 1.** *A code with columns $h_1,\dots,h_n$ is a zero-miscorrection SEC-DED-DAEC code if and only if*

1. *no one, two or three columns add up to zero, and*
2. *no four columns add up to zero if two of them stand next to each other.*

*Proof.* The syndrome of a single flip at $i$ is $h_i$, and of a neighbouring pair it is $h_i+h_{i+1}$. All of these must be different from each other and from zero, or two correctable errors could not be told apart. Every other double flip must give a syndrome that is not zero and not one of these, or it would be missed or miscorrected. Two syndromes are equal exactly when the columns involved, with any column that appears twice removed, add up to zero. Listing the cases gives sets of one, two or three columns, which rule 1 forbids, and sets of four columns that contain a neighbouring pair, which rule 2 forbids. Each forbidden set is one of these cases, so the two lists are the same. $\blacksquare$

So the question is purely mathematical: **how long can a list of strings of $r$ bits be, if it obeys rules 1 and 2?** If the longest such list has $n$ entries, then $r$ check bits can guard at most $n-r$ data bits.

## The trick: stop asking for odd columns

The published designs with the fewest check bits, Jun's and Chen's, make every column have an odd number of ones [@4; @6]. This is the classic trick of Hsiao's codes [@2], and it is convenient. Any odd number of flips then gives a syndrome with an odd number of ones, and any even number of flips gives one with an even number. One flip and two flips can never be confused, and a single gate can tell them apart.

But it has a price. It splits all $2^r$ possible syndromes into two halves. The odd half serves only single flips, $n$ of the $2^{r-1}$ patterns, and the rest of that half is never used. Every syndrome of two flips, the ones to correct and the ones to flag, has to fit in the other half. A code that corrects neighbouring pairs already compares the syndrome with every correctable pattern, so it can flag any syndrome that matches none of them. It does not need the halves.

When we let columns have any number of ones, the longest lists grow, and they grow more with more check bits (Figure 3). Our 32-bit code with 9 check bits uses 452 of its 512 syndromes. An odd-column code with 9 check bits could use at most 256 for double flips, plus one for each single flip.

## Results

All codes are given in full in [`codes.json`](codes.json), with the position of every bit.

| Data bits | Check bits, best published | Check bits, this paper | Fewest possible |
|:--|:--|:--|:--|
| 8 | none found | **7** | 7, proved here |
| 16 | none found | **8** | 8, proved here |
| 32 | 10 [@4; @6] | **9** | at least 8, proved here |
| 64 | 11 [@4] | 11 | at least 8 |
| 128 | none found | **12** | at least 8 |

- **32 data bits with 9 check bits.** This is one check bit fewer than the best published code [@4; @6]. Each word needs 41 cells instead of 42. With the same 9 check bits we found codes for up to 37 data bits.
- **128 data bits with 12 check bits.** We found no published zero-miscorrection code for 128 data bits with so few.
- **64 data bits.** We found codes with 11 check bits, the same as Chen and coauthors [@4]. With 10 check bits the longest we found has 67 bits in all, 57 data bits, short of the 74 that 64 data bits would need.
- **Three neighbouring flips.** Zero-miscorrection codes with odd columns never miscorrect a hit on three neighbouring bits; they always flag it. Our first codes did not have this property. They miscorrected about one hit in eight of this kind. We added it to the search as a third rule, and every code in the table above now has it too, with no extra check bits.

::: {.fig data-fig="bits" data-cap="**Figure 2. Check bits needed.** Gold: the best published zero-miscorrection codes. Blue: this paper. Rings: the fewest check bits proved possible. For 8 and 16 data bits the blue dots sit on the rings, so nothing better exists."}
:::

### What is proved

**Theorem 2 (by exhaustive computer search).** *The longest lists that obey rules 1 and 2 have 5, 7, 12 and 20 entries for $r=4,5,6$ and $7$ check bits. If every column must have odd weight, they have 4, 6, 10 and 15 entries.*

So 6 check bits allow at most 6 data bits, and 7 allow at most 13. That proves that **8 data bits need 7 check bits and 16 data bits need 8**, and that 32 data bits need at least 8. Our codes for 8 and 16 data bits meet these floors. For 32 data bits the question is now whether 8 check bits could ever be enough. We could not settle it. It would need a list of 40 strings of 8 bits, and the longest we found has 30.

The search uses a symmetry. Changing the $r$ syndrome bits by any invertible rule keeps rules 1 and 2. So whenever a new column is not built from the earlier ones, it can be taken to be the next simple column, $100\ldots$, $010\ldots$ and so on. The search also stops early when too few strings remain that could ever be used. With these, the proof for 7 check bits took about 450 million steps and under ten minutes on one processor. Two separate programs, written in different ways, agree on every case that both finished, and a third, slow program that follows the definition word for word agrees on the smallest ones. The proof for 7 check bits was finished by the faster program only; the plainer one was still running after half an hour and was stopped.

A simple count gives a bound for every $r$. Pick two neighbouring columns. Their sums with all other columns, the columns themselves, zero and the other neighbouring sums must all be different. That gives $4n-6\le 2^r$ for any columns, and $3n-6\le 2^{r-1}$ for odd ones. These bounds are true but far from the real values, which grow much more slowly.

::: {.fig data-fig="growth" data-cap="**Figure 3. How long a code can be.** Bits in all against check bits, for columns of any weight (blue) and odd weight only (gold). Filled dots are proved to be the longest possible; hollow ones are the longest we found. The dashed line is what 32 data bits need. The blue line crosses it one check bit sooner."}
:::

## Tests

The rules for tests 2 to 7 were committed to the repository before their runs. The 9-check-bit code for 32 data bits was found in exploratory runs before the rules were written, so test 1 only re-checks it. The searches for tests 4 to 6 are logged in [`search_runs.md`](search_runs.md).

| Test | Rule | Result |
|:--|:--|:--|
| 1. 32 data bits, 9 check bits | the code passes the independent checker | **Passed.** All 41 single flips and 40 neighbouring pairs repaired; all 780 other pairs flagged |
| 2. 8 data bits need 7 check bits | exhaustive search finds nothing with 6 | **Passed** |
| 3. 16 data bits need 8 check bits | exhaustive search finds nothing with 7, within 12 hours | **Passed** in minutes |
| 4. 64 data bits, 10 check bits | a search finds one within 6 hours | **Not found.** Best: 57 data bits. Stopped after about 45 minutes of the 6 hours, so by its own rule it is unresolved. We expect it would fail |
| 5. 128 data bits, 12 check bits | a search finds one within 6 hours | **Passed** |
| 6. 32 data bits, 9 check bits, odd columns | a search finds one within 6 hours | **Not found.** The search stalled at 28 data bits; the same search without the odd rule reached 37. Stopped after about 45 minutes, so unresolved by its own rule |
| 7. Agreement | the separate programs agree wherever more than one finished | **Passed** |

Every code was also run through a small simulation that encodes random data, flips bits and decodes. In 6,000 trials per code there was not one wrong repair.

## What it costs in hardware

Fewer check bits means fewer memory cells: 41 instead of 42 for each 32-bit word. That is 2.4% of the memory array, and 10% of the cells spent on protection. Two costs go the other way.

- **More wiring in the circuit.** Our 32-bit code has 135 ones in its table, so the circuits that compute check bits and syndromes need that many inputs. Jun's 10-check-bit code has 112 [@6]. We lowered this number in the search but did not push it to a minimum.
- **The "cannot repair" flag** comes from the fact that the syndrome matched none of the 81 correctable patterns, rather than from a single parity gate. A decoder that corrects neighbouring pairs already computes those 81 matches, so this adds one wide OR gate. We have not built the circuit, so we cannot say what it does to speed, area or power.

And one cost in protection. If three bits flip that are *not* next to each other, our 32-bit code miscorrects 16.4% of such hits, against 9.3% for an odd-column code with 10 check bits that we built for comparison. Such hits need three separate particles in one word between two reads, and are much rarer than the hits these codes are designed for, but they are not impossible. Neither kind of code makes any promise about them.

## What is new and what is not

Codes that correct single flips and neighbouring pairs go back to Abramson in 1959 [@7]. In 1973 an IBM patent by Price corrected single flips and fixed pairs of related bits while flagging other pairs, using 13 check bits for 64 data bits [@8]. Its pairs do not overlap, while neighbouring pairs do, so it is a different problem. Dutta and Touba built SEC-DED-DAEC codes that miscorrect less often [@3]. Reviriego and coauthors built zero-miscorrection codes from Latin squares [@5]. Jun built one with 10 check bits for 32 data bits [@6], and Chen and coauthors found codes with 10 and 11 check bits by computer search, giving an estimate but no proof of the minimum [@4]. The two with the fewest check bits use odd-weight columns, or add a check bit that makes them odd.

What this paper adds, as far as we could find:

1. zero-miscorrection codes with **9 check bits for 32 data bits**, and 12 for 128;
2. the first **proofs of the minimum number of check bits**, for 8 and 16 data bits;
3. the **exact longest codes** for up to 7 check bits, with and without odd columns;
4. the observation that the odd-column rule, not the problem itself, set the published numbers.

The method, a computer search with symmetry and early stopping, is standard. We searched the engineering literature online in several ways and did not find any of the four. Papers behind paywalls and in other languages could hold something we missed.

## Limits

- **Computer proofs.** Theorem 2 rests on the correctness of the search programs. They are short, they agree with each other, and the codes they find are checked by a third program, but nobody else has checked them yet.
- **No circuit was built.** Claims about cells are exact; claims about speed, area and power are not made.
- **Only the error types named.** Like every code of this kind, ours promise nothing for three flips that are not neighbours, or for four or more.
- **The question for 32 data bits is still open.** We proved that 8 check bits are needed and showed that 9 are enough. Whether 8 are enough remains unknown, though it looks unlikely.
- **It has not been peer reviewed.**

## Conclusion

A rule that every designer of these codes kept turned out to cost a check bit. Without it, 32 bits of memory can be guarded against single hits and side-by-side pairs, and never be silently corrupted by two separate hits, with 9 check bits instead of 10. For the smaller words, we can now say exactly how few check bits are possible, and our codes reach that number.

## Methods {.unnumbered}

[`search.c`](search.c) finds codes or proves that none exist. With no step limit it is exhaustive; with a limit and restarts it is a fast randomized search. A switch adds the rule about three neighbouring bits, and another orders candidates by weight to keep the tables light. [`simple.c`](simple.c) is a plainer exhaustive search used only for cross-checks, and [`brute.py`](brute.py) tries every list for the smallest cases. [`verify.py`](verify.py) checks a code from the definition, by listing every single and double flip and comparing syndromes, and then runs an encode-flip-decode simulation. [`tests.py`](tests.py) checks every code, reruns the quick searches in a few seconds, and with `--long` reruns the proof for 7 check bits. Results are in [`results.json`](results.json), and the pass rules in [`rules.md`](rules.md).

## References {.unnumbered}

::: {#refs-list}
1. Ibe, E., Taniguchi, H., Yahagi, Y., Shimbo, K., & Toba, T. (2010). Impact of scaling on neutron-induced soft error in SRAMs from a 250 nm to a 22 nm design rule. *IEEE Transactions on Electron Devices*, 57(7), 1527–1538.
2. Hsiao, M. Y. (1970). A class of optimal minimum odd-weight-column SEC-DED codes. *IBM Journal of Research and Development*, 14(4), 395–401.
3. Dutta, A., & Touba, N. A. (2007). Multiple bit upset tolerant memory using a selective cycle avoidance based SEC-DED-DAEC code. *25th IEEE VLSI Test Symposium*, 349–354.
4. Chen, G., Liu, S., Yuan, B., & Guo, Y. (2026). Enabling ultra-reliable memories: a practical framework for zero mis-correction SEC-DED-DAEC codes for safety-critical systems. *Design, Automation and Test in Europe (DATE 2026)*. [PDF](https://past.date-conference.com/proceedings-archive/2026/DATA/1069.pdf)
5. Reviriego, P., Pontarelli, S., Evans, A., & Maestro, J. A. (2015). A class of SEC-DED-DAEC codes derived from orthogonal Latin square codes. *IEEE Transactions on Very Large Scale Integration (VLSI) Systems*, 23(5), 968–972.
6. Jun, H. (2022). SEC-DED-DAEC codes without mis-correction for protecting on-chip memories. *Journal of the Korea Institute of Information and Communication Engineering*, 26(10). [Record](https://koreascience.kr/article/JAKO202231159766532.page)
7. Abramson, N. M. (1959). A class of systematic codes for non-independent errors. *IRE Transactions on Information Theory*, 5(4), 150–157.
8. Price, D. W. (1973). Error correction system for single-error correction, related-double-error correction and unrelated-double-error detection. US Patent 3,755,779.
:::
