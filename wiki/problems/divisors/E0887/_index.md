---
name: problems/divisors/E0887
title: Problem 887
desc: |
  Asks whether there is an absolute constant $K$ such that, for every $C>0$,
  every large $n$ has at most $K$ divisors in $(n^{1/2},n^{1/2}+Cn^{1/4})$.
tags:
- Number theory
- Divisors
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:37:39Z
---

# Problem 887

[[problems/divisors/_index|..]]

[[problems/divisors/E0887/claims/_index|claims/]]: The 8 claim pages of Problem 887, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Is there an absolute constant $K$ such that, for every $C>0$, if
$n$ is sufficiently large then $n$ has at most $K$ divisors in
$(n^{1/2},n^{1/2}+C n^{1/4})$.

**Status.** [[problems/divisors/E0887/claims/2026_06_11_koch|Jarek Koch]]
claims that $K=4$ works.
[[problems/divisors/E0887/claims/2026_12_12_liu|Peilin Liu]] and
[[problems/divisors/E0887/claims/2026_12_12_guillabert|Max Guillabert]]
claim an absolute bound.
[[problems/divisors/E0887/claims/2026_12_13_bowes|Christopher Bowes]] and
[[problems/divisors/E0887/claims/2026_12_14_teruhashisama|Teruhashisama]]
claim that the least such bound is five, in conflict with Koch's value.
[[problems/divisors/E0887/claims/2026_12_16_radomskii|Artyom Radomskii's divisor estimate]]
would also give an absolute bound.

**Source.** [erdosproblems.com/887](https://www.erdosproblems.com/887), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #887,
https://www.erdosproblems.com/887.

**References.**

- [Ch14] Chan, Tsz Ho, Factors of a perfect square. Acta Arith. (2014), 141-143.
- [Ch15] Chan, Tsz Ho, Factors of almost squares and lattice points on circles.
  Int. J. Number Theory (2015), 1701-1708.
- [ErRo97] Erdős, Paul and Rosenfeld, Moshe, The factor-difference set of
  integers. Acta Arith. (1997), 353-359.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/887.lean).
Part (ii) asks the question here. Liu and Guillabert state the existence
claim in Lean. The developments of Bowes and Teruhashisama also state
sharpness at five. Koch's Lean result assumes a reconstruction hypothesis.

## Current assessment

The claims agree on existence. They differ over the least possible $K$.
[[../library/divisors/koch_2026_eventual_four_divisor_bound_erdos_problem_887/corollary_1_2|Koch's Corollary 1.2]]
claims to exclude five divisors for large $n$ by analyzing the ten ratios
of five divisors. A single fixed $C$ with arbitrarily large five-divisor
examples would contradict that claim.

For existence, any one exponent $0<\epsilon<1/4$ in
[[problems/divisors/E0886/_index|Problem 886]] suffices.
[[../library/number_theory/liu_2026_number_theory_notes/erdos_887|Liu's Corollary 3]]
takes $\epsilon=1/8$, since $Cn^{1/4}\le n^{3/8}$ for $n\ge C^8$.
[[../library/divisors/guillabert_2026_crx_erdos_887/erdos_887_parts_ii|Guillabert]]
uses $\epsilon=1/5$ and $n\ge C^{20}$ in addition to the threshold of
his divisor estimate. Liu's fixed-exponent argument also applies to
[[../library/divisors/radomskii_2026_lattice_points_short_arcs_divisors_short_intervals/corollary_1_3|Radomskii's Corollary 1.3]].
All three estimates use OpenAI's unrefereed work on Vojta's conjecture.

For the value of $K$,
[[../library/divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/theorem_1|Bowes]]
and
[[../library/divisors/teruhashisama_2026_five_divisors_near_square_root/theorem|Teruhashisama]]
use the bounded integer offsets among the sums $d+n/d$. Bowes invokes
strong Bombieri–Lang for integral sections to bound the number of monic
quadratics of nonzero discriminant taking integer square values at six
fixed offsets. Teruhashisama applies a truncated Vojta inequality on a
surface and studies the exceptional curves. Both inputs are from OpenAI's
unrefereed work. Bowes claims that infinitely many nonsquares attain five
for every $C>2\sqrt3$. Teruhashisama credits m-czech for the lower bound.

The review covered these statements, the main reductions in the notes
and preprints and the relevant Lean conclusions. No proof was independently
verified or built here.

## Known results

The answer is yes for perfect squares, with $K=5$
([[problems/divisors/E0887/claims/2013_03_08_chan|Chan 2014]]), and for the
numbers $(N-a)(N+b)$ with $0\le a\le b\le e^{(\log n)^{2/7}}$, with $K=18$
([[problems/divisors/E0887/claims/2014_06_09_chan|Chan 2015]]).
Erdős and Rosenfeld's bound of $1+C^2$ divisors
([[../library/divisors/erdos_1997_factor_difference_set_integers/_index|card]])
depends on $C$, so it gives no absolute $K$. Their Proposition 4.2 gives
infinitely many $n$ with four divisors within about $8n^{1/4}$ of $\sqrt n$.
The erdosproblems.com commentary places these four divisors in
$(n^{1/2},n^{1/2}+n^{1/4})$, but the remark after their Proposition 4.1 allows
at most two divisors there; the erdosproblems.com commentary on
[[problems/divisors/E0886/_index|Problem 886]] prints $16n^{1/4}$. A note
posted by m-czech in the erdosproblems.com thread on 6 July 2026 claims
infinitely many $n$ with five divisors in $(\sqrt n,\sqrt n+31n^{1/4})$.
That would show any admissible $K$ is at least five. It gives no upper
bound. Letendre's preprint
([[../library/divisors/letendre_2025_divisors_integer_short_interval/_index|card]]),
cited in the thread, bounds the count only in windows of length
$n^{1/4-\delta}$, shorter than this question's, and settles no instance.

## Finite reductions and uniformity requirements

The identity in [[problems/divisors/E0886/_index|Problem 886's upper-divisor
reduction]] gives at most $\lceil C^2\rceil$ divisors, which has the wrong
dependence on $C$ for this question. Complementary pairing sharpens two
restricted source statements. The symmetric bound of five in
[[../library/divisors/chan_2014_factors_perfect_square/_index|Chan's
perfect-square theorem]] gives at most two upper divisors: each has a distinct
closer lower partner, and the central divisor is also present. Its primary
proof was not inspected. The symmetric bound of eighteen in
[[../library/divisors/chan_2015_factors_almost_squares_lattice_points_circles/_index|Chan's
almost-square Theorem 2]] similarly gives at most nine upper divisors, and
eventually covers any fixed $C$.

The latter statement requires $N=(A-a)(A+b)$ with $0\le a\le b\le\exp((\log
N)^{2/7})$. A factor merely within $O(N^{1/4})$ of $\sqrt N$ does not supply
those much smaller offsets. These author specializations preserve the source
hypotheses and do not prove a bound for all $N$. The general bounds claimed
above impose no such small-offset restriction.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/_index|bowes_2026_erdos_problem_887_optimal_bound_divisors]]
- [[../library/divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/theorem_1|bowes_2026_erdos_problem_887_optimal_bound_divisors / theorem_1]]
- [[../library/divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/theorem_2|bowes_2026_erdos_problem_887_optimal_bound_divisors / theorem_2]]
- [[../library/divisors/chan_2014_factors_perfect_square/_index|chan_2014_factors_perfect_square]]
- [[../library/divisors/chan_2015_factors_almost_squares_lattice_points_circles/_index|chan_2015_factors_almost_squares_lattice_points_circles]]
- [[../library/divisors/chan_2015_factors_almost_squares_lattice_points_circles/theorem_2|chan_2015_factors_almost_squares_lattice_points_circles / theorem_2]]
- [[../library/divisors/erdos_1997_factor_difference_set_integers/_index|erdos_1997_factor_difference_set_integers]]
- [[../library/divisors/guillabert_2026_crx_erdos_886/_index|guillabert_2026_crx_erdos_886]]
- [[../library/divisors/guillabert_2026_crx_erdos_887/_index|guillabert_2026_crx_erdos_887]]
- [[../library/divisors/guillabert_2026_crx_erdos_887/erdos_887_parts_ii|guillabert_2026_crx_erdos_887 / erdos_887_parts_ii]]
- [[../library/divisors/koch_2026_eventual_four_divisor_bound_erdos_problem_887/_index|koch_2026_eventual_four_divisor_bound_erdos_problem_887]]
- [[../library/divisors/koch_2026_eventual_four_divisor_bound_erdos_problem_887/corollary_1_2|koch_2026_eventual_four_divisor_bound_erdos_problem_887 / corollary_1_2]]
- [[../library/divisors/letendre_2025_divisors_integer_short_interval/_index|letendre_2025_divisors_integer_short_interval]]
- [[../library/divisors/letendre_2025_divisors_integer_short_interval/conjecture_1|letendre_2025_divisors_integer_short_interval / conjecture_1]]
- [[../library/divisors/letendre_2025_divisors_integer_short_interval/proposition_1|letendre_2025_divisors_integer_short_interval / proposition_1]]
- [[../library/divisors/radomskii_2026_lattice_points_short_arcs_divisors_short_intervals/_index|radomskii_2026_lattice_points_short_arcs_divisors_short_intervals]]
- [[../library/divisors/radomskii_2026_lattice_points_short_arcs_divisors_short_intervals/corollary_1_3|radomskii_2026_lattice_points_short_arcs_divisors_short_intervals / corollary_1_3]]
- [[../library/divisors/radomskii_2026_lattice_points_short_arcs_divisors_short_intervals/theorem_1_2|radomskii_2026_lattice_points_short_arcs_divisors_short_intervals / theorem_1_2]]
- [[../library/divisors/teruhashisama_2026_five_divisors_near_square_root/_index|teruhashisama_2026_five_divisors_near_square_root]]
- [[../library/divisors/teruhashisama_2026_five_divisors_near_square_root/catalog_five_lower_bound|teruhashisama_2026_five_divisors_near_square_root / catalog_five_lower_bound]]
- [[../library/divisors/teruhashisama_2026_five_divisors_near_square_root/theorem|teruhashisama_2026_five_divisors_near_square_root / theorem]]
- [[../library/number_theory/liu_2026_number_theory_notes/_index|liu_2026_number_theory_notes]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_886_theorem_1|liu_2026_number_theory_notes / erdos_886_theorem_1]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_887|liu_2026_number_theory_notes / erdos_887]]

<!-- END problem library links -->
