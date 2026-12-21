---
name: problems/additive_bases/E1145
title: Problem 1145
desc: |
  Asks whether $\limsup 1_A\ast 1_B(n)=\infty$ whenever $A=\{a_1<a_2<\cdots\}$
  and $B=\{b_1<b_2<\cdots\}$ are sets of positive integers with $a_n/b_n\to1$
  and $A+B$ contains all large integers.
tags:
- Additive combinatorics
- Additive bases
status: claimed
claim: disproved
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:33:13Z
---

# Problem 1145

[[problems/additive_bases/_index|..]]

[[problems/additive_bases/E1145/claims/_index|claims/]]: The 1 claim page of Problem 1145, one per claimant's result. The problem's
standing derives from it.

***

**Statement.** Let $A=\{1\leq a_1<a_2<\cdots\}$ and $B=\{1\leq b_1<b_2<\cdots\}$
be sets of integers with $a_n/b_n\to 1$.

If $A+B$ contains all sufficiently large positive integers then is it true that
$\limsup 1_A\ast 1_B(n)=\infty$?

**Formulation.** The erdosproblems.com wording as accessed 2026-09-04. On this
page $1_A\ast 1_B(n)$ is read as the number of ordered pairs
$(a,b)\in A\times B$ with $a+b=n$, so the question asks whether, once every
sufficiently large positive integer has such a representation, the
representation count is unbounded; this reading is made here, not on
erdosproblems.com.

**Status.**
[[problems/additive_bases/E1145/claims/2026_11_11_howe_huffman_kohlmeyer_kruer|Howe, Huffman, Kohlmeyer and Kruer]]
claim a counterexample with at most $47005$ ordered representations of each
integer and at least one for every integer from $16384$ onward.

**Source.** [erdosproblems.com/1145](https://www.erdosproblems.com/1145),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1145,
https://www.erdosproblems.com/1145.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1145.lean).

The authors' [Lean proof](https://github.com/Ghuffy1/erdos-1145)
states the counterexample in `Erdos1145.full_counterexample`.

## Current assessment

The claimed construction gives $|a_i-b_i|\le5\sqrt{b_i}$, so the relative
difference tends to zero. It controls sums between blocks at different
scales by bounding how often earlier points occupy certain residue classes.
This addresses the cross-terms left over in the argument below.

The assessment covers the authors' manuscript and Lean statements, without
independent proof review, replay or a comprehensive literature search.

## Known Results

[[../library/additive_bases/howe_et_al_2026_balanced_additive_complements_bounded_representation_functions/theorem_1_1|Theorem 1.1]]
states the bounds for positive integers. The count includes every ordered
pair, even when both summands belong to both sets.

## Research

[[research/erdos_1145/_index|Research guide for Problem 1145]]
records the arguments developed here and the gap in those arguments.

## Limits of the available transfer

[[../library/additive_bases/narkiewicz_1960_remarks_conjecture_hanani_additive_number_theory/_index|Narkiewicz's
theorem]] requires both a lower representation threshold $k$ almost everywhere
and $\limsup A(x)B(x)/x\le k$. A bounded representation function $1\le r(n)\le
M$ eventually gives only

$$
A(x)B(x)\le\sum_{n\le2x}r(n)\le2Mx+O(1),
$$

not the needed product hypothesis with $k=1$. The perfect-complement
classification in
[[../library/additive_bases/barany_et_al_2023_lagrange_like_spectrum_perfect_additive_complements/_index|Bárány
and collaborators]] concerns unique representations. The existing research
already separates constant and periodic representation functions from bounded,
persistently varying ones. These source statements do not bridge the latter
case. The proposed construction in Theorem 1.1 addresses it directly.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_bases/barany_et_al_2023_lagrange_like_spectrum_perfect_additive_complements/_index|barany_et_al_2023_lagrange_like_spectrum_perfect_additive_complements]]
- [[../library/additive_bases/borwein_et_al_2005_old_conjecture_erdos_turan_additive_bases/_index|borwein_et_al_2005_old_conjecture_erdos_turan_additive_bases]]
- [[../library/additive_bases/borwein_et_al_2005_old_conjecture_erdos_turan_additive_bases/theorem_1_1|borwein_et_al_2005_old_conjecture_erdos_turan_additive_bases / theorem_1_1]]
- [[../library/additive_bases/fang_sandor_2022_function_sx_additive_complements/_index|fang_sandor_2022_function_sx_additive_complements]]
- [[../library/additive_bases/fang_sandor_2022_sets_sum_difference_structure/_index|fang_sandor_2022_sets_sum_difference_structure]]
- [[../library/additive_bases/grekos_et_al_2003_erdos_turan_conjecture/_index|grekos_et_al_2003_erdos_turan_conjecture]]
- [[../library/additive_bases/grekos_et_al_2003_erdos_turan_conjecture/lemma_2_2|grekos_et_al_2003_erdos_turan_conjecture / lemma_2_2]]
- [[../library/additive_bases/grekos_et_al_2003_erdos_turan_conjecture/lemma_5_4|grekos_et_al_2003_erdos_turan_conjecture / lemma_5_4]]
- [[../library/additive_bases/grekos_et_al_2003_erdos_turan_conjecture/theorem_2_1|grekos_et_al_2003_erdos_turan_conjecture / theorem_2_1]]
- [[../library/additive_bases/grekos_et_al_2003_erdos_turan_conjecture/theorem_6_9|grekos_et_al_2003_erdos_turan_conjecture / theorem_6_9]]
- [[../library/additive_bases/howe_et_al_2026_balanced_additive_complements_bounded_representation_functions/_index|howe_et_al_2026_balanced_additive_complements_bounded_representation_functions]]
- [[../library/additive_bases/howe_et_al_2026_balanced_additive_complements_bounded_representation_functions/theorem_1_1|howe_et_al_2026_balanced_additive_complements_bounded_representation_functions / theorem_1_1]]
- [[../library/additive_bases/konstantoulas_2013_lower_bounds_conjecture_erdos_turan/_index|konstantoulas_2013_lower_bounds_conjecture_erdos_turan]]
- [[../library/additive_bases/ma_2022_note_additive_complements/_index|ma_2022_note_additive_complements]]
- [[../library/additive_bases/narkiewicz_1960_remarks_conjecture_hanani_additive_number_theory/_index|narkiewicz_1960_remarks_conjecture_hanani_additive_number_theory]]
- [[../library/additive_bases/nathanson_2003_generalized_additive_bases_konigs_lemma_erdos_turan_conjecture/_index|nathanson_2003_generalized_additive_bases_konigs_lemma_erdos_turan_conjecture]]
- [[../library/additive_bases/nathanson_2003_generalized_additive_bases_konigs_lemma_erdos_turan_conjecture/theorem_6|nathanson_2003_generalized_additive_bases_konigs_lemma_erdos_turan_conjecture / theorem_6]]
- [[../library/additive_bases/nathanson_2013_additive_systems_theorem_de_bruijn/_index|nathanson_2013_additive_systems_theorem_de_bruijn]]
- [[../library/additive_bases/nathanson_2013_additive_systems_theorem_de_bruijn/lemma_2|nathanson_2013_additive_systems_theorem_de_bruijn / lemma_2]]
- [[../library/additive_bases/nathanson_2013_additive_systems_theorem_de_bruijn/theorem_2|nathanson_2013_additive_systems_theorem_de_bruijn / theorem_2]]
- [[../library/additive_bases/nathanson_2013_additive_systems_theorem_de_bruijn/theorem_3|nathanson_2013_additive_systems_theorem_de_bruijn / theorem_3]]

<!-- END problem library links -->
