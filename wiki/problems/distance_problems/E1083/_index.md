---
name: problems/distance_problems/E1083
title: Problem 1083
desc: |
  For every fixed $d\ge3$, the minimum number of distinct distances
  determined by $n$ points in $\mathbb R^d$ has order $n^{2/d}$.
  OpenAI's lower bound matches Erdős's grid construction.
tags:
- Geometry
- Distances
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:32:36Z
---

# Problem 1083

[[problems/distance_problems/_index|..]]

[[problems/distance_problems/E1083/claims/_index|claims/]]: The 2 claim pages of Problem 1083, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $d\geq 3$, and let $f_d(n)$ be the minimal $m$ such that
every set of $n$ points in $\mathbb{R}^d$ determines at least $m$ distinct
distances. Estimate $f_d(n)$ - in particular, is it true that

$$
f_d(n)=n^{\frac{2}{d}-o(1)}?
$$

**Statement (modified).** Let $d\geq 3$, and let $f_d(n)$ be the maximal
$m$ such that every set of $n$ points in $\mathbb{R}^d$ determines at
least $m$ distinct distances. Estimate $f_d(n)$ - in particular, is it
true that

$$
f_d(n)=n^{\frac{2}{d}-o(1)}?
$$

**Notes.** The least nonnegative threshold met by every set is zero
for every $n$, so the exponent question has a negative answer as
written. Replacing “minimal” by “maximal” gives the minimum number
of distinct positive distances among $n$-point sets. For instance,
at $n=2$ this minimum is one. Erdős defines $f_k(n)$ this way in
[[../library/distance_problems/erdos_1975_problems_elementary_combinatorial_geometry/section_1_inequality_1|Section 1 of his 1975 survey, p. 99]],
and gives the
[[../library/distance_problems/erdos_1975_problems_elementary_combinatorial_geometry/section_1_higher_dimensions_p101|lattice bound (7), p. 101]].
The bounds $n^{1/d}\ll_d f_d(n)\ll_d n^{2/d}$ in the catalog remarks
agree with this reading, as do
[[../library/distance_problems/erdos_1946_sets_distances_points/theorem_1|Erdős's higher-dimensional remark]]
in [Er46b], p. 248, and the
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/1083.lean),
whose `minimalDistinctDistances` takes the minimum over $n$-point sets.

**Status.** Yes for the minimum distance count.
[[problems/distance_problems/E1083/claims/2026_10_06_openai|OpenAI]]
proved $f_d(n)\gg_d n^{2/d}$ for every fixed $d\ge3$. This matches
Erdős's grid upper bound up to a factor depending only on $d$.
[[problems/distance_problems/E1083/claims/2026_08_14_tidor_yu_zakharov|Tidor, Yu and Zakharov]]
had earlier claimed $f_3(n)=n^{2/3-o(1)}$.

**Source.** [erdosproblems.com/1083](https://www.erdosproblems.com/1083),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1083,
https://www.erdosproblems.com/1083. The catalog labeled the problem
OPEN. Bloom's
[[../library/number_theory/bloom_2026_erdos_problems_openai_proofs/_index|post of 8 October 2026]]
lists the OpenAI claim without endorsing it.

**References.**

- [APST04] Aronov, Boris and Pach, János and Sharir, Micha and Tardos, Gábor,
  Distinct distances in three and higher dimensions. Combin. Probab. Comput.
  (2004), 283-293.
- [CEGSW90] Clarkson, Kenneth L. and Edelsbrunner, Herbert and Guibas, Leonidas
  J. and Sharir, Micha and Welzl, Emo, Combinatorial complexity bounds for
  arrangements of curves and spheres. Discrete Comput. Geom. 5 (1990), 99-160.
- [Er46b] Erdős, P., On sets of distances of $n$ points. Amer. Math. Monthly
  (1946), 248-250.
- [SoVu08] Solymosi, József and Vu, Van H.,
  [[../library/distance_problems/solymosi_2008_near_optimal_bounds_erdos_distinct_distances_high_dimensions/_index|Near
  optimal bounds for the Erdős distinct distances problem in high dimensions]].
  Combinatorica (2008), 113-125.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1083.lean).
[[../library/distance_problems/xu_2026_higher_dimensional_erdos_distinct_distances_bound_lean_4/jsp_000900|Yao Xu's Lean theorem]]
proves the lower bound for every set of at least two points and the
upper bound for some set of each size $n\ge2$. Both constants may
depend on $d$ alone.

## Current assessment

For each $n$-point set $P\subset\mathbb R^d$ let $\Delta(P)$ be
the set of distances between distinct points of $P$. For $n\ge2$
the possible counts $|\Delta(P)|$ form a nonempty set of integers
between $1$ and $\binom n2$. Its least element is the largest lower
bound valid for every $n$-point set.

For every fixed $d\ge3$,
[[../library/distance_problems/openai_2026_higher_dimensional_erdos_distinct_distances_conjecture/theorem_1_1|OpenAI's Theorem 1.1]]
gives $|\Delta(P)|\ge c_d n^{2/d}$ for every such set, with $c_d>0$.
The proof proceeds by induction on $d$. Too few distances would
force many pairs of equal-length segments. The proof encodes these
equalities by intersections of flats and uses polynomial estimates to
rule out the required concentration of intersections.

For the upper bound take any $n$ points from $\{1,\ldots,t\}^d$,
where $t=\lceil n^{1/d}\rceil$. Each squared distance is a positive
integer at most $d(t-1)^2<dn^{2/d}$. Thus

$$
c_d n^{2/d}\le f_d(n)\le d n^{2/d}\qquad(n\ge2).
$$

It follows that $\log f_d(n)/\log n\to 2/d$ for fixed $d$. This
answers the exponent question with an $o(1)$ term of either sign.
The bounds leave the optimal constant and the existence of a limit
of $f_d(n)/n^{2/d}$ undetermined.

## Known Results

Tidor, Yu and Zakharov's claim of 14 August 2026 covers $d=3$. The OpenAI
preprint, released on 6 October 2026, credits several of their methods.
The three-dimensional result also appears as context for
[[problems/distance_problems/E0660/_index|Problem 660]].

The earlier lower bounds in the erdosproblems.com remarks are
$f_d(n)\gg_d n^{1/d}$ of Erdős [Er46b], $f_3(n)\gg n^{1/2}$ of
Clarkson, Edelsbrunner, Guibas, Sharir and Welzl [CEGSW90],
$f_d(n)\gg n^{1/(d-90/77)-o(1)}$ for $d\ge3$ of Aronov,
Pach, Sharir and Tardos [APST04], and $f_3(n)\gg n^{3/5}$ (their method
combined with the planar bound of Guth and Katz; the release preprint gives
this combination as $\Omega(n^{3/5}/(\log n)^{2/5})$) and
$f_d(n)\gg_d n^{2/d-c/d^2}$ for $d\ge4$ of Solymosi and Vu [SoVu08]; the
account of these papers follows the erdosproblems.com remarks and the library
cards linked below, and no review of them is recorded. The erdosproblems.com
thread held, on 2026-10-07, one comment reporting the Tidor–Yu–Zakharov
result (17 August 2026) and no proof claim.

The same release claims the Falconer distance conjecture in every
dimension, in its preprint
[The Falconer distance conjecture in all dimensions](https://github.com/openai/math/blob/adc7f1241/preprints/The-Falconer-distance-conjecture-in-all-dimensions-September-23-2026/paper.pdf)
with a Lean formalization: a compact set in $\mathbb R^d$ of Hausdorff
dimension above $d/2$ has a distance set of positive Lebesgue measure. That
is the continuum analogue of this problem and bears on no part of it, since
a finite set has Hausdorff dimension zero and the conclusion is a measure,
not a count; it is recorded here for that reason and not as progress.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/distance_problems/aronov_2004_distinct_distances_three_higher_dimensions/_index|aronov_2004_distinct_distances_three_higher_dimensions]]
- [[../library/distance_problems/aronov_2004_distinct_distances_three_higher_dimensions/corollary_1_3|aronov_2004_distinct_distances_three_higher_dimensions / corollary_1_3]]
- [[../library/distance_problems/aronov_2004_distinct_distances_three_higher_dimensions/theorem_1_1|aronov_2004_distinct_distances_three_higher_dimensions / theorem_1_1]]
- [[../library/distance_problems/aronov_2004_distinct_distances_three_higher_dimensions/theorem_1_2|aronov_2004_distinct_distances_three_higher_dimensions / theorem_1_2]]
- [[../library/distance_problems/clarkson_1990_combinatorial_complexity_bounds_arrangements_curves_spheres/_index|clarkson_1990_combinatorial_complexity_bounds_arrangements_curves_spheres]]
- [[../library/distance_problems/clarkson_1990_combinatorial_complexity_bounds_arrangements_curves_spheres/remark_p157|clarkson_1990_combinatorial_complexity_bounds_arrangements_curves_spheres / remark_p157]]
- [[../library/distance_problems/erdos_1946_sets_distances_points/_index|erdos_1946_sets_distances_points]]
- [[../library/distance_problems/erdos_1946_sets_distances_points/theorem_1|erdos_1946_sets_distances_points / theorem_1]]
- [[../library/distance_problems/erdos_1975_problems_elementary_combinatorial_geometry/_index|erdos_1975_problems_elementary_combinatorial_geometry]]
- [[../library/distance_problems/erdos_1975_problems_elementary_combinatorial_geometry/section_1_higher_dimensions_p101|erdos_1975_problems_elementary_combinatorial_geometry / section_1_higher_dimensions_p101]]
- [[../library/distance_problems/openai_2026_higher_dimensional_erdos_distinct_distances_conjecture/_index|openai_2026_higher_dimensional_erdos_distinct_distances_conjecture]]
- [[../library/distance_problems/openai_2026_higher_dimensional_erdos_distinct_distances_conjecture/theorem_1_1|openai_2026_higher_dimensional_erdos_distinct_distances_conjecture / theorem_1_1]]
- [[../library/distance_problems/openai_2026_higher_dimensional_erdos_distinct_distances_conjecture/theorem_b_12|openai_2026_higher_dimensional_erdos_distinct_distances_conjecture / theorem_b_12]]
- [[../library/distance_problems/sheffer_2014_distinct_distances_open_problems_current_bounds/_index|sheffer_2014_distinct_distances_open_problems_current_bounds]]
- [[../library/distance_problems/sheffer_2014_distinct_distances_open_problems_current_bounds/problem_10|sheffer_2014_distinct_distances_open_problems_current_bounds / problem_10]]
- [[../library/distance_problems/solymosi_2008_near_optimal_bounds_erdos_distinct_distances_high_dimensions/_index|solymosi_2008_near_optimal_bounds_erdos_distinct_distances_high_dimensions]]
- [[../library/distance_problems/solymosi_2008_near_optimal_bounds_erdos_distinct_distances_high_dimensions/corollary_1_2|solymosi_2008_near_optimal_bounds_erdos_distinct_distances_high_dimensions / corollary_1_2]]
- [[../library/distance_problems/solymosi_2008_near_optimal_bounds_erdos_distinct_distances_high_dimensions/corollary_1_3|solymosi_2008_near_optimal_bounds_erdos_distinct_distances_high_dimensions / corollary_1_3]]
- [[../library/distance_problems/solymosi_2008_near_optimal_bounds_erdos_distinct_distances_high_dimensions/corollary_1_4|solymosi_2008_near_optimal_bounds_erdos_distinct_distances_high_dimensions / corollary_1_4]]
- [[../library/distance_problems/solymosi_2008_near_optimal_bounds_erdos_distinct_distances_high_dimensions/theorem_1_1|solymosi_2008_near_optimal_bounds_erdos_distinct_distances_high_dimensions / theorem_1_1]]
- [[../library/distance_problems/solymosi_2008_near_optimal_bounds_erdos_distinct_distances_high_dimensions/theorem_2_1|solymosi_2008_near_optimal_bounds_erdos_distinct_distances_high_dimensions / theorem_2_1]]
- [[../library/distance_problems/solymosi_2008_near_optimal_bounds_erdos_distinct_distances_high_dimensions/theorem_2_2|solymosi_2008_near_optimal_bounds_erdos_distinct_distances_high_dimensions / theorem_2_2]]
- [[../library/distance_problems/xu_2026_higher_dimensional_erdos_distinct_distances_bound_lean_4/_index|xu_2026_higher_dimensional_erdos_distinct_distances_bound_lean_4]]
- [[../library/distance_problems/xu_2026_higher_dimensional_erdos_distinct_distances_bound_lean_4/jsp_000900|xu_2026_higher_dimensional_erdos_distinct_distances_bound_lean_4 / jsp_000900]]
- [[../library/number_theory/bloom_2026_erdos_problems_openai_proofs/_index|bloom_2026_erdos_problems_openai_proofs]]

<!-- END problem library links -->
