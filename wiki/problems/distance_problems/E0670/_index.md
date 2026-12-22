---
name: problems/distance_problems/E0670
title: Problem 670
desc: |
  For arbitrarily large $n$, John Tripodo constructs $n$ points in
  $\mathbb R^{29}$ whose pairwise distances differ by at least $1$
  and whose diameter is below $(499/500)n^2$.
tags:
- Geometry
- Distances
status: solved
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T02:46:57Z
---

# Problem 670

[[problems/distance_problems/_index|..]]

[[problems/distance_problems/E0670/claims/_index|claims/]]: The 3 claim pages of Problem 670, one per claimant's result; the problem's
standing derives from them.

***

**Statement.** Let $A\subseteq \mathbb{R}^d$ be a set of $n$ points such that
all pairwise distances differ by at least $1$. Is the diameter of $A$ at least
$(1+o(1))n^2$?

**Formulation.** erdosproblems.com reads the question as asking whether, in
every fixed dimension $d$, the diameter is at least $(1+o(1))n^2$, with the
$o(1)$ term tending to $0$ as $n\to\infty$, possibly at a rate depending on $d$.
A counterexample in any one fixed dimension suffices. Erdős [Er97f, p. 6]
calls the conjecture independent of the dimension, which also admits a
reading uniform in $d$. He reports the case of the line as settled.
Ho [Ho26, Remark 9] listed the fixed cases $d\ge2$ as open.

**Status.** No.
[[problems/distance_problems/E0670/claims/2026_10_12_tripodo|John Tripodo]]
constructs sets of arbitrarily large cardinality $n$ in $\mathbb R^{29}$
with separated distances and diameter strictly below $(499/500)n^2$.

**Source.** [erdosproblems.com/670](https://www.erdosproblems.com/670), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #670,
https://www.erdosproblems.com/670.

**References.**

- [Er97f] Erdős, Paul, Some unsolved problems. Combinatorics, geometry and
  probability (Cambridge, 1993) (1997), 1-10.
  [[../library/extremal_graph_theory/erdos_1997_some_unsolved_problems/_index|Source card]].
- [Ho26] [[../library/distance_problems/ho_2026_erdos_s_diameter_conjecture_separated_distances/_index|B. S. Ho, Erdős's diameter conjecture for separated distances fails in high dimensions]].
  arXiv:2604.15305 (2026).

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/2f91d251c07fbbaf9435166d47c11e884a08a6cf/FormalConjectures/ErdosProblems/670.lean).
Tripodo proves both the
[[../library/distance_problems/tripodo_2026_erdos_670_r29/erdos_670_variants_tripodo|bound in dimension 29]]
and
[[../library/distance_problems/tripodo_2026_erdos_670_r29/erdos_670|the negation of the fixed-dimension statement]]
in Lean. His separate
[[problems/distance_problems/E0670/claims/2026_12_01_tripodo|five-dimensional development]]
states two grid bounds.

## Current assessment

At $d=29$ the conjecture would require diameter at least $(999/1000)n^2$
for all sufficiently large $n$. Tripodo chooses a large prime $p$ and
constructs six clusters of $\lfloor(p-1)/6\rfloor$ points each. The total
size can exceed any proposed cutoff, and $499/500<999/1000$. Appending
zero coordinates preserves every distance, so the conjecture fails for
every fixed $d\ge29$.

For $n\ge3$ each distance is at least $1$ by comparison with the two
distances from a third point. Since the $\binom n2$ distances differ by
at least $1$, the diameter is at least $\binom n2$.
[[problems/distance_problems/E0670/claims/1997_05_22_erdos|Erdős]]
claims the stronger conjectured lower bound for $d=1$. Tripodo's
[[problems/distance_problems/E0670/claims/2026_12_01_tripodo|five-dimensional claim]]
would extend the disproof to every fixed $d\ge5$. Dimensions two through
four remain open.

## Known Results

Ho [Ho26] (arXiv:2604.15305, 16 April 2026; its version 2, of 23 October 2026,
says that the paper is to appear in Discrete & Computational Geometry)
constructs, for every prime power $q$, a set of $n=q+1$ points in
$\mathbb R^{q^2+q}=\mathbb R^{n^2-n}$ whose pairwise distances differ by at
least $1$ and whose diameter is at most $(1-1/\pi^2+o(1))n^2\approx0.8987n^2$.
The paper states that GPT-5.4 Pro was used to discover the construction and
that Harmonic Aristotle, with some assistance from GPT-5.4 Pro, formalized the
proof in Lean 4; the formalization is at <https://github.com/boonsuan/erdos670>,
and this corpus has not built it. The result refutes the reading uniform in
$d$. The
[[research/distance_multiplicity_interfaces/dimension|dimension analysis]]
argues that Ho's $n$ points are affinely independent, so even an
isometric copy needs dimension at least $n-1$. This construction leaves
the fixed-dimension question untreated.

In five dimensions Tripodo's
[[../library/distance_problems/tripodo_2026_separated_euclidean_distances_five_dimensions/theorem_1|Theorem 1]]
claims the smaller coefficient $0.85182$ for every sufficiently large
cardinality. His
[[../library/distance_problems/tripodo_2026_separated_euclidean_distances_five_dimensions/theorem_2|Theorem 2]]
claims diameter at most $0.85369n^2$ and $0.996n^2$ on grids of mesh
$10^{-6}$ and $1/27$, respectively. Each bound would suffice on its own.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/distance_problems/ho_2026_erdos_s_diameter_conjecture_separated_distances/_index|ho_2026_erdos_s_diameter_conjecture_separated_distances]]
- [[../library/distance_problems/tripodo_2026_erdos_670_r29/_index|tripodo_2026_erdos_670_r29]]
- [[../library/distance_problems/tripodo_2026_erdos_670_r29/erdos_670|tripodo_2026_erdos_670_r29 / erdos_670]]
- [[../library/distance_problems/tripodo_2026_erdos_670_r29/erdos_670_variants_tripodo|tripodo_2026_erdos_670_r29 / erdos_670_variants_tripodo]]
- [[../library/distance_problems/tripodo_2026_separated_euclidean_distances_five_dimensions/_index|tripodo_2026_separated_euclidean_distances_five_dimensions]]
- [[../library/distance_problems/tripodo_2026_separated_euclidean_distances_five_dimensions/theorem_1|tripodo_2026_separated_euclidean_distances_five_dimensions / theorem_1]]
- [[../library/distance_problems/tripodo_2026_separated_euclidean_distances_five_dimensions/theorem_2|tripodo_2026_separated_euclidean_distances_five_dimensions / theorem_2]]
- [[../library/extremal_graph_theory/erdos_1997_some_unsolved_problems/_index|erdos_1997_some_unsolved_problems]]

<!-- END problem library links -->
