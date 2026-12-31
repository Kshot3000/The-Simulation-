# Rules, written before the runs they judge

Date: 31 December 2026. Author: Kyle Cox.

## The question

Computer memory is hit by radiation. The commonest hit flips one bit, and the next commonest flips two bits side by side. A code that corrects both kinds is called SEC-DED-DAEC. Many such codes have a flaw: when two bits that are *not* side by side flip, the code mistakes it for a side-by-side pair and "corrects" the wrong bits, silently. A code with **zero miscorrection** corrects every single flip and every side-by-side pair, and flags every other double flip as an error it cannot fix.

The fewest check bits such a code needs is not known. The best published codes (DATE 2026, "MCTS-CDB") use 10 check bits for 32 data bits and 11 for 64. The authors say they have no proof that these are the fewest.

## Definitions used by every test

A code is a parity-check matrix H with r rows and n columns, n = k + r, of full rank r, so it carries k data bits. Positions 1..n are physical bit positions, check bits included. The code passes if, by direct enumeration:

1. every single-bit error and every adjacent double-bit error gives a distinct, nonzero syndrome, and
2. every non-adjacent double-bit error gives a nonzero syndrome that matches none of those.

Columns may have any weight ("any-weight codes"). Where a test says "odd-weight", every column must also have odd weight, as in the DATE 2026 paper.

Every claimed code is checked by `verify.py`, which shares no code with the search programs, and by an end-to-end encode, flip and decode simulation.

## What was done before these rules were written

Exploratory runs on 31 December 2026 found any-weight codes with 9 check bits for 32, 33 and 34 data bits, and exhaustive searches gave the longest codes for 4 to 6 check bits (any weight) and 4 to 7 check bits (odd weight). Those results are reported as exploratory. Test 1 re-checks them; it does not count as a prediction.

## Tests

1. **32 data bits, 9 check bits (re-check).** Pass if the 41-bit code in `codes.json` passes `verify.py` with zero failures.
2. **8 data bits need 7 check bits.** Pass if the exhaustive search proves that no any-weight code of length 14 exists with 6 check bits, and two independent exhaustive programs agree on every small case both can finish.
3. **16 data bits need 8 check bits.** Pass if the exhaustive search proves that no any-weight code of length 23 exists with 7 check bits, within 12 hours of computing on this machine. If it does not finish, the test is reported as unresolved, not passed.
4. **64 data bits with 10 check bits.** Pass if a search finds an any-weight code of length 74 with 10 check bits within 6 hours of computing. This would beat the published 11. We expect it to fail.
5. **128 data bits with 12 check bits.** Pass if a search finds an any-weight code of length 140 with 12 check bits within 6 hours of computing.
6. **The published rules, beaten on their own terms.** Pass if a search finds an odd-weight code with 9 check bits for 32 data bits (length 41) within 6 hours of computing.
7. **Agreement.** Pass if the exhaustive programs and a brute-force program agree on every case that more than one of them completes.

A failed test is reported as failed. The time limits are the stopping rules; a code found later is reported separately and does not turn a failure into a pass.
