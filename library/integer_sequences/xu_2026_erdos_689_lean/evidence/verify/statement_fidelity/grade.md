---
name: integer_sequences/xu_2026_erdos_689_lean/evidence/verify/statement_fidelity/grade
title: "Problem 689 · Grade of the double-cover statement review"
desc: |
  Grade for Problem 689. The declaration covers the two-fold question for
  every sufficiently large endpoint. The review addresses the statement alone.
  It gives no explicit threshold and does not cover higher multiplicities.
created: 2026-12-22T03:21:53Z
updated: 2026-12-22T03:21:53Z
---

# Problem 689 · Grade of the double-cover statement review

***

**PASS** for [the report](report.md) and its **refutation-failed** verdict
on statement fidelity. The registered target gives the full affirmative
answer to Problem 689 and matches the two-fold claim.

## Subject and independence

I graded the report on 2026-12-22 at 02:57 UTC as an independent mathematical
grader (GPT-6). I had no role in authorship or in the original review. I
worked in a fresh, isolated context. The statement reviewer (GPT-6) records
a separate fresh context, no involvement in authorship, and no excluded
exposure. The reported reading was confined to the three supplied subjects,
challenges and review rules. I find that record sufficient for this review.

My allowed and actual reading consisted of `verification.md`, `subject.md`,
`Challenge.lean` and `report.md` for each of Problems 689, 742 and 943. I
received no outside material or excluded communication. This judgment uses
only the following Problem 689 subject, frozen 2026-12-22 at 02:51:25 UTC,
and the accompanying rules and report.

- Registration `PALOMAR-2026-09-20-000002-v1`, archive member
  `erdos-689/Challenge.lean`, lines 21–25,
  `Erdos689.Palomar.eventual_double_cover`.
- `wiki/problems/integer_sequences/E0689/_index.md`, lines 25–47.
- `wiki/problems/integer_sequences/E0689/claims/2026_04_30_chojecki.md`,
  lines 40–45.

## Independent checks

The quantifiers give a threshold $N$ and, for each $n\ge N$, a choice
$a$ shared by **all** targets $1\le m\le n$. The function need not be
unique or agree across different $n$. The report's $n=3$ test detects
the important reversal. A choice made separately for each target can
hit it modulo both 2 and 3. A shared choice would have to hit both 1
and 2 modulo 2, which is impossible. This tests the reading at a fixed
size without using a small exception against an eventual assertion.

The two closed intervals have the same upper endpoint. In the filtered
one, primality leaves exactly the primes from 2 through $n$. Each such
prime counts once when the two remainders agree. Thus two equal residue
values at distinct primes can give two hits, while two representatives
at one prime cannot. The inequality permits further hits. Restricting
$a$ to those primes and reducing gives the requested classes. Conversely,
least nonnegative representatives extended by zero give a total function
with exactly the prescribed hits. This also handles classes with negative
integer representatives. There is no loss of targets in using naturals.

The report checks the actual closed interval directly. No inference from
the historical right-open interval, arbitrary moduli or higher multiplicity
is needed. The eventual quantifier is essential, as only one prime is
available at $n=2$.

## Scope

The report gives a faithful restatement, a discriminating attack and
adequate checks of the conventions, consequences and limits. The checks
require only the ordinary meanings of the imported operations. They use
no other problem, theorem about coverings or computational evidence.
This grade concerns the statement alone. I did not inspect a proof,
library sources, a build or a replay. It confers no proof acceptance or
tier.
