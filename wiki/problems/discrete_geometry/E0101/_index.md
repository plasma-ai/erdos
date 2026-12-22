---
name: problems/discrete_geometry/E0101
title: Problem 101
desc: |
  Asks whether $n$ points in the plane, no five on a line, determine only
  $o(n^2)$ lines containing exactly four of them.
tags:
- Geometry
status: solved
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T00:40:59Z
---

# Problem 101

[[problems/discrete_geometry/_index|..]]

[[problems/discrete_geometry/E0101/claims/_index|claims/]]: The 6 claim pages of Problem 101, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Given $n$ points in $\mathbb{R}^2$, no five of which are on a
line, the number of lines containing four points is $o(n^2)$.

**Status.** Solved.
[[problems/discrete_geometry/E0101/claims/2026_12_15_tokengrinder|Tokengrinder's Lean theorem]]
for [[problems/discrete_geometry/E0588/_index|Problem 588]] gives the
bound by taking $k=4$. The other five claims remain pending.

**Source.** [erdosproblems.com/101](https://www.erdosproblems.com/101), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #101,
https://www.erdosproblems.com/101.

**References.**

- [BGS74] Burr, Stefan A. and Grünbaum, Branko and Sloane, N. J. A., The orchard
  problem. Geometriae Dedicata (1974), 397-424.
- [FuPa84] Füredi, Z. and Palásti, I., Arrangements of lines with a large number
  of triangles. Proc. Amer. Math. Soc. (1984), 561-566.
- [Gr76] Grünbaum, Branko, New views on some old questions of combinatorial
  geometry. Colloquio Internazionale sulle Teorie Combinatorie (Roma, 1973),
  Tomo I (1976), 451-468.
- [SoSt13] Solymosi, József and Stojaković, Miloš, Many collinear $k$-tuples
  with no $k+1$ collinear points. Discrete Comput. Geom. (2013), 811-820.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/101.lean).
[[../library/discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_101|Epoch AI]]
reports a Lean proof of this maximum bound. The submissions by
[[../library/discrete_geometry/soyo174_2026_erdos_problem_101_four_point_lines/solution|soyo174]]
and
[[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_101|ThVerg]]
claim Lean proofs of the same statement. JenW1N claims a more general
statement. Tokengrinder's proof covers every fixed $k\ge4$.

## Current assessment

Every four-point line uses six pairs, so the count is at most
$\binom n2/6$. The question is whether its ratio to $n^2$ tends to zero
uniformly over all admissible sets. A fixed power saving is impossible by
[[../library/discrete_geometry/solymosi_2013_many_collinear_k_tuples/theorem_1|Solymosi and Stojaković, Theorem 1]].

Epoch AI's submission of 10 December 2026 claims to exclude positive
quadratic density by representing four-point lines as concurrences in
a dual arrangement. The claims for
[[problems/discrete_geometry/E0102/_index|Problem 102]] would give the
same bound on lines through at least four points under any fixed cap
$K\ge4$ on collinearity.

The search of 20 December 2026 covered the cited papers and Lean
postings, Palomar, Conjectures.io and the erdosproblems.ai discussion.
The
[[problems/discrete_geometry/E0101/claims/2026_12_15_tokengrinder|accepted proof]]
applies to the maximum over all configurations, so the threshold in
the upper bound is independent of the point set. The other proofs were
read only for their statements and selected reductions.

## Known Results

- [Yi Yu](https://doi.org/10.5281/zenodo.24704109) claims constructions
  on $4N$ points with no five collinear and at least
  $c_0N^2\exp(-2\sqrt{2\log 2\,\log N})/\log N$ four-point lines for
  some $c_0>0$ and all large $N$. A
  [second note](https://doi.org/10.5281/zenodo.24765377) claims the
  little-$o$ upper bound for four-point lines containing distinct points
  $x,y,z$ with $y=(1-t)x+tz$ for $t$ in a fixed finite subset of
  $\mathbb R\setminus\{0,1\}$.
- [Jonathan Agustin](https://doi.org/10.5281/zenodo.25123475) claims
  that for fixed $k\ge1$, $d\ge2$ and primes $p>d$, lifting $k$ polynomial
  graphs over $\mathbb F_p$ by least nonnegative representatives gives only
  $O_{k,d}(p^{3/2})$ lines containing at least three points when all degrees
  lie between $2$ and $d$. This would exclude one family of counterexamples.
  These preprint bounds were read in the abstracts.
- [[problems/discrete_geometry/E0101/claims/2026_12_12_jenw1n|JenW1N]]
  claims the uniform bound for fixed $K$ in a submission for Problem 102.
  [[problems/discrete_geometry/E0101/claims/2026_12_12_soyo174|soyo174]]
  claims the $K=4$ result. The
  [[problems/discrete_geometry/E0101/claims/2026_12_12_planar_incidence_project|Planar incidence project]]
  claims the general bound in the real projective plane.
- [[problems/discrete_geometry/E0101/claims/2026_12_13_thrubwell|Thrubwell]]
  claims $o_K(n^2)$ collinear quadruples under the same cap, by applying
  a theorem on triples lying on cubics twice.
  [[problems/discrete_geometry/E0101/claims/2026_12_15_tokengrinder|Tokengrinder]]
  adapts Epoch AI's argument to prove the exactly-$k$ bound for
  [[problems/discrete_geometry/E0588/_index|Problem 588]], including
  $k=4$.

## Route analysis

The [[research/geometric_configuration_interfaces/rich_lines|Rich lines and
real-planar realization]] account records the following scope. The known lower
bound $n^{2-c/\sqrt{\log_2 n}}$ rules out a fixed power saving. Its ratio to
$n^2$ tends to zero, so that lower bound alone neither proves nor refutes the
proposed little-$o$ bound.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/discrete_geometry/burr_1974_orchard_problem/_index|burr_1974_orchard_problem]]
- [[../library/discrete_geometry/burr_1974_orchard_problem/theorem_1|burr_1974_orchard_problem / theorem_1]]
- [[../library/discrete_geometry/epoch_ai_2026_lean_open_problems_results/_index|epoch_ai_2026_lean_open_problems_results]]
- [[../library/discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_101|epoch_ai_2026_lean_open_problems_results / erdos_101]]
- [[../library/discrete_geometry/erdos_1984_research_problems/_index|erdos_1984_research_problems]]
- [[../library/discrete_geometry/erdos_1984_research_problems/conjecture_p101|erdos_1984_research_problems / conjecture_p101]]
- [[../library/discrete_geometry/jenw1n_2026_lean_proof_erdos_problem_102/_index|jenw1n_2026_lean_proof_erdos_problem_102]]
- [[../library/discrete_geometry/jenw1n_2026_lean_proof_erdos_problem_102/target|jenw1n_2026_lean_proof_erdos_problem_102 / target]]
- [[../library/discrete_geometry/solymosi_2013_many_collinear_k_tuples/_index|solymosi_2013_many_collinear_k_tuples]]
- [[../library/discrete_geometry/solymosi_2013_many_collinear_k_tuples/theorem_1|solymosi_2013_many_collinear_k_tuples / theorem_1]]
- [[../library/discrete_geometry/soyo174_2026_erdos_problem_101_four_point_lines/_index|soyo174_2026_erdos_problem_101_four_point_lines]]
- [[../library/discrete_geometry/soyo174_2026_erdos_problem_101_four_point_lines/solution|soyo174_2026_erdos_problem_101_four_point_lines / solution]]
- [[../library/discrete_geometry/thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey/_index|thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey]]
- [[../library/discrete_geometry/thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey/corollary_1_1|thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey / corollary_1_1]]
- [[../library/discrete_geometry/thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey/main_theorem|thrubwell_2026_collinear_triples_cubic_curves_visibility_ramsey / main_theorem]]
- [[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/_index|thverg_2026_erdos_101_102_104_588_655_lean]]
- [[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_101|thverg_2026_erdos_101_102_104_588_655_lean / erdos_101]]
- [[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/theorem_1_1|thverg_2026_erdos_101_102_104_588_655_lean / theorem_1_1]]
- [[../library/discrete_geometry/tokengrinder_2026_erdos_588/_index|tokengrinder_2026_erdos_588]]
- [[../library/discrete_geometry/tokengrinder_2026_erdos_588/erdos_588|tokengrinder_2026_erdos_588 / erdos_588]]

<!-- END problem library links -->
