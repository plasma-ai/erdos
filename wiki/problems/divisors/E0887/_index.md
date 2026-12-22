---
name: problems/divisors/E0887
title: Problem 887
desc: |
  For each fixed $C>0$ all sufficiently large $n$ have at most five
  divisors in $(\sqrt n,\sqrt n+Cn^{1/4})$. Five is the least bound
  uniform in $C$.
tags:
- Number theory
- Divisors
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T03:05:49Z
---

# Problem 887

[[problems/divisors/_index|..]]

[[problems/divisors/E0887/claims/_index|claims/]]: The 8 claim pages of Problem 887, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Is there an absolute constant $K$ such that, for every $C>0$, if
$n$ is sufficiently large then $n$ has at most $K$ divisors in
$(n^{1/2},n^{1/2}+C n^{1/4})$.

**Status.** Yes.
[[problems/divisors/E0887/claims/2026_12_13_bowes|Christopher Bowes]]
proves that $K=5$ works for every $C>0$, with the threshold for $n$
depending on $C$. No smaller absolute bound works.

**Source.** [erdosproblems.com/887](https://www.erdosproblems.com/887), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #887,
https://www.erdosproblems.com/887.

**References.**

- [Ch14] Chan, Tsz Ho, Factors of a perfect square. Acta Arith. (2014), 141-143.
- [Ch15] Chan, Tsz Ho, Factors of almost squares and lattice points on circles.
  Int. J. Number Theory (2015), 1701-1708.
- [ErRo97] Erdős, Paul and Rosenfeld, Moshe, The factor-difference set of
  integers. Acta Arith. (1997), 353-359.

**Formalization.** Part (ii) of
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9ffa7bd5a460631db90ce965bf3121f3d66d31fb/FormalConjectures/ErdosProblems/887.lean)
asks the question here.
[[../library/divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/_index|Bowes's Lean proof]]
gives five in part (i), proves existence in part (ii) and proves
leastness separately in `Erdos887.sharp`.
[[problems/divisors/E0887/claims/2026_12_12_liu|Peilin Liu]] and
[[problems/divisors/E0887/claims/2026_12_12_guillabert|Max Guillabert]]
state existence in Lean. Teruhashisama also states sharpness at five.
Koch's Lean result assumes a reconstruction hypothesis.

## Current assessment

Put $s=\lfloor2\sqrt n\rfloor$. For each divisor $d$ in the interval let
$a=d+n/d-s$. The integers $a$ increase strictly with $d$ and lie in
$(0,C^2+1)$ since $d+n/d-2\sqrt n=(d-\sqrt n)^2/d<C^2$.
Six divisors would give six distinct arguments at which
$(T+s)^2-4n$ takes square values $(d-n/d)^2$.
[[../library/divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/theorem_1|Bowes's proof]]
uses OpenAI's strong Bombieri–Lang theorem for integral sections to
show that for any six distinct fixed offsets there are
[[../library/divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/theorem_2|only finitely many such quadratics]].
There are only finitely many choices of the six offsets for each $C$.
The discriminant $16n$ determines $n$, so only finitely many $n$ can
have six or more divisors in the interval.

Bowes uses a Pell family to rule out $K=4$. Thus for some fixed $C_0>0$
arbitrarily large $n$ have exactly five divisors in the interval. This
contradicts
[[problems/divisors/E0887/claims/2026_06_11_koch|Jarek Koch's claimed bound of four]].
His
[[../library/divisors/koch_2026_eventual_four_divisor_bound_erdos_problem_887/corollary_1_2|Corollary 1.2]]
seeks to exclude five divisors by analyzing their ten pairwise ratios.
Bowes's manuscript makes the stronger claim that
for every $C>2\sqrt3$ infinitely many nonsquares attain five. The three
registered theorems do not specify this range or require nonsquares.

[[problems/divisors/E0887/claims/2026_12_14_teruhashisama|Teruhashisama]]
also claims that five is the least uniform bound. The
[[../library/divisors/teruhashisama_2026_five_divisors_near_square_root/theorem|upper bound argument]]
uses the offsets to apply a truncated Vojta inequality on a surface
and studies the exceptional curves. Teruhashisama credits m-czech for
the lower bound.

For existence, any one exponent $0<\epsilon<1/4$ in
[[problems/divisors/E0886/_index|Problem 886]] suffices.
[[../library/number_theory/liu_2026_number_theory_notes/erdos_887|Liu's Corollary 3]]
takes $\epsilon=1/8$, since $Cn^{1/4}\le n^{3/8}$ for $n\ge C^8$.
[[../library/divisors/guillabert_2026_crx_erdos_887/erdos_887_parts_ii|Guillabert]]
uses $\epsilon=1/5$ and $n\ge C^{20}$ in addition to the threshold of
his divisor estimate. Liu's fixed-exponent argument also applies to
the
[[problems/divisors/E0887/claims/2026_12_16_radomskii|divisor estimate claimed by Artyom Radomskii]]
in
[[../library/divisors/radomskii_2026_lattice_points_short_arcs_divisors_short_intervals/corollary_1_3|Corollary 1.3]].
All three estimates use OpenAI's unrefereed work on Vojta's conjecture.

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
hypotheses and do not prove a bound for all $N$. Bowes's bound imposes
no such small-offset restriction.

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
