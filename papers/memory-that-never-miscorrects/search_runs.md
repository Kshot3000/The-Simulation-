# Searches judged by tests 4 to 6 (31 December 2026, times UTC)

Rules committed at 20:52 (commit 8eb301e). All runs used search.c in its randomized mode (restarts with a step limit), growing the length one at a time from a code already found, on a 4-processor machine shared with other runs.

| Test | Target | Longest found | Stopped |
|:--|:--|:--|:--|
| 4. 64 data bits, 10 check bits | 74 bits in all | 67 (57 data bits), with and without the three-neighbour rule | 21:38, about 45 minutes in |
| 5. 128 data bits, 12 check bits | 140 bits in all | 140 found, later 142 | passed |
| 6. 32 data bits, 9 check bits, odd columns | 41 bits in all | 37 (28 data bits) | 21:38, about 45 minutes in |

Tests 4 and 6 were stopped long before their 6-hour limit, so by the rules they are unresolved, not failed.
Without the odd rule, the same program reached 46 bits in all (37 data bits) with 9 check bits.
