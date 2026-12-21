---
name: problems/discrete_geometry/E0588
title: Problem 588
desc: |
  Asks whether, for $k\ge4$, $n$ points in the plane with no $k+1$ on a line
  determine only $o(n^2)$ lines through $k$ points.
tags:
- Geometry
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:34:48Z
---

# Problem 588

[[problems/discrete_geometry/_index|..]]

[[problems/discrete_geometry/E0588/claims/_index|claims/]]: The 4 claim pages of Problem 588, one per claimant's result. The
problem's standing derives from them.

***

**Statement.** Let $f_k(n)$ be minimal such that if $n$ points in $\mathbb{R}^2$
have no $k+1$ points on a line then there must be at most $f_k(n)$ many lines
containing at least $k$ points. Is it true that

$$
f_k(n)=o(n^2)
$$

for $k\geq 4$?

**Status.** JenW1N, the Planar incidence project, Nempnett Thrubwell
and Tokengrinder claim results giving affirmative answers for every fixed
$k\ge4$. Solymosi and Stojaković's lower bound rules out any fixed power
saving over $n^2$.

**Source.** [erdosproblems.com/588](https://www.erdosproblems.com/588), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #588,
https://www.erdosproblems.com/588.

**References.**

- [BGS74] Burr, Stefan A. and Grünbaum, Branko and Sloane, N. J. A., The orchard
  problem. Geometriae Dedicata (1974), 397-424.
- [FuPa84] Füredi, Z. and Palásti, I., Arrangements of lines with a large number
  of triangles. Proc. Amer. Math. Soc. (1984), 561-566.
- [Gr76] Grünbaum, Branko, New views on some old questions of combinatorial
  geometry. Colloquio Internazionale sulle Teorie Combinatorie (Roma, 1973),
  Tomo I (1976), 451-468.
- [Ka63] F. Kárteszi, Sylvester egy tételéről és Erdős egy sejtéséről.
  Matematikai Lapok (1963), 3-10.
- [SoSt13] Solymosi, József and Stojaković, Miloš, Many collinear $k$-tuples
  with no $k+1$ collinear points. Discrete Comput. Geom. (2013), 811-820.

**Formalization.** The
[Formal Conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/588.lean)
uses exactly $k$ points per counted line. ThVerg's
[[problems/discrete_geometry/E0588/claims/2026_12_12_planar_incidence_project|Lean submission]]
targets this type. Tokengrinder's
[[problems/discrete_geometry/E0588/claims/2026_12_15_tokengrinder|Lean development]]
states the same bound using the extracted definitions. The Lean target of
[[problems/discrete_geometry/E0588/claims/2026_12_12_jenw1n|JenW1N's submission]]
is the qualitative question in Problem 102.

## Current assessment

The collinearity restriction makes every counted line contain exactly
$k$ points. The question fixes $k$ before taking $n$ to infinity. Counting
pairs gives $f_k(n)\le n(n-1)/(k(k-1))$. The difficulty is to save a
factor tending to infinity with $n$ even when $k$ is fixed.

JenW1N and the Planar incidence project claim a bound on all lines with
at least four points under any fixed cap on collinearity. Thrubwell
claims a bound on all collinear four-tuples under the same restriction.
Either bound would suffice since distinct lines through $k\ge4$ points
supply distinct four-tuples. Tokengrinder claims to extend the argument for
[[problems/discrete_geometry/E0101/_index|Problem 101]] by keeping four
marked points on each line while allowing up to $k$ points on the line.

The December 2026 sources examined on 2026-12-20 include Conjectures.io's
review, ThVerg's and Tokengrinder's Lean submissions, the companion
draft, the Hexagon preprint and Palomar's record. The proofs have not
been independently checked here.

## Known results

Solymosi and Stojaković [SoSt13],
[[../library/discrete_geometry/solymosi_2013_many_collinear_k_tuples/theorem_1|Theorem 1]],
give $f_k(n)>n^{2-c/\sqrt{\log_2 n}}$ for all sufficiently large $n$,
where $c=2\log_2(4k+9)$. Yi Yu's
[restricted estimate](https://zenodo.org/records/24765377) concerns only
lines containing a triple of distinct points $x,y,z$ with
$y=(1-t)x+tz$ for $t$ in a prescribed finite list.

The qualitative upper bounds follow from claims by
[[problems/discrete_geometry/E0588/claims/2026_12_12_jenw1n|JenW1N]]
and the
[[problems/discrete_geometry/E0588/claims/2026_12_12_planar_incidence_project|Planar incidence project]]
on 12 December 2026,
[[problems/discrete_geometry/E0588/claims/2026_12_13_thrubwell|Thrubwell]]
on 13 December and
[[problems/discrete_geometry/E0588/claims/2026_12_15_tokengrinder|Tokengrinder]]
on 15 December.

## Route analysis

The [[research/geometric_configuration_interfaces/rich_lines|Rich lines and
real-planar realization]] account records the following scope. For each fixed
$k\ge4$, the known $n^{2-o(1)}$ lower bound rules out a fixed power saving. The
displayed lower bound divided by $n^2$ tends to zero; the actual construction
count is not thereby proved to have vanishing density.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/discrete_geometry/burr_1974_orchard_problem/_index|burr_1974_orchard_problem]]
- [[../library/discrete_geometry/burr_1974_orchard_problem/theorem_1|burr_1974_orchard_problem / theorem_1]]
- [[../library/discrete_geometry/erdos_1984_research_problems/_index|erdos_1984_research_problems]]
- [[../library/discrete_geometry/erdos_1984_research_problems/conjecture_p101|erdos_1984_research_problems / conjecture_p101]]
- [[../library/discrete_geometry/jenw1n_2026_lean_proof_erdos_problem_102/_index|jenw1n_2026_lean_proof_erdos_problem_102]]
- [[../library/discrete_geometry/jenw1n_2026_lean_proof_erdos_problem_102/target|jenw1n_2026_lean_proof_erdos_problem_102 / target]]
- [[../library/discrete_geometry/solymosi_2013_many_collinear_k_tuples/_index|solymosi_2013_many_collinear_k_tuples]]
- [[../library/discrete_geometry/solymosi_2013_many_collinear_k_tuples/theorem_1|solymosi_2013_many_collinear_k_tuples / theorem_1]]
- [[../library/discrete_geometry/thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey/_index|thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey]]
- [[../library/discrete_geometry/thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey/corollary_1_1|thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey / corollary_1_1]]
- [[../library/discrete_geometry/thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey/main_theorem|thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey / main_theorem]]
- [[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/_index|thverg_2026_erdos_101_102_104_588_655_lean]]
- [[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_588|thverg_2026_erdos_101_102_104_588_655_lean / erdos_588]]
- [[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/theorem_1_1|thverg_2026_erdos_101_102_104_588_655_lean / theorem_1_1]]
- [[../library/discrete_geometry/tokengrinder_2026_erdos_588/_index|tokengrinder_2026_erdos_588]]
- [[../library/discrete_geometry/tokengrinder_2026_erdos_588/erdos_588|tokengrinder_2026_erdos_588 / erdos_588]]

<!-- END problem library links -->
