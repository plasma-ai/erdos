---
name: additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections
desc: |
  Proposes the exact maximum for distinct subsets of consecutive integers
  with pairwise nonempty arithmetic progression intersections.
license: CC-BY-4.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T15:17:49Z
---

# additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections

[[additive_combinatorics/_index|..]]

[[additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/evidence/_index|evidence/]]: Holds the complete version 1 supplement, its conditions of reuse
and the procedure for rerunning the finite checks in Theorem 1.1.

[[additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/theorem_1_1|theorem_1_1]]: States that the maximum for $n$ consecutive integers is
$1+\binom n2+\lfloor(n-1)/4\rfloor$ for every $n\ge1$.

***

Devin O’Keefe,
[*A sharp bound for families with arithmetic progression intersections*](https://doi.org/10.5281/zenodo.25211062),
Zenodo 25211062, version 1, 14 December 2026. The title page and Zenodo
record give [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
for the article (read 20 December 2026).

The [verification supplement](evidence/assets/Erdos272-verification-v1.zip)
is held unchanged from [Zenodo](https://zenodo.org/api/records/25211062/files/Erdos272-verification-v1.zip/content).
Inside it, `article/LICENSE` covers original text and data under CC BY 4.0.
The original Python and Rust software carries the MIT license in
`check/LICENSE`, copyright © 2026 Devin O’Keefe. These grants exclude
third-party material. The
[[additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/evidence/_index|supplement guide]]
gives the terms, credits and reproduction instructions.

[[additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/theorem_1_1|Theorem 1.1]]
claims that Szabó’s construction attains the maximum in
[[../wiki/problems/additive_combinatorics/E0272/_index|Problem 272]]
at every positive order. The upper bound combines counts of triples
unique to a member with finite certificates and uniform estimates.

**Read status.** Proof partially verified for Theorem 1.1. The
[[../wiki/problems/additive_combinatorics/E0272/claims/evidence/_index|written review]]
includes hand arguments, inspection of the code and comparison with
the [[additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/evidence/verify/computation_receipt|reproduced calculations]].
All 13 stages passed. The record does not establish that the driver
received every result from each worker. The stability results in §23
lie outside the review.
