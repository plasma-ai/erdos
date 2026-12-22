---
name: problems/group_theory/E1160/claims/evidence/verify/whole_claim
desc: |
  Review of Heugh's written proof of Problem 1160, version 5.
created: 2026-12-22T04:26:23Z
updated: 2026-12-22T04:32:36Z
---

# problems/group_theory/E1160/claims/evidence/verify/whole_claim

[[problems/group_theory/E1160/claims/evidence/verify/_index|..]]

[[problems/group_theory/E1160/claims/evidence/verify/whole_claim/grade|grade]]: Grade for Problem 1160. Heugh v5 gives the weak comparison for every
exponent. The proof uses external theorem statements and published group
catalogues.

[[problems/group_theory/E1160/claims/evidence/verify/whole_claim/report|report]]: Review for Problem 1160. Heugh v5 gives the weak comparison for every
exponent. The proof uses external theorem statements and published group
catalogues.

***

## Review inputs

The [extracts and source locators](../../assets/whole_claim/subject.md)
identify the subject frozen at 03:36:08 UTC on 22 December 2026,
the source list and the supplementary readings. The contract was
[verification.md](../../../../../../../../docs/verification.md)
as read on that date. The mathematical reviewer and grader worked
in separate fresh contexts. The grader also had the report and
the three independent checks.

The **PASS** grade covers the **refutation-failed** verdict on
Aydin Heugh, *A computer-assisted proof of Erdős Problem 1160*,
[version 5](https://doi.org/10.5281/zenodo.24912759), §1, p. 3.
The review covers the weak comparison for all exponents, §§1–6,
Appendices A–E and the numerical obligations. The manuscript and
supplement were matched to the 7 December Zenodo record. The
reviewer read the supplied code as text and carried out independent
calculations. The grader inspected those checks and challenged
selected cases by separate calculations. Neither tested the author's
software environment. This assessment leaves the stronger strict
and sum questions, priority, version 4 and formalization outside
its scope.

The review relies on the stated literature results, published
catalogue coverage and accuracy, and faithful source extracts.
The source list distinguishes the excerpts from the references
supplied only as locators. In particular, the original equal-order
theorem was unavailable. The numerical bound is explicit in
Jaikin-Zapirain and Pyber. The review derives the general Sylow
bound independently of the incomplete Mazurov–Zenkov extract.
It does not reconstruct the classification or catalogue builds.
No native claim is a premise.

## Reproducing the calculations

From this folder run the [three checks together](reproduce.py).
They use standard-library Python 3.9 or later. A full run took
about 31 seconds on Python 3.13.12. It needs no network access,
GAP installation or supplied author code.

```sh
nice -n 19 python3 -IB reproduce.py
```

The command runs the report's three commands in order, in isolated
interpreters with assertions enabled. Each check refuses optimized
mode. Missing cases, duplicate orders, exceeded bounds or exhaustion
of a rectangle subdivision produce a nonzero exit. Arithmetic uses
integers, rational numbers and explicit outward rounding.

- [inventory.py](inventory.py) applies the SmallGrp layer rules to
  [list lengths](../../assets/whole_claim/lists.tsv) and the
  [rank intervals](../../assets/whole_claim/ranks.tsv). The 530
  lengths count the outer entries of the unsplit lists (block 0)
  and both blocks at 864. The 33 intervals give the rank, first
  index and length at order 512. Expect 1,999 orders and 423,164,062
  groups, including 1,139 of rank seven at order 512. Independent
  subgroup enumeration and conjugacy in three linear groups give
  9, 17 and 26 classes. The report derives the remaining quotient
  types without decoding each stored group.
- [bounds.py](bounds.py) checks the initial chief-series counts,
  the middle ranges, polynomial differences and the two continuous
  bounds. Expect 260,084 chief comparisons, 56 orders routed to
  other arguments and three exceptional powers of three. The two
  rectangle counts are 566 and 4,284 with positive minimum gaps.
- [cofactors.py](cofactors.py) recomputes the seven small odd parts
  through binary exponent 259. The
  [prime comparisons](../../assets/whole_claim/primes.tsv) store
  1,256 independently calculated final values in 249 constant
  intervals with inclusive endpoints. Values for 3 at exponents
  12–16 are exact fractions. Other values round up to millionths.
  The script tests the inequalities before comparing these values.
  For 3 the largest early fraction occurs at 15, below $97/100$.
  The rounded test at 209 allows equality. For 9 and 15 the doubled
  absolute costs peak at 307544 and 80527 millionths. The report
  supplies the deductions covering the infinite ranges.

### Comparison with the original data

The independent calculations used the numerical inputs above
extracted from the specified editions or computed for comparison.
To check these against the source files as well, put the
[SmallGrp v1.7.0 archive](https://github.com/gap-packages/smallgrp/archive/refs/tags/v1.7.0.tar.gz)
and [Heugh's v5 supplement](https://zenodo.org/records/24912759/files/Erdos-1160-v5-supplement.zip)
in a separate directory. With `DATA` set to that directory, run
from this folder.

```sh
nice -n 19 python3 -IB reproduce.py \
  "$DATA/v1.7.0.tar.gz" "$DATA/Erdos-1160-v5-supplement.zip"
```

This mode restores the 107 numbered layer 2 and 5 lists,
`small2/sml864.a`, `small2/sml864.b`, `small7/smlgp7.g` and the
arithmetic replay table without success lines. It reads these
111 files as data in a temporary directory. It checks the list
lengths, inclusive rank endpoints and prime rows against the
retained numbers and repeats the full calculations. At filing
the 111 restored files matched the review inputs byte for byte.
The original scripts and both rerun modes gave the same results.

## Filing

The subject record retains the local extracts and combines the two
source guides. It replaces reading instructions, local filenames and
outside excerpts with bibliographic locators, archive paths, cut
descriptions and mathematical restatements. The problem and claim
now state the conclusion and its scope explicitly.

Filing added page metadata and a separator below each title in
`report.md` and `grade.md`, wrapped prose and changed the math
delimiters for display. Both records refer to print pages and the
consolidated source list in place of local paths. The report uses
release filenames and names the ATLAS title field for $A_8$.
Spaces between nested commutator brackets avoid wiki link markup.
Its rerun instructions refer to the original input layout. The
grade omits the relative-directory sentence and the adjective
“private” in its last sentence. Dates, reading limits, formulas,
commands and verdicts are unchanged.

The three reviewer programs retain their mathematical checks.
Filing added guards against disabled assertions, sorted the printed
linear group counts for reproducibility and added the separate
`reproduce.py` launcher. In `inventory.py` and `cofactors.py` the
input readers use the numerical tables above and retain the
original parsing and comparisons in archive mode. The tables
record independently counted list lengths, rank ranges as starts
and lengths, and the reviewer's computed prime values after
comparison with Heugh's output. This packaging allows an offline
rerun and keeps the source comparison separate. The reviewer
and grader assessed the original checks before packaging.
