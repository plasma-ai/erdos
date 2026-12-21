---
name: problems/extremal_graph_theory/E0805
title: Problem 805
desc: |
  Asks for which functions $g(n)$ there is a graph on $n$ vertices in which
  every induced subgraph on $g(n)$ vertices has a clique and an independent set
  of size $\log n$.
tags:
- Graph theory
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T04:32:30Z
---

# Problem 805

[[problems/extremal_graph_theory/_index|..]]

[[problems/extremal_graph_theory/E0805/claims/_index|claims/]]: The 3 claim pages of Problem 805, one per claimant's result. The
problem's standing derives from them.

***

**Statement.** For which functions $g(n)$ with $n>g(n)\geq (\log n)^2$ is there
a graph on $n$ vertices in which every induced subgraph on $g(n)$ vertices
contains a clique of size $\geq \log n$ and an independent set of size $\geq
\log n$?

In particular, is there such a graph for $g(n)=(\log n)^3$?

**Status.**
[[problems/extremal_graph_theory/E0805/claims/2026_11_26_balogh_bucic_luo_methuku|Balogh, Bucić, Luo and Methuku]]
claim a negative answer for $g(n)=(\log n)^3$. Their December bounds
would exclude every fixed power of $\log n$. The general question of
which functions suffice remains open.

**Source.** [erdosproblems.com/805](https://www.erdosproblems.com/805), accessed
2026-09-10. Cite as: T. F. Bloom, Erdős Problem #805,
https://www.erdosproblems.com/805.

**References.**

- [ABS21] Alon, Noga and Bucić, Matija and Sudakov, Benny, Large cliques and
  independent sets all over the place. Proc. Amer. Math. Soc. (2021), 3145-3157.
- [AlSu07] Alon, Noga and Sudakov, Benny, On graphs with subgraphs having large
  independence numbers. J. Graph Theory (2007), 149-157.
- [Er91] Erdős, P., Problems and results in combinatorial analysis and
  combinatorial number theory. Graph theory, combinatorics, and applications,
  Vol. 1 (Kalamazoo, MI, 1988), Wiley (1991), 397--406. The erdosproblems.com
  source for the problem; [AlSu07] (its [3]) and [ABS21] (its [13]) cite it for
  the question.

**Formalization.** The
[[../library/extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/_index|Lean development]]
of Balogh, Bucić, Luo and Methuku states the two-sided estimates and
both logarithm conventions for the nonexistence results.

## Current assessment

The erdosproblems.com formulation asks for a suitable graph on $n$ vertices such
that every subset of size $g(n)$ contains **both** a clique and an independent
set of the required logarithmic size. These are two requirements on the same
subset; disjointness is not required. erdosproblems.com credits the question to
Erdős and Hajnal ([Er91]) and reports their belief that no such graph exists
when $g(n)=(\log n)^3$. Alon and Sudakov record this as their conjecture.

Write $m(n)$ for the smallest feasible subset size with target
$\lceil\log_2 n\rceil$. The
[[../library/extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/theorem_1_november|November bound]]
of Balogh, Bucić, Luo and Methuku would put $m(n)$ above the cubic
threshold. Their
[[../library/extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/theorem_1_december|December argument]]
samples vertices along a binary tree to find large sets missing one of
the required structures. For the upper bound the authors describe a
construction by duplicating vertices and randomly reversing adjacencies.

The
[[../library/extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/erdos|base-two corollary]]
states the cubic obstruction directly. The
[[../library/extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/alon_sudakov|natural-logarithm corollary]]
would rule out even $\lceil(\ln n)^{100}\rceil$ vertices with target
$\lceil\ln n\rceil$. This implies the cubic obstruction since every set of
the larger size contains a set of the smaller size, for large $n$.

The September 2026 search covered primary arXiv papers, author pages,
institutional records and announcements. The Lean statements, proof
outlines and registry reports were read on 2026-12-20. No proof was
rebuilt or replayed here.

The 2007 obstruction and the 2021 construction are published results, each a
refereed partial claim on its own page:
[[problems/extremal_graph_theory/E0805/claims/2007_06_27_alon_sudakov|Alon and Sudakov]]
and
[[problems/extremal_graph_theory/E0805/claims/2020_04_09_alon_bucic_sudakov|Alon, Bucić and Sudakov]].
The corpus has not reconstructed either proof.

## Known Results

[[../library/extremal_graph_theory/alon_2007_graphs_subgraphs_having_large_independence_numbers/_index|Alon and Sudakov]]
show that for some absolute $c>0$ and all sufficiently large $n$, no
such graph exists with

$$
g(n)=c\frac{(\ln n)^3}{\ln\ln n}
$$

and required clique and independent-set sizes at least $\ln n$.
This is the Ramsey-type consequence stated on p. 2 and derived from
Theorem 2.2 in the concluding claim on p. 7 of arXiv:0706.4099v1;
the published introduction states it on p. 151. The source uses natural
logarithms and suppresses immaterial integer roundings. The obstruction
is below $(\ln n)^3$ and does not give nonexistence at that proposed
threshold. Its derivation uses the local-independence estimates behind
[[problems/extremal_graph_theory/E0804/_index|#804]], whose separate disproof
does not transfer to this question.

For the positive direction, let $m_G(k)$ denote the smallest threshold
such that every vertex subset of at least that size contains a clique
and an independent set each of size at least $k$.
[[../library/extremal_graph_theory/alon_2021_large_cliques_independent_sets_all_over/theorem_1|Alon, Bucić and Sudakov's Theorem 1]]
gives, for every sufficiently large integer $n$, an $n$-vertex graph $G$
with

$$
m_G(\log_2 n)
\le 2^{2^{(\log_2\log_2 n)^{1/2+o(1)}}}.
$$

This is the published theorem on p. 3147 of *Proceedings of the American
Mathematical Society* **149** (2021), 3145–3157,
[DOI 10.1090/proc/15323](https://doi.org/10.1090/proc/15323), published
electronically 14 May 2021. That paper uses base-2 logarithms and permits
real thresholds, interpreted by cardinality inequalities. Its required
size $\log_2 n$ also exceeds $\ln n$, so the construction supplies a
sufficient threshold for the natural-logarithm convention too. The
displayed upper bound is larger than every fixed power of $\log n$;
it therefore does not establish the requested $(\log n)^3$ case.

Let $L=\log_2 n$. The
[[problems/extremal_graph_theory/E0805/claims/2026_11_26_balogh_bucic_luo_methuku|November 2026 claim]]
is that for each fixed $\epsilon>0$ and all sufficiently large $n$,

$$
\frac{L^{7/2}}{(\log_2 L)^{24}}<m(n)
\le 2^{(9/2+\epsilon)(\log_2 L)^2}.
$$

For the same $m(n)$ the authors' December version claims that for some
absolute $c,C>0$ and all sufficiently large $n$,

$$
c\frac{(\ln\ln n)^2}{\ln\ln\ln n}\le\ln m(n)\le C(\ln\ln n)^2.
$$

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/extremal_graph_theory/alon_2007_graphs_subgraphs_having_large_independence_numbers/_index|alon_2007_graphs_subgraphs_having_large_independence_numbers]]
- [[../library/extremal_graph_theory/alon_2021_large_cliques_independent_sets_all_over/_index|alon_2021_large_cliques_independent_sets_all_over]]
- [[../library/extremal_graph_theory/alon_2021_large_cliques_independent_sets_all_over/proposition_3|alon_2021_large_cliques_independent_sets_all_over / proposition_3]]
- [[../library/extremal_graph_theory/alon_2021_large_cliques_independent_sets_all_over/theorem_1|alon_2021_large_cliques_independent_sets_all_over / theorem_1]]
- [[../library/extremal_graph_theory/alon_2021_large_cliques_independent_sets_all_over/theorem_2|alon_2021_large_cliques_independent_sets_all_over / theorem_2]]
- [[../library/extremal_graph_theory/alon_2021_large_cliques_independent_sets_all_over/theorem_8|alon_2021_large_cliques_independent_sets_all_over / theorem_8]]
- [[../library/extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/_index|balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs]]
- [[../library/extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/alon_sudakov|balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs / alon_sudakov]]
- [[../library/extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/erdos|balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs / erdos]]
- [[../library/extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/theorem_1_december|balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs / theorem_1_december]]
- [[../library/extremal_graph_theory/balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs/theorem_1_november|balogh_et_al_2026_upper_lower_bounds_locally_ramsey_graphs / theorem_1_november]]

<!-- END problem library links -->
