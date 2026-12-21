---
name: additive_combinatorics/howe_et_al_2026_quasi_sidon_sets_truncated_sumset_problem_erdos_freud/theorem_1_2
title: Theorem 1.2 on quasi-Sidon sets in an interval
desc: |
  Howe and coauthors claim quasi-Sidon sets of size
  $(3/2+o(1))\sqrt M$ for every sufficiently large interval length $M$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** In
[[additive_combinatorics/howe_et_al_2026_quasi_sidon_sets_truncated_sumset_problem_erdos_freud/_index|Howe and coauthors]],
p. 1, (1.2) and Theorem 1.2, the claim is that for each sufficiently large
integer $M$ one can choose $S_M\subseteq\{1,\ldots,M\}$ such that

$$
|S_M|=(3/2+o(1))\sqrt M,\qquad
\binom{|S_M|+1}{2}-|S_M+S_M|=o(M).
$$

**Proof pointer.** Sections 4–7. The abstract describes choosing digits
by Jacobi sums, grouping nearby sums into induced matchings and encoding
the edges by congruences. Page 2 gives the two weights $2/3,1/3$ and
deduces
[[additive_combinatorics/howe_et_al_2026_quasi_sidon_sets_truncated_sumset_problem_erdos_freud/theorem_1_1|Theorem 1.1]].

**Read status.** Claims checked on 20 December 2026 against pp. 1–2.
The construction was not checked. `Truncated.from_oversized` in
`TruncatedSums.lean` states an implication from the existence of suitable
sets. It does not supply those sets.

**Bears on.** Taking $M=\lfloor N/2\rfloor$ supplies more than enough
elements for
[[../wiki/problems/additive_combinatorics/E0819/_index|Problem 819]]
with all sums in the prescribed interval.
