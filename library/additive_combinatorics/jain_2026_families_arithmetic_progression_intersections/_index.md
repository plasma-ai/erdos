---
name: additive_combinatorics/jain_2026_families_arithmetic_progression_intersections
desc: |
  Claims the exact maximum for families whose distinct members intersect
  in nonempty arithmetic progressions, for every positive ground-set size.
license: unstated
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# additive_combinatorics/jain_2026_families_arithmetic_progression_intersections

[[additive_combinatorics/_index|..]]

[[additive_combinatorics/jain_2026_families_arithmetic_progression_intersections/theorem_1_1|theorem_1_1]]: Claims that the maximum is $\binom n2+\lceil n/4\rceil$ at every
order $n\ge1$.

***

Samyak Jain,
[*Families with arithmetic progression intersections*](https://github.com/samyakj5/erdos-272/blob/v3.7.2/paper/Erdos-272.pdf),
[preprint and verification package v3.7.2](https://github.com/samyakj5/erdos-272/releases/tag/v3.7.2),
14 December 2026. No general license was listed for the repository on
2026-12-20. No file of this source is held.

[[additive_combinatorics/jain_2026_families_arithmetic_progression_intersections/theorem_1_1|Theorem 1.1]]
claims optimality of Szabó's construction for
[[../wiki/problems/additive_combinatorics/E0272/_index|Problem 272]].
The proof uses Lean at $n\le20$ and $n\ge300$, a clique certificate at
$n=21$, and counting arguments with finite comparisons at $22\le n\le299$.

**Read status.** Claims checked. The printed statement, outline and parts
of the account of the formal ranges were read. Neither the accompanying
programs nor the Lean proofs were checked here.
