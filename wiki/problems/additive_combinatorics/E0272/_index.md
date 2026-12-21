---
name: problems/additive_combinatorics/E0272
title: Problem 272
desc: |
  Asks for the largest number of subsets of $\{1,\ldots,N\}$ whose pairwise
  intersections are all non-empty arithmetic progressions. Jain and
  O’Keefe claim the exact value for every positive $N$.
tags:
- Additive combinatorics
- Arithmetic progressions
status: claimed
claim: answered
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:33:13Z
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

**Status.** Jain and O’Keefe each claim that Szabó's construction is
optimal for every positive integer $N$, giving

$$
t(N)=\binom N2+\left\lceil N/4\right\rceil .
$$

Kruer and Kohlmeyer's Lean proof establishes the linear-error estimate
$t(N)=N^2/2+O(N)$.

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

The
[[research/arithmetic_construction_interfaces/progression_transfers|common-point
interface]] isolates the step from the common-point upper bound
to the unrestricted exact value. In particular, the additional hypotheses in
the $N\ge10000$ structural results do not give a finite complement below that
threshold; a private triple cannot simply replace a larger member while
preserving nonempty intersections.

The erdosproblems.com formulation asks for the exact largest $t=t(N)$ for each
$N\geq1$; on 2026-09-28 the page showed the label OPEN, which erdosproblems.com
explains as not settled by any finite computation, seven comments from August
and September 2025 (among them the computations of $t(N)$ for $N\leq9$ described
under Progress) and no proof claim.

The preprints [Ja26] and [OK26] claim the matching upper bound without any
common-point hypothesis. Jain counts triples occurring in only one
member and uses the smallest sizes of sets avoiding individual points.
O’Keefe also counts such triples, splitting families by the existence of
a pair of points meeting every member and by the minimum member size.
For positive $N$, $\lceil N/4\rceil=1+\lfloor(N-1)/4\rfloor$, so the
formulas agree.

Best known progress. [Sz99] gives $t(N)=N^2/2+O(N^{5/3}(\log N)^3)$ and
$t(N)\geq\binom N2+\lfloor(N-1)/4\rfloor+1$. Yang (arXiv:2607.23004,
unrefereed preprint, 2026;
[[../library/additive_combinatorics/yang_2026_exact_values_exact_upper_bounds_families_integers_arithmetic_progression_intersections_erdos_problem_272/_index|card]])
reports $t(N)$ exactly for $3\leq N\leq12$ by computation and claims the upper
bound $\binom N2+1+\lfloor(N-1)/4\rfloor$ for every family with a common
element, reducing Yang's sharpened conjecture to Szabó's kernel question. A Lean
proof accepted by the bounty site Conjectures.io (record
`c3277f4a-d573-42a9-bfca-e45fb2cb39ff`; Conjectures.io's Lean kernel verified
it on 9 September 2026, its review approved it on 11 September 2026 under its
policy v2, it certified the record on 14 September 2026 and paid the bounty;
solver shown as JenW1N;
[[../library/additive_combinatorics/jenw1n_2026_erdos_problem_272_szabo_strong/_index|card]];
claim page
[[problems/additive_combinatorics/E0272/claims/2026_09_09_jenw1n|JenW1N 2026]])
proves $t(N)=N^2/2+O(N)$, the affirmative answer to Szabó's linear-error
question, the second of the two questions in Section 6 of the 1999 paper.

The formal statement it verified is the formal-conjectures catalog's
`Erdos272.erdos_272.variants.szabo_strong`
(`FormalConjectures/ErdosProblems/272.lean` at the formal-conjectures commit the
bounty task pinned): with `IsArithInterSet N A` requiring
$A\subseteq\mathcal P(\{1,\ldots,N\})$ and every pair of distinct members to
intersect in a set that `IsAPOfLength l` for some $l>0$ (the formal-conjectures
catalog's shared definition: exactly $l$ elements of the form $a+nd$, $n<l$, so
nonempty, with one- and two-element sets counted as progressions, as
erdosproblems.com's own $\binom N2+1$ example presumes), and
`maxArithInterCard N` the attained supremum of $|A|$, the statement is
$t(N)-N^2/2=O(N)$ read clause for clause. This is a bound on the Statement's
own quantity $t(N)$: it improves Szabó's error term to linear but gives
neither the exact value nor the kernel conjecture; the bounty site's review note
itself says that the approval concerns only the unrestricted linear-error
asymptotic and asserts neither an exact extremal formula nor that every extremal
family has a common element.

The accepted file proves
`theorem target : fcTypeOfName% "Erdos272.erdos_272.variants.szabo_strong"`
(its final theorem) from a lower bound $\binom N2+1$ and an upper bound
$\binom N2+22051N$ for all large $N$, the latter by reducing any family with at
least $N^2/2$ members, at a loss of at most $2048N$ members, to a family with a
common point or with a long common interval core, each bounded by
$\binom N2+O(N)$ by private-witness and progression-matching counts.

Conjectures.io's certification is reported, not counted: its verification report
records a static scan (no imports, axiom declarations, `sorry`, `native_decide`
or unsafe options), "Statement unchanged", permitted axioms `propext`,
`Quot.sound`, `Classical.choice`, "Lean kernel accepted" and a fresh isolated
replay on 10 September 2026, with the second kernel not run, so that the verdict
rests on one kernel implementation, and the review describes itself as a
decision on eligibility that does not vouch for originality; on 2026-09-27 there
was no refereed publication, no write-up, no erdosproblems.com acceptance and no
formal-conjectures catalog agreement (the erdosproblems.com forum carried no
proof claim, and the formal-conjectures catalog labeled the variant
`research open`).

Acceptance rests on this corpus's rebuild of the proof file, unchanged, on the
repository's pinned toolchain (Lean v4.34.1), its kernel replay of everything
the target depends on with only `propext`, `Classical.choice` and `Quot.sound`,
and a graded fresh-context review of 2026-11-29 that found the target to be the
variant, as the claim page records. The file's target, header and the reduction
chain named above agree with Conjectures.io's statement; the 12,791-line file
contains no `sorry`, `axiom`, `native_decide`, `unsafe`, `implemented_by`,
`extern`, `partial`, `opaque`, `set_option` or `import`; its header declares no
author and no AI system, and one comment says a lemma comes
"from the third supplied proof". The formal-conjectures commit the bounty task
pinned was not reachable in the formal-conjectures repository on 2026-09-27; the
default branch's `szabo_strong` statement is identical, and the replay
reproduced the pinned commit, which Conjectures.io builds from a public
formal-conjectures commit and an audit patch.

Search scope, 2026-09-27 and 2026-09-28: erdosproblems.com (the page, its
discussion thread and its proof-claims thread), the community database,
conjectures.io (results listing, the record, its solution page and Lean
download, the problem page and the papers directory), the conjectures-io task
and contribution repositories, the formal-conjectures catalog (`272.lean`, its
history, PR #5807 and issue #5632) and arXiv (searches for "Erdős Problem 272"
and "arithmetic progression intersections": only Yang's preprint, v1 of
2026-07-25). The two preprints and their publication records below were
read on 2026-12-20 at statement and proof-outline depth. No proof of the
exact formula was independently verified here.

**Provenance of the proof file.** Conjectures.io serves the file at
https://conjectures.io/results/c3277f4a-d573-42a9-bfca-e45fb2cb39ff/solution/download
(600,125 bytes, 12,791 lines, read 2026-09-28); this corpus rebuilt and replayed
it.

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
Jain and O’Keefe each claim the unrestricted formula. The thread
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
  $t(N)=4,7,12,17,23,30,39,48,58,69$ for $N=3,\ldots,12$ by exhaustive
  computation (code unavailable; the values for $N\leq9$ had been posted on the
  erdosproblems.com discussion thread in August 2025), so Szabó's bound is exact
  there; Theorem 1.4: every family with a common element has at most
  $\binom N2+1+\lfloor(N-1)/4\rfloor$ members; Conjecture 1.3: equality for
  every $N$; Section 7: structural constraints on a putative non-starred
  extremal family.
- Conjectures.io-accepted Lean proof (record
  `c3277f4a-d573-42a9-bfca-e45fb2cb39ff`; verified 2026-09-09, approved
  2026-09-11, certified 2026-09-14; solver shown as JenW1N;
  [[../library/additive_combinatorics/jenw1n_2026_erdos_problem_272_szabo_strong/_index|card]];
  claim page
  [[problems/additive_combinatorics/E0272/claims/2026_09_09_jenw1n|JenW1N 2026]]):
  $t(N)=N^2/2+O(N)$, answering Szabó's linear-error question (the second of
  the two questions in Section 6 of the paper) affirmatively and improving the
  error term to linear. Route in the file: lower bound $\binom N2+1$ (from
  $\{1\}$ and all two- and three-element sets containing $1$); for
  $N\geq N_0$ any admissible
  family with at least $N^2/2$ members reduces, losing at most $2048N$ members,
  to one with a common point (at most $\binom N2+20001N$ members) or with a
  long common interval core (at most $\binom N2+20003N$), so
  $t(N)\leq\binom N2+22051N$ for $N\geq N_0$ (big-O constant $30000$ as
  Conjectures.io's record quotes it). Scope: linear-error asymptotic only; not
  the exact value, not the kernel conjecture; Conjectures.io-accepted, no
  refereed publication, no erdosproblems.com or formal-conjectures acceptance;
  accepted here on this corpus's kernel replay of the file.
- [[problems/additive_combinatorics/E0272/claims/2026_12_14_jain|Jain]]
  and [[problems/additive_combinatorics/E0272/claims/2026_12_14_okeefe|O’Keefe]]
  each claim $t(N)=\binom N2+\lceil N/4\rceil$ for every $N\ge1$.
  Both preprints appeared on 14 December 2026 and use computer-assisted
  proofs.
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
