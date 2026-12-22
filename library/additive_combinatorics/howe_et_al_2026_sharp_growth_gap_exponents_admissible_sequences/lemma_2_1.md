---
name: additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/lemma_2_1
title: "Lemma 2.1 on large gaps and consecutive ratios"
desc: |
  Gives infinitely many gaps exceeding one quarter of an earlier partial
  sum and excludes convergence of consecutive ratios to one.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T05:02:36Z
---

***

**Source.** Howe, Huffman, Kohlmeyer and Kruer,
[[additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/_index|Hexagon 2611.00581v1]],
Lemma 2.1, p. 2.

**Statement.** Let $a_1<a_2<\cdots$ be positive integers such that two
finite subsets with equal sums have the same cardinality. Then for
infinitely many $j$,

$$
a_{j+1}-a_j>\frac14\sum_{i\le j-3}a_i,
$$

and $a_{n+1}/a_n$ cannot tend to one.

**Proof pointer.** The proof on pp. 2–3 splits the indices by parity.
If in both subsequences the excess of each term over the sum of its
predecessors were bounded above, the subset sums on each side would
have bounded gaps. Interpolation would then force a bounded cardinality
function, contrary to the availability of arbitrarily large subsets.
The proof turns the resulting two-step increments into single gaps.
Ratios tending to one would give bounded excesses on both sides.

**Read status.** Proof verified for both conclusions in the independent
[[../wiki/problems/additive_combinatorics/E0875/claims/evidence/verify/whole_claim/report|review]]
and [[../wiki/problems/additive_combinatorics/E0875/claims/evidence/verify/whole_claim/grade|grade]].
The argument uses only admissibility and elementary estimates.

## Bears on

- [[../wiki/problems/additive_combinatorics/E0875/_index|Problem 875]]
  through the large-gap bound and the obstruction to ratios tending to one.
