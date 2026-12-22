---
name: problems/analysis/E1038
title: Problem 1038
desc: |
  Asks for the infimum and supremum of the measure of
  $\{x\in\mathbb{R}:\lvert f(x)\rvert<1\}$ over non-constant monic real
  polynomials $f$ with all roots in $[-1,1]$.
tags:
- Analysis
parts:
- infimum
- supremum
status: solved
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:32:36Z
---

# Problem 1038

[[problems/analysis/_index|..]]

[[problems/analysis/E1038/claims/_index|claims/]]: The 7 claim pages of Problem 1038, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Determine the infimum and supremum of

$$
\lvert \{ x\in \mathbb{R} : \lvert f(x)\rvert < 1\}\rvert
$$

as $f\in \mathbb{R}[x]$ ranges over all non-constant monic polynomials, all of
whose roots are real and in the interval $[-1,1]$.

**Status.** [[problems/analysis/E1038/claims/2026_07_15_darvas_peng_tao|Darvas, Peng and Runzhou Tao]]
proved that the infimum is
$D\approx1.834430475762661711090753635125$, defined exactly by
[[../library/analysis/darvas_2026_solution_problem_erdos_herzog_piranian/theorem_1_1|three contact equations]].
[[problems/analysis/E1038/claims/1966_01_01_elbert|Elbert]]
proved the upper bound $2\sqrt2$, attained by $x^2-1$.

**Source.** [erdosproblems.com/1038](https://www.erdosproblems.com/1038),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1038,
https://www.erdosproblems.com/1038.

**References.**

- [EHP58] Erdős, P. and Herzog, F. and Piranian, G., Metric properties of
  polynomials. J. Analyse Math. (1958), 125-148.
- [Po61] Pommerenke, Ch., On metric properties of complex polynomials. Michigan
  Math. J. 8 (1961), no. 2, 97--115, doi:10.1307/mmj/1028998561; Theorem 5,
  printed p. 101 (real zeros in $[-2,2]$); Theorem 10(a), p. 106. Library home:
  [[../library/analysis/pommerenke_1961_metric_properties_complex_polynomials/_index|pommerenke_1961_metric_properties_complex_polynomials]];
  result page
  [[../library/analysis/pommerenke_1961_metric_properties_complex_polynomials/theorem_10|theorem_10]].
- [El68] Á. Elbert,
  [[../library/analysis/elbert_1968_uber_eine_vermutung_von_erdos_betreffs_polynome_ii/_index|Über eine Vermutung von Erdős betreffs Polynome, II]],
  Studia Sci. Math. Hungar. 3 (1968), 299–324.
- [Ta25] Terence Tao,
  [[../library/analysis/tao_2025_superlevel_sets_logarithmic_potentials/_index|Superlevel sets of logarithmic potentials]],
  27 December 2025.
- [DPT26] Tamás Darvas, Binghui Peng and Runzhou Tao,
  [[../library/analysis/darvas_2026_solution_problem_erdos_herzog_piranian/_index|A solution to a problem of Erdős–Herzog–Piranian]],
  20 July 2026 edition, Theorem 1.1.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1038.lean).
[[problems/analysis/E1038/claims/2026_07_14_wang|Wang's development]]
claims both extremal values. The
[[problems/analysis/E1038/claims/2026_12_05_umaru|development by Umaru]]
claims the lower bound $229/125$.

## Current assessment

The outer bars denote Lebesgue measure on the real line. All positive
degrees are allowed, and roots count with multiplicity. Write
$E_f=\{x\in\mathbb R:|f(x)|<1\}$.

**Infimum.** Give each of the $n$ roots mass $1/n$. The resulting
probability $\mu$ has logarithmic potential
$U_\mu(x)=-\log|f(x)|/n$, so $E_f=\{x:U_\mu(x)>0\}$. Darvas, Peng
and Tao show that passing to all Borel probabilities on $[-1,1]$
preserves the infimum. Weak approximation by root measures alone
can miss an interval on which the potential vanishes. A small
perturbation before approximation handles this case.

For the lower bound, a finite atomic counterexample would yield a
probability $\lambda$ with nonnegative potential on $[-1,1]$ but
$\int U_\mu\,d\lambda<0$, contradicting symmetry of the logarithmic
kernel. The sharp example among probability measures has one atom
at $-1$ and a density on an interval ending at $1$. Its potential is
positive on a single interval of length $D$. The
[[../library/analysis/darvas_2026_solution_problem_erdos_herzog_piranian/theorem_1_1|exact value]]
satisfies

$$
1.834430475762661711090753635124783
< D <
1.834430475762661711090753635124789.
$$

The 30-place value above is rounded. Attainment by a polynomial
and uniqueness of the minimizing measure are separate questions.

**Supremum.** Erdős, Herzog and Piranian proved the bound when
each root is $1$ or $-1$ and conjectured it for the whole class.
[[../library/analysis/elbert_1968_uber_eine_vermutung_von_erdos_betreffs_polynome_ii/main_theorem|Elbert's theorem]]
bounds the length for $|f|\le1$ in every degree. Passing to the
strict set removes finitely many points. For $f=(x^2-1)^m$,
$m\ge1$, the strict set is $(-\sqrt2,0)\cup(0,\sqrt2)$.

**Other claims.** [[problems/analysis/E1038/claims/2025_12_21_tao|Terence Tao]]
claims a separate proof of the supremum. His 27 December note
also gives reductions and a candidate for the infimum.
[[problems/analysis/E1038/claims/2026_07_14_wang|Shouqiao Wang]]
and [[problems/analysis/E1038/claims/2026_08_24_budala|Cristian Budala]]
claim the same infimum and that no polynomial attains it. Wang uses
a rearrangement on the circle and Budala a quantile comparison.

[[problems/analysis/E1038/claims/2026_09_03_toledo|Carlos Toledo]]
claims a lower bound of $1.828$ assuming a normalization and a
selection rule. His example giving an upper bound of $1.8344304971959906$
concerns probability measures. His paper does not transfer that
example to polynomials.
[[problems/analysis/E1038/claims/2026_12_05_umaru|Nakamoto Umaru]]
claims $229/125=1.832$ for every admissible polynomial by reflection
and two stages of numerical estimates formalized in Lean.

Pommerenke's theorem [Po61] concerns the variant with roots in
$[-2,2]$, where the infimum is $0$.

## Known Results

- [[../library/polynomials/erdos_1958_metric_properties_polynomials/theorem_1|Erdős, Herzog and Piranian, Theorem 1]]
  gives a lower bound of $\sqrt2$ by reflecting the roots if necessary
  to make their centroid nonnegative.
- [[../library/analysis/elbert_1968_uber_eine_vermutung_von_erdos_betreffs_polynome_ii/main_theorem|Elbert, Part II, (0.1)]]
  gives the supremum $2\sqrt2$.
- [[../library/analysis/darvas_2026_solution_problem_erdos_herzog_piranian/theorem_1_1|Darvas, Peng and Tao, Theorem 1.1]]
  gives the infimum $D$ for both polynomials and measures.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/analysis/darvas_2026_solution_problem_erdos_herzog_piranian/_index|darvas_2026_solution_problem_erdos_herzog_piranian]]
- [[../library/analysis/darvas_2026_solution_problem_erdos_herzog_piranian/theorem_1_1|darvas_2026_solution_problem_erdos_herzog_piranian / theorem_1_1]]
- [[../library/analysis/elbert_1968_uber_eine_vermutung_von_erdos_betreffs_polynome_ii/_index|elbert_1968_uber_eine_vermutung_von_erdos_betreffs_polynome_ii]]
- [[../library/analysis/elbert_1968_uber_eine_vermutung_von_erdos_betreffs_polynome_ii/main_theorem|elbert_1968_uber_eine_vermutung_von_erdos_betreffs_polynome_ii / main_theorem]]
- [[../library/analysis/pommerenke_1961_metric_properties_complex_polynomials/_index|pommerenke_1961_metric_properties_complex_polynomials]]
- [[../library/analysis/pommerenke_1961_metric_properties_complex_polynomials/theorem_10|pommerenke_1961_metric_properties_complex_polynomials / theorem_10]]
- [[../library/analysis/tao_2025_superlevel_sets_logarithmic_potentials/_index|tao_2025_superlevel_sets_logarithmic_potentials]]
- [[../library/analysis/tao_2025_superlevel_sets_logarithmic_potentials/lemma_3_2|tao_2025_superlevel_sets_logarithmic_potentials / lemma_3_2]]
- [[../library/analysis/toledo_2026_certified_bounds_erdos_problem_1038_tail_free_forcing_argument/_index|toledo_2026_certified_bounds_erdos_problem_1038_tail_free_forcing_argument]]
- [[../library/analysis/toledo_2026_certified_bounds_erdos_problem_1038_tail_free_forcing_argument/theorem_1|toledo_2026_certified_bounds_erdos_problem_1038_tail_free_forcing_argument / theorem_1]]
- [[../library/analysis/toledo_2026_certified_bounds_erdos_problem_1038_tail_free_forcing_argument/theorem_4|toledo_2026_certified_bounds_erdos_problem_1038_tail_free_forcing_argument / theorem_4]]
- [[../library/analysis/umaru_2026_certified_lower_bound_erdos_problem_1038/_index|umaru_2026_certified_lower_bound_erdos_problem_1038]]
- [[../library/analysis/umaru_2026_certified_lower_bound_erdos_problem_1038/inf_lower_bound|umaru_2026_certified_lower_bound_erdos_problem_1038 / inf_lower_bound]]
- [[../library/analysis/umaru_2026_certified_lower_bound_erdos_problem_1038/sublevel_measure_lower_bound|umaru_2026_certified_lower_bound_erdos_problem_1038 / sublevel_measure_lower_bound]]
- [[../library/polynomials/erdos_1958_metric_properties_polynomials/_index|erdos_1958_metric_properties_polynomials]]
- [[../library/polynomials/erdos_1958_metric_properties_polynomials/problem_1|erdos_1958_metric_properties_polynomials / problem_1]]
- [[../library/polynomials/erdos_1958_metric_properties_polynomials/theorem_1|erdos_1958_metric_properties_polynomials / theorem_1]]
- [[../library/polynomials/erdos_1958_metric_properties_polynomials/theorem_2|erdos_1958_metric_properties_polynomials / theorem_2]]
- [[../library/polynomials/erdos_1958_metric_properties_polynomials/theorem_3|erdos_1958_metric_properties_polynomials / theorem_3]]
- [[../library/polynomials/wang_2026_proposed_complete_solution_erdos_problem_1038/_index|wang_2026_proposed_complete_solution_erdos_problem_1038]]

<!-- END problem library links -->
