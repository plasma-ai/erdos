---
name: problems/factorials_binomials/E0396/claims/evidence/verify/finite_terms/grade
title: "Problem 396. Grade of the six finite checks"
desc: |
  PASS for each of the six verdicts. The final three cover witnesses only.
created: 2026-12-22T06:44:10Z
updated: 2026-12-22T06:44:10Z
---

# Problem 396. Grade of the six finite checks

***

**Grader.** Independent mathematical grader (GPT-6), examined 2026-12-22
06:38:19 UTC in a fresh context separate from authorship and review.
**Report graded.**
`wiki/problems/factorials_binomials/E0396/claims/evidence/verify/finite_terms/report.md`,
by the independent mathematical reviewer (GPT-6). The subject was frozen
2026-12-22 06:24:25 UTC.

## Judgments

Each PASS accepts **refutation-failed** for precisely the indicated
mathematics. Problem paths below are relative to
`wiki/problems/factorials_binomials/E0396/`. For fixed positive $k$, the
test is divisibility of $\binom{2n}{n}$ by the full product from $n-k$
through $n$. Least means the first nonnegative integer $n$.

| Section and Claim excerpt | Grade | Exact conclusion and supporting check |
|---|---|---|
| I. `claims/2024_07_29_stephan.md` | PASS | For $k=1,2,3,4$ the minima are $2,2480,8178,45153$. There were $0,2477,8174,45148$ smaller positive blocks, all rejected. At $2480$ the block needs all five available twos. The extra $(1,210)$ is a witness only. |
| II. `claims/2024_08_01_wu.md` | PASS | For $k=5$ the minimum is $3648841$. All $3648835$ smaller positive blocks fail. At the hit, $3648841=1427\cdot2557+2$ supplies the single carry needed at $2557$. |
| III. `claims/2025_02_25_alekseyev.md` | PASS | For $k=6,7$ the minima are $7979090,101130029$. The scan excluded $7979083,101130021$ earlier positive blocks. At $(7,58068877)$ each term divides separately, but the block needs four fives against three carries. |
| IV. `claims/2026_03_18_kesarwani.md` | PASS | Witnesses only for $k=8,9,10,11,15$, respectively $339949252,1019547844,17609764994,1070858041585,2394789405254721$. The first three use every available two. At $15$, $n-11=10\cdot4437427\cdot53967973$ tests the split above the prime table. |
| V. `claims/2026_03_23_dehorty.md` | PASS | Witnesses only for $k=12,13,16$, respectively $5048891644646,18253129921842,20021368432952099$. The products have $47,48,74$ distinct prime divisors. At $16$ the term $n-15$ requires two factors of $167$ against five available. |
| VI. `claims/2026_04_03_dehorty_kesarwani.md` | PASS | Witness only for $k=14$ at $359503904702190$. Valuations at $3$ sum to $1+2+1+1+6=11$ against $12$ carries. |

Only I–III cover the complete finite minimum claims. IV–VI leave the
cards' minimum assertions unassessed. No conclusion extends to $k=0$,
arbitrary $k$, source searches, historical priority or formalization.

## Contract, independence and premises

I read only the supplied extraction of the Statement in `_index.md` and
six Claims with their scope and commission, the repository's full
`docs/verification.md`,
the report, and `claims/evidence/assets/finite_terms/derivation.md` and
`check.py` in that same directory. Both assets matched the frozen
identities before and after reproduction. I inspected the source programs
and built the report's C program anew. I did not use a supplied executable,
external sources, other assessments or the working repository. This grade
covers the packet. I did not check filing in a clone.

The reviewer reports a distinct isolated assignment under a refutation
charge, identifies the permitted and actual reading, and discloses no
excluded exposure. The extraction and attacks support that account.
I find no independence defect. Each section has an exact restatement,
an explicit checklist column with applicable and inapplicable cases,
rederived weak steps, a concrete attack, a premise reading and a bounded
verdict. The common reasoning supplies the shared arithmetic for each.

I traced every conclusion to the supplied pairs and elementary integer
identities. The source descriptions supply candidates only. No source
theorem, ledger claim, certificate, pending result, conditional hypothesis
or other section's conclusion is required. The standing check is empty
at grading and any section order works. Attribution and source history
remain externally unread.

## Arithmetic and reproduction

For $0\le n\le k$ a zero factor rules out divisibility. Otherwise a carry
at place $j$ occurs exactly when $2(n\bmod p^j)\ge p^j$, the factorial
floor difference for that power. The report verifies each proposed prime,
removes its full power from the independently multiplied block and requires
remainder one. This catches a composite key even if reconstruction succeeds.

For $k<n\le N$ and $0\le i\le k$, let a prime
$p>\max(2k,\lfloor\sqrt{2N}\rfloor)$ divide $n-i$. The remainder $i$
cannot cause a carry and $2n<p^2$. The forward exclusions are sound.
The overlapping chunks include both ends and the stride bounds cover
exactly the indicated multiples. Independently, the reverse scan tests
every endpoint using digit sums for $(2n)!(n-k-1)!/(n!)^3$. Its sign
test includes the $k+1$ subtraction. Its odd divisor table, unsigned
bounds and loops cover all $112813745$ positive blocks across I–III.
It cannot skip a solution through a false strike or a missed overlap.

I ran the report's commands with Python 3.13.12 and a fresh C99 build.
Both output tables matched verbatim, including survivor counts, all
17 witness rows and the neighboring failures. The small direct comparison
covers $\sum_{k=1}^{16}(150-k)=2264$ pairs. All four positive runs exited
zero. The reported checker rejections reproduced, including the zero
block and the invalid search bound. Both searches rejected the low,
high and later-valid proposals. The three altered factor lists failed
on residual $22699949$, the exponent at $2$ and the composite key $4$.
All six separate negative runs exited one. The report retains both
independent programs and their rerun instructions.
