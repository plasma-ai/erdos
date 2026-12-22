---
name: distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/main
title: "OMA.S_erdos_132.main on both rare distance questions"
desc: |
  Shi's Lean theorem combines the lower bound of two at every size
  from five onward with divergence of the minimum rare distance count.
created: 2026-12-20T02:34:53Z
updated: 2026-12-22T02:47:05Z
---

***

**Source.**
[[distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/_index|Jiacheng Shi]],
[version 1.0.0](https://github.com/shijc25/erdos-132/blob/v1.0.0/Erdos132.lean#L85052-L85055),
`Erdos132.lean`, and
[the modular version](https://github.com/shijc25/erdos-132/blob/519fddb2469c379ae39587757c440c29cdd1ee7a/Solution.lean),
`Solution.lean`, `OMA.S_erdos_132.main`.

**Statement.** For a finite set $A$ in the Euclidean plane, form the
set of distances between distinct points. Keep those for which half the
number of ordered pairs at that distance is between $1$ and $|A|$,
inclusive. Let $r(A)$ count the retained distances and $f(n)$ be the
infimum in $\mathbb N$ of $r(A)$ over sets of cardinality $n$. The
declaration states both

$$
\forall A,\quad |A|\ge5\ \Longrightarrow\ r(A)\ge2,
\qquad
\lim_{n\to\infty} f(n)=+\infty.
$$

**Proof.** The two inputs are `Erdos132.First.erdos132_first` and
`OMA.S_erdos_132.tendsto_minRareCount_atTop`. In the modular version
they are in `Erdos132/Finite/S18Conclusion.lean`, line 5544, and
`Erdos132/Growth.lean`, line 7520. The latter supplies its conic sparsity
premise from `Erdos132.acute_noncircle_sparsity`. The NOTICE credits
YourFriendPollux for the definitions and statement and Tomasz Tarłowski
and sanchan for material adapted in the proofs.

**Read status.** Proof verified for the modular version. The
[[distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/evidence/verify/replay_receipt|kernel replay]]
of 22 December 2026 covers both inputs and their conjunction on Lean
`v4.36.0`. The
[[distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/evidence/verify/statement_fidelity/grade|graded statement review]]
checks all three targets in `Challenge.lean`. Swapping distinct points
shows that division by two counts unordered pairs exactly. Sets of every
size exist on a line, so the infimum of the natural counts is a minimum.
The single-file release was checked only for the statements in
`Erdos132.lean`, lines 77515, 85040 and 85052.

**Bears on.**

- [[../wiki/problems/distance_problems/E0132/_index|#132]]
  has both conjuncts. The corresponding
  paper statements are
  [[distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/theorem_1_1|Theorem 1.1]]
  and
  [[distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/theorem_1_2|Theorem 1.2]].
