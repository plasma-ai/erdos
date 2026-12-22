---
name: problems/additive_combinatorics/E0272
title: Problem 272
desc: |
  Jain and O’Keefe each claim that the largest family of distinct subsets
  of $\{1,\ldots,N\}$ with pairwise nonempty arithmetic progression
  intersections has $\binom N2+\lceil N/4\rceil$ members.
tags:
- Additive combinatorics
- Arithmetic progressions
status: claimed
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T15:17:39Z
---

# Problem 272

[[problems/additive_combinatorics/_index|..]]

[[problems/additive_combinatorics/E0272/claims/_index|claims/]]: The 6 claim pages of Problem 272, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $N\geq 1$. What is the largest $t$ such that there are
$A_1,\ldots,A_t\subseteq \{1,\ldots,N\}$ with $A_i\cap A_j$ a non-empty
arithmetic progression for all $i\neq j$?

**Formulation.** The sets $A_1,\ldots,A_t$ are read as distinct, as Erdős and
Graham, Simonovits and Sós, Szabó, Yang and the formal-conjectures statement
count them. Read as Bloom's catalog words it, the question allows repeats, and
then no largest $t$ exists (take every $A_i=\{1\}$).

**Status.** [[problems/additive_combinatorics/E0272/claims/2026_12_14_okeefe|Devin O’Keefe]]
claims that Szabó’s construction is optimal for every positive integer
$N$, giving

$$
t(N)=\binom N2+\left\lceil N/4\right\rceil .
$$

[[problems/additive_combinatorics/E0272/claims/2026_12_14_jain|Samyak Jain]]
claims the same formula by a separate argument. Kruer and Kohlmeyer’s
Lean proof gives the linear-error estimate $t(N)=N^2/2+O(N)$.

**Source.** [erdosproblems.com/272](https://www.erdosproblems.com/272), accessed
2026-09-04; on 2026-09-28 the page showed the label OPEN, which
erdosproblems.com explains as not settled by any finite computation, no proof
expositions, seven comments and no proof claims. The Conjectures.io record
[conjectures.io/results/c3277f4a-d573-42a9-bfca-e45fb2cb39ff](https://conjectures.io/results/c3277f4a-d573-42a9-bfca-e45fb2cb39ff)
showed on the same date: Lean Verified 9 September 2026; Approved in review
11 September 2026; Certified 14 September 2026; Reward Paid. Cite as: T. F.
Bloom, Erdős Problem #272, https://www.erdosproblems.com/272.

**References.**

- [GSS80] Graham, R. L. and Simonovits, M. and Sós, V. T., A note on the
  intersection properties of subsets of integers. J. Combin. Theory Ser. A
  (1980), 106-110.
- [SiSo81] Simonovits, Miklós and Sós, Vera T.,
  [[../library/additive_combinatorics/simonovits_1981_intersection_properties_subsets_integers/_index|Intersection properties of subsets of integers]].
  European J. Combin. (1981), 363-372.
- [Sz99] Szabó, Tibor,
  [[../library/additive_combinatorics/szabo_1999_intersection_properties_subsets_integers/_index|Intersection properties of subsets of integers]].
  European J. Combin. (1999), 429-444.
- [Ja26] S. Jain,
  [[../library/additive_combinatorics/jain_2026_families_arithmetic_progression_intersections/_index|Families with arithmetic progression intersections]].
  Version 3.7.2, 14 December 2026.
- [OK26] D. O’Keefe,
  [[../library/additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/_index|A sharp bound for families with arithmetic progression intersections]].
  Zenodo 25211062, 14 December 2026.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/f5f23b44304be14f7caf502e4fecb7beecdcfa73/FormalConjectures/ErdosProblems/272.lean)
pinned to the main-branch commit of 2026-09-18, after the restatement of
2026-09-12. The formal-conjectures headline `Erdos272.erdos_272` asks for the
exact value of `maxArithInterCard N` for every $N\geq1$ with an open answer
(restated to the exact maximum on 2026-09-12, PR #5807) and is `research open`;
its variant `Erdos272.erdos_272.variants.szabo_strong`,
`(fun N ↦ (maxArithInterCard N - N ^ 2 / 2 : ℝ)) =O[atTop] fun N : ℕ ↦ (N : ℝ)`,
is the statement the Conjectures.io proof establishes, which the
formal-conjectures default branch labeled `research open` on 2026-09-27.
Jain reports Lean proofs of the exact maximum for $1\le N\le20$ and
$N\ge300$ and separate calculations for $21\le N\le299$.

## Current assessment

Distinctness is essential. Repeating a singleton gives no finite
maximum. For distinct sets the main difficulty is to bound a family
with no point in every member.
[[../library/additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/theorem_1_1|O’Keefe’s Theorem 1.1]]
states the same bound whether or not the members have a common point.
His formula agrees with the one above since
$1+\lfloor(N-1)/4\rfloor=\lceil N/4\rceil$.

For the lower bound, take all sets of at most three elements through
$c=\lceil N/2\rceil$. They give $1+\binom N2$ members. For each
$1\le d\le\lfloor(N-1)/4\rfloor$, add the progression
$\{c-2d,c-d,c,c+d,c+2d\}$ and its two consecutive four-term
subprogressions. Remove the triples $\{c-2d,c,c+d\}$ and
$\{c-d,c,c+2d\}$. These are exactly the triples through $c$ inside
the five terms that fail to be progressions. Two new progressions
meet in a progression through $c$ with step the least common
multiple of their steps.
The greatest common divisor of the differences in each inserted or
deleted set recovers $d$. The gain is therefore one member per $d$,
giving [[problems/additive_combinatorics/E0272/claims/1999_07_01_szabo|Szabó’s construction]].

For the upper bound, a triple inside two members forces both to
contain the shortest arithmetic progression containing the triple.
Indeed, their intersection is itself a progression. Its step divides
both successive gaps of the triple and hence their greatest common
divisor, the step of the shortest progression. Thus if a member
contains the triple but omits a point of that progression, no other
member can contain the triple. O’Keefe counts such triples across
the family. He separates families met by a pair of points and
families containing a three-element set, then splits the remaining
cases by the size of a smallest member.
The finite checks include inequalities on ranges of parameters.
The proof uses uniform estimates to extend them to arbitrarily large $N$.

The [[research/arithmetic_construction_interfaces/progression_transfers|limits of the common-point argument]]
matter here. Yang states structural results for $N\ge10000$ that require
every member of size at least four to be a progression. A triple belonging
to only one member cannot simply replace that member, since it might
miss another. The claimed upper bound and Szabó’s construction together
would show that **some** extremal family has a common point. Szabó’s
question whether **every** extremal family has one is a different
assertion.

[[problems/additive_combinatorics/E0272/claims/2026_12_14_jain|Jain’s preprint]]
also counts triples occurring in just one member and uses the
smallest sizes of sets avoiding individual points. Jain claims the
same formula by this route.

[[problems/additive_combinatorics/E0272/claims/2026_09_09_jenw1n|Liam Kruer and Jensen Kohlmeyer]]
proved the earlier linear-error estimate in Lean. Their maximum is
over the same families, with singletons and pairs allowed as
intersections. The error bound is two-sided, with subtraction in the
reals. It answers the second question of [Sz99, §6].

The search covered erdosproblems.com, the community database,
Conjectures.io, formal-conjectures, arXiv and the two December preprints.
The review checked O’Keefe’s reduction to finite bounds. All 13 stages
of the calculation passed. It remains to check that the programs used
the complete lists of exceptional shapes and all intermediate ranks in
the upper bound. The review did not cover Jain’s argument.

## Progress

The asymptotic $t(N)=(1/2+o(1))N^2$ is Szabó's, with error
$O(N^{5/3}(\log N)^3)$ [Sz99]; the Conjectures.io-accepted Lean proof of 2026
sharpens the error to $O(N)$, which Szabó had asked for. The earlier exact
computations cover $3\leq N\leq12$. Posts on the erdosproblems.com
discussion thread in August 2025 by Stijn Cambie (user StijnC, whom the
erdosproblems.com commentary thanks) gave $t(N)=4,7,12,17,23,30,39$ for
$3\leq N\leq9$ and the formula $\binom N2+\lceil N/4\rceil$, verified for
$N\leq9$ and, under the assumption that an extremal family contains a singleton,
for $10\leq N\leq14$; Yang's unrefereed preprint of 2026 reports the same values
and adds $N=10,11,12$ (code unavailable). All these values match Szabó's
lower bound $\binom N2+1+\lfloor(N-1)/4\rfloor$. Yang claims that bound is
exact for families with a common element and conjectures it for every $N$.
O’Keefe’s Theorem 1.1 states the unrestricted formula. The thread
computations have no claim page, since they are thread posts and not a dated
manuscript; Yang's are recorded on
[[problems/additive_combinatorics/E0272/claims/2026_07_25_yang|a claim page]].

## Known Results

- [SiSo81] Simonovits and Sós
  ([[../library/additive_combinatorics/simonovits_1981_intersection_properties_subsets_integers/_index|card]];
  claim page
  [[problems/additive_combinatorics/E0272/claims/1981_12_01_simonovits_sos|Simonovits and Sós 1981]]):
  $t(N)\ll N^2$, through Theorem 3's bound
  $t(N)\leq(\pi^2/24+1/2+o(1))N^2$; the Erdős–Graham candidate (all
  arithmetic progressions in $\{1,\ldots,N\}$ through a fixed element, about
  $(\pi^2/24)N^2$ sets) is not extremal, since all sets of at most three
  elements through a fixed element give $\binom N2+1$ admissible sets, which
  they conjectured optimal.
- [GSS80] Graham, Simonovits and Sós
  ([[../library/additive_combinatorics/graham_et_al_1980_note_intersection_properties_subsets_integers/_index|card]]):
  if empty intersections are allowed, the largest family has exactly
  $\binom N3+\binom N2+\binom N1+1$ members.
- [Sz99] Szabó
  ([[../library/additive_combinatorics/szabo_1999_intersection_properties_subsets_integers/_index|card]];
  claim page
  [[problems/additive_combinatorics/E0272/claims/1999_07_01_szabo|Szabó 1999]]):
  $t(N)=N^2/2+O(N^{5/3}(\log N)^3)$; the construction
  $t(N)\geq\binom N2+\lfloor(N-1)/4\rfloor+1$, refuting the Simonovits–Sós
  conjecture; asks whether $t(N)=\binom N2+O(N)$ and whether every extremal
  family has a common element (the kernel question).
- Yang (arXiv:2607.23004v1, 2026, unrefereed;
  [[../library/additive_combinatorics/yang_2026_exact_values_exact_upper_bounds_families_integers_arithmetic_progression_intersections_erdos_problem_272/_index|card]];
  claim page
  [[problems/additive_combinatorics/E0272/claims/2026_07_25_yang|Yang 2026]]):
  reports $t(N)=4,7,12,17,23,30,39,48,58,69$ for $N=3,\ldots,12$ by exhaustive
  computation (code unavailable; the values for $N\leq9$ had been posted on the
  erdosproblems.com discussion thread in August 2025), so Szabó's bound is exact
  there. Theorem 1.4 states that every family with a common element has at most
  $\binom N2+1+\lfloor(N-1)/4\rfloor$ members. Conjecture 1.3 predicts equality
  for every $N$. Section 7 gives structural constraints on a putative non-starred
  extremal family.
- Kruer and Kohlmeyer (Lean proof on Conjectures.io under JenW1N,
  [[../library/additive_combinatorics/jenw1n_2026_erdos_problem_272_szabo_strong/_index|card]];
  claim page
  [[problems/additive_combinatorics/E0272/claims/2026_09_09_jenw1n|JenW1N 2026]]):
  $t(N)=N^2/2+O(N)$. The singleton $\{1\}$ and all two- and
  three-element sets containing 1 give the lower bound $\binom N2+1$.
  For $N\geq N_0$ any admissible
  family with at least $N^2/2$ members reduces, losing at most $2048N$ members,
  to one with a common point (at most $\binom N2+20001N$ members) or with a
  long common interval core (at most $\binom N2+20003N$), so
  $t(N)\leq\binom N2+22051N$ for $N\geq N_0$ (big-O constant $30000$ as
  Conjectures.io’s record quotes it).
- [[problems/additive_combinatorics/E0272/claims/2026_12_14_jain|Jain]] [Ja26]
  claims the unrestricted maximum, with Lean proofs reported for
  $N\le20$ and $N\ge300$ and separate computations in between.
- [[problems/additive_combinatorics/E0272/claims/2026_12_14_okeefe|O’Keefe]] [OK26]
  claims $t(N)=\binom N2+\lceil N/4\rceil$ for every $N\ge1$.
  Both preprints appeared on 14 December 2026.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_combinatorics/erdos_sos_1986_problems_results_intersections_set_systems_structural_type/_index|erdos_sos_1986_problems_results_intersections_set_systems_structural_type]]
- [[../library/additive_combinatorics/erdos_sos_1986_problems_results_intersections_set_systems_structural_type/conjecture_1|erdos_sos_1986_problems_results_intersections_set_systems_structural_type / conjecture_1]]
- [[../library/additive_combinatorics/erdos_sos_1986_problems_results_intersections_set_systems_structural_type/intersection_lemma|erdos_sos_1986_problems_results_intersections_set_systems_structural_type / intersection_lemma]]
- [[../library/additive_combinatorics/erdos_sos_1986_problems_results_intersections_set_systems_structural_type/theorem_p62|erdos_sos_1986_problems_results_intersections_set_systems_structural_type / theorem_p62]]
- [[../library/additive_combinatorics/frankl_furedi_1986_non_trivial_intersecting_families/_index|frankl_furedi_1986_non_trivial_intersecting_families]]
- [[../library/additive_combinatorics/frankl_furedi_1986_non_trivial_intersecting_families/theorem_p151|frankl_furedi_1986_non_trivial_intersecting_families / theorem_p151]]
- [[../library/additive_combinatorics/graham_et_al_1980_note_intersection_properties_subsets_integers/_index|graham_et_al_1980_note_intersection_properties_subsets_integers]]
- [[../library/additive_combinatorics/graham_et_al_1980_note_intersection_properties_subsets_integers/proposition_1|graham_et_al_1980_note_intersection_properties_subsets_integers / proposition_1]]
- [[../library/additive_combinatorics/graham_et_al_1980_note_intersection_properties_subsets_integers/proposition_2|graham_et_al_1980_note_intersection_properties_subsets_integers / proposition_2]]
- [[../library/additive_combinatorics/graham_et_al_1980_note_intersection_properties_subsets_integers/proposition_4|graham_et_al_1980_note_intersection_properties_subsets_integers / proposition_4]]
- [[../library/additive_combinatorics/jain_2026_families_arithmetic_progression_intersections/_index|jain_2026_families_arithmetic_progression_intersections]]
- [[../library/additive_combinatorics/jain_2026_families_arithmetic_progression_intersections/theorem_1_1|jain_2026_families_arithmetic_progression_intersections / theorem_1_1]]
- [[../library/additive_combinatorics/jenw1n_2026_erdos_problem_272_szabo_strong/_index|jenw1n_2026_erdos_problem_272_szabo_strong]]
- [[../library/additive_combinatorics/keevash_2026_non_trivial_bound_3ap_intersecting_families/_index|keevash_2026_non_trivial_bound_3ap_intersecting_families]]
- [[../library/additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/_index|okeefe_2026_sharp_bound_families_arithmetic_progression_intersections]]
- [[../library/additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/theorem_1_1|okeefe_2026_sharp_bound_families_arithmetic_progression_intersections / theorem_1_1]]
- [[../library/additive_combinatorics/simonovits_1981_intersection_properties_subsets_integers/_index|simonovits_1981_intersection_properties_subsets_integers]]
- [[../library/additive_combinatorics/simonovits_1981_intersection_properties_subsets_integers/problem_1|simonovits_1981_intersection_properties_subsets_integers / problem_1]]
- [[../library/additive_combinatorics/simonovits_1981_intersection_properties_subsets_integers/theorem_1|simonovits_1981_intersection_properties_subsets_integers / theorem_1]]
- [[../library/additive_combinatorics/simonovits_1981_intersection_properties_subsets_integers/theorem_2|simonovits_1981_intersection_properties_subsets_integers / theorem_2]]
- [[../library/additive_combinatorics/simonovits_1981_intersection_properties_subsets_integers/theorem_3|simonovits_1981_intersection_properties_subsets_integers / theorem_3]]
- [[../library/additive_combinatorics/simonovits_1981_intersection_properties_subsets_integers/theorem_4|simonovits_1981_intersection_properties_subsets_integers / theorem_4]]
- [[../library/additive_combinatorics/szabo_1999_intersection_properties_subsets_integers/_index|szabo_1999_intersection_properties_subsets_integers]]
- [[../library/additive_combinatorics/szabo_1999_intersection_properties_subsets_integers/construction_p21|szabo_1999_intersection_properties_subsets_integers / construction_p21]]
- [[../library/additive_combinatorics/szabo_1999_intersection_properties_subsets_integers/question_p22|szabo_1999_intersection_properties_subsets_integers / question_p22]]
- [[../library/additive_combinatorics/szabo_1999_intersection_properties_subsets_integers/theorem_2_1|szabo_1999_intersection_properties_subsets_integers / theorem_2_1]]
- [[../library/additive_combinatorics/yang_2026_exact_values_exact_upper_bounds_families_integers_arithmetic_progression_intersections_erdos_problem_272/_index|yang_2026_exact_values_exact_upper_bounds_families_integers_arithmetic_progression_intersections_erdos_problem_272]]
- [[../library/number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|erdos_1980_old_new_problems_results_combinatorial_number_theory]]

<!-- END problem library links -->
