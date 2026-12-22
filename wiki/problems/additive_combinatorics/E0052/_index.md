---
name: problems/additive_combinatorics/E0052
title: Problem 52
desc: |
  For every $\epsilon>0$ and every nonempty finite set $A$ of integers,
  $\max(|A+A|,|AA|)\gg_\epsilon |A|^{2-\epsilon}$.
tags:
- Number theory
- Additive combinatorics
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T03:05:49Z
---

# Problem 52

[[problems/additive_combinatorics/_index|..]]

[[problems/additive_combinatorics/E0052/claims/_index|claims/]]: The 2 claim pages of Problem 52, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $A$ be a finite set of integers. Is it true that for every
$\epsilon>0$

$$
\max( \lvert A+A\rvert,\lvert AA\rvert)\gg_\epsilon \lvert A\rvert^{2-\epsilon}?
$$

**Status.** Yes. The
[[problems/additive_combinatorics/E0052/claims/2026_12_14_jxzd123452|Lean proof]]
posted by Xihe Qiu gives the bound for every nonempty finite set of
integers. For each $\epsilon>0$ one positive constant $C_\epsilon$ works for
all such sets, including those with zero or negative elements.

**Source.** [erdosproblems.com/52](https://www.erdosproblems.com/52), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #52,
https://www.erdosproblems.com/52.

**References.**

- [BSSZ26] T. F. Bloom, W. Sawin, C. Schildkraut, D. Zhelezov, The sum-product
  conjecture is false for real numbers. arXiv:2605.28781 (2026).
- [BaLu19] Abdul Basit, Ben Lund, An improved sum-product bound for quaternions.
  SIAM J. Discrete Math. 33 (2019), no. 2, 1044-1060.
- [Cu25] A. Cushman, A Note on the Sum-Product Problem and the Convex Sumset
  Problem. arXiv:2512.13849 (2025).
- [Er91] Erdős, P., Problems and results in combinatorial analysis and
  combinatorial number theory. Graph theory, combinatorics, and applications,
  Vol. 1 (Kalamazoo, MI, 1988) (1991), 397-406.
- [ErSz83] Erdős, P. and Szemerédi, E., On sums and products of integers.
  Studies in pure mathematics (1983), 213-218.
- [MoSt23] Mohammadi, Ali and Stevens, Sophie, Attaining the exponent 5/4 for
  the sum-product problem in finite fields. Int. Math. Res. Not. IMRN (2023),
  3516-3532.

**Formalization.** The
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/52.lean)
and Qiu's
[[../library/additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/integer_sum_product|registered theorem]]
both take $0<\epsilon<1$ and allow the empty set. Qiu also states a
[[../library/additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/sum_product_all_positive|nonempty-set version]]
for every $\epsilon>0$. Sanjay Keerthan reports a separate Lean derivation
from the number-field theorem in Andrew Sutherland's edition.

## Current assessment

Qiu's proof combines entropy and sampling estimates with a covering
argument for rational tuples and a cancellation estimate for Laurent
polynomials. The latter uses logarithmic Jacobian bounds from OpenAI's
Lean development of Vojta's conjecture.

The range $0<\epsilon<1$ suffices. For $\epsilon\ge1$ and $b\in A$,
the translate $A+b$ lies in $A+A$, so $|A+A|\ge|A|\ge|A|^{2-\epsilon}$.
This gives constant one for every nonempty $A$ in that range. The
asymptotic question needs no convention for $0^0$ when $A$ is empty.

Alpöge, an anonymous collaborator and Claude claim a
[[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_52|number-field estimate]]
that would apply to the image of $A$ in $\mathbb Q$ with degree bound
one and two terms.

The integer theorem also gives the estimate for rational sets. For a
nonempty finite $A\subset\mathbb Q$ choose a positive common denominator
$q$. Then $qA\subset\mathbb Z$, $|qA|=|A|$, $|qA+qA|=|A+A|$ and
$|(qA)(qA)|=|AA|$. The construction in
[[../library/additive_combinatorics/bloom_2026_sum_product_conjecture_is_false_real/_index|Bloom–Sawin–Schildkraut–Zhelezov,
Theorem 1.2]] instead lies in rings of integers of totally real number fields
of growing degree.

A number field of degree greater than one cannot embed into $\mathbb Q$.
The image of an irrational element would be a rational root of its
irreducible minimal polynomial. Rational approximation need not preserve
exact product coincidences. In fact, the rational bound rules out any
transfer preserving the three cardinalities for arbitrarily large examples
with $\max(|A+A|,|AA|)\le |A|^{2-c}$ for a fixed $c>0$. Taking
$\epsilon=c/2$ would give $|A|^{c/2}\le1/C_{c/2}$.

## Known Results

- Bloom, Sawin, Schildkraut and Zhelezov [BSSZ26] state a counterexample
  over the reals using fields of growing degree.
- The
  [[problems/additive_combinatorics/E0052/claims/2026_12_07_alpoge_claude|Alpöge–Anonymous–Claude announcement]]
  of 7 December 2026 claims the estimate for all fixed degree bounds.
  Keerthan's 17 December formalization specializes it to the integers.
- [[problems/additive_combinatorics/E0052/claims/2026_12_14_jxzd123452|Qiu's proof]]
  of 14 December 2026 gives the integer bound for every positive loss
  on nonempty sets.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_combinatorics/agrawal_et_al_2025_more_sum_product_problem_integers_few_prime_factors/_index|agrawal_et_al_2025_more_sum_product_problem_integers_few_prime_factors]]
- [[../library/additive_combinatorics/alon_2020_sums_products_ratios_along_edges_graph/_index|alon_2020_sums_products_ratios_along_edges_graph]]
- [[../library/additive_combinatorics/alon_2020_sums_products_ratios_along_edges_graph/theorem_5|alon_2020_sums_products_ratios_along_edges_graph / theorem_5]]
- [[../library/additive_combinatorics/alon_2020_sums_products_ratios_along_edges_graph/theorem_7|alon_2020_sums_products_ratios_along_edges_graph / theorem_7]]
- [[../library/additive_combinatorics/balog_wooley_2015_low_energy_decomposition_theorem/_index|balog_wooley_2015_low_energy_decomposition_theorem]]
- [[../library/additive_combinatorics/balog_wooley_2015_low_energy_decomposition_theorem/theorem_1_1|balog_wooley_2015_low_energy_decomposition_theorem / theorem_1_1]]
- [[../library/additive_combinatorics/balog_wooley_2015_low_energy_decomposition_theorem/theorem_1_2|balog_wooley_2015_low_energy_decomposition_theorem / theorem_1_2]]
- [[../library/additive_combinatorics/basit_2019_improved_sum_product_bound_quaternions/_index|basit_2019_improved_sum_product_bound_quaternions]]
- [[../library/additive_combinatorics/basit_2019_improved_sum_product_bound_quaternions/theorem_1_2|basit_2019_improved_sum_product_bound_quaternions / theorem_1_2]]
- [[../library/additive_combinatorics/bloom_2026_sum_product_conjecture_is_false_real/_index|bloom_2026_sum_product_conjecture_is_false_real]]
- [[../library/additive_combinatorics/bourgain_chang_2009_sum_product_theorems_algebraic_number_fields/_index|bourgain_chang_2009_sum_product_theorems_algebraic_number_fields]]
- [[../library/additive_combinatorics/bourgain_chang_2009_sum_product_theorems_algebraic_number_fields/corollary_12|bourgain_chang_2009_sum_product_theorems_algebraic_number_fields / corollary_12]]
- [[../library/additive_combinatorics/bourgain_chang_2009_sum_product_theorems_algebraic_number_fields/corollary_14|bourgain_chang_2009_sum_product_theorems_algebraic_number_fields / corollary_14]]
- [[../library/additive_combinatorics/bourgain_chang_2009_sum_product_theorems_algebraic_number_fields/proposition_10|bourgain_chang_2009_sum_product_theorems_algebraic_number_fields / proposition_10]]
- [[../library/additive_combinatorics/bourgain_chang_2009_sum_product_theorems_algebraic_number_fields/proposition_13|bourgain_chang_2009_sum_product_theorems_algebraic_number_fields / proposition_13]]
- [[../library/additive_combinatorics/bourgain_chang_2009_sum_product_theorems_algebraic_number_fields/proposition_6|bourgain_chang_2009_sum_product_theorems_algebraic_number_fields / proposition_6]]
- [[../library/additive_combinatorics/bourgain_chang_2009_sum_product_theorems_algebraic_number_fields/theorem_11|bourgain_chang_2009_sum_product_theorems_algebraic_number_fields / theorem_11]]
- [[../library/additive_combinatorics/chang_2003_erdos_szemeredi_problem_sum_set_product_set/_index|chang_2003_erdos_szemeredi_problem_sum_set_product_set]]
- [[../library/additive_combinatorics/chang_2003_erdos_szemeredi_problem_sum_set_product_set/theorem_1|chang_2003_erdos_szemeredi_problem_sum_set_product_set / theorem_1]]
- [[../library/additive_combinatorics/cushman_2025_note_sum_product_problem_convex_sumset/_index|cushman_2025_note_sum_product_problem_convex_sumset]]
- [[../library/additive_combinatorics/erdos_1983_sums_products_integers/_index|erdos_1983_sums_products_integers]]
- [[../library/additive_combinatorics/erdos_1983_sums_products_integers/lemma_p217|erdos_1983_sums_products_integers / lemma_p217]]
- [[../library/additive_combinatorics/erdos_1983_sums_products_integers/theorem_1|erdos_1983_sums_products_integers / theorem_1]]
- [[../library/additive_combinatorics/hanson_et_al_2023_sum_product_problem_integers_few_prime_factors/_index|hanson_et_al_2023_sum_product_problem_integers_few_prime_factors]]
- [[../library/additive_combinatorics/huang_2026_autonomous_disproofs_sum_product_real/_index|huang_2026_autonomous_disproofs_sum_product_real]]
- [[../library/additive_combinatorics/huang_2026_autonomous_disproofs_sum_product_real/theorem_1|huang_2026_autonomous_disproofs_sum_product_real / theorem_1]]
- [[../library/additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/_index|jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers]]
- [[../library/additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/integer_sum_product|jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers / integer_sum_product]]
- [[../library/additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/sum_product_all_positive|jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers / sum_product_all_positive]]
- [[../library/additive_combinatorics/mohammadi_2023_attaining_exponent_5_4_sum_product/_index|mohammadi_2023_attaining_exponent_5_4_sum_product]]
- [[../library/additive_combinatorics/roche_newton_et_al_2026_more_sum_product_type_counterexamples_products_shifts_aa/_index|roche_newton_et_al_2026_more_sum_product_type_counterexamples_products_shifts_aa]]
- [[../library/additive_combinatorics/solymosi_2009_bounding_multiplicative_energy_sumset/_index|solymosi_2009_bounding_multiplicative_energy_sumset]]
- [[../library/additive_combinatorics/solymosi_2009_bounding_multiplicative_energy_sumset/corollary_2_2|solymosi_2009_bounding_multiplicative_energy_sumset / corollary_2_2]]
- [[../library/additive_combinatorics/vu_et_al_2007_mapping_incidences/_index|vu_et_al_2007_mapping_incidences]]
- [[../library/additive_combinatorics/vu_et_al_2007_mapping_incidences/theorem_1_1|vu_et_al_2007_mapping_incidences / theorem_1_1]]
- [[../library/additive_combinatorics/vu_et_al_2007_mapping_incidences/theorem_3_2|vu_et_al_2007_mapping_incidences / theorem_3_2]]
- [[../library/additive_combinatorics/zhelezov_palvolgyi_2020_query_complexity_polynomial_freiman_ruzsa_conjecture/_index|zhelezov_palvolgyi_2020_query_complexity_polynomial_freiman_ruzsa_conjecture]]
- [[../library/additive_combinatorics/zhelezov_palvolgyi_2020_query_complexity_polynomial_freiman_ruzsa_conjecture/lemma_4_1|zhelezov_palvolgyi_2020_query_complexity_polynomial_freiman_ruzsa_conjecture / lemma_4_1]]
- [[../library/additive_combinatorics/zhelezov_palvolgyi_2020_query_complexity_polynomial_freiman_ruzsa_conjecture/proposition_1_5|zhelezov_palvolgyi_2020_query_complexity_polynomial_freiman_ruzsa_conjecture / proposition_1_5]]
- [[../library/additive_combinatorics/zhelezov_palvolgyi_2020_query_complexity_polynomial_freiman_ruzsa_conjecture/theorem_1_1|zhelezov_palvolgyi_2020_query_complexity_polynomial_freiman_ruzsa_conjecture / theorem_1_1]]
- [[../library/additive_combinatorics/zhelezov_palvolgyi_2020_query_complexity_polynomial_freiman_ruzsa_conjecture/theorem_1_2|zhelezov_palvolgyi_2020_query_complexity_polynomial_freiman_ruzsa_conjecture / theorem_1_2]]
- [[../library/additive_combinatorics/zhelezov_palvolgyi_2020_query_complexity_polynomial_freiman_ruzsa_conjecture/theorem_1_3|zhelezov_palvolgyi_2020_query_complexity_polynomial_freiman_ruzsa_conjecture / theorem_1_3]]
- [[../library/additive_combinatorics/zhelezov_palvolgyi_2020_query_complexity_polynomial_freiman_ruzsa_conjecture/theorem_1_4|zhelezov_palvolgyi_2020_query_complexity_polynomial_freiman_ruzsa_conjecture / theorem_1_4]]
- [[../library/discrete_geometry/erdos_1981_applications_graph_theory_combinatorial_methods_number/_index|erdos_1981_applications_graph_theory_combinatorial_methods_number]]
- [[../library/discrete_geometry/erdos_1981_applications_graph_theory_combinatorial_methods_number/sums_products_p146|erdos_1981_applications_graph_theory_combinatorial_methods_number / sums_products_p146]]
- [[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/_index|sutherland_2026_verification_alpoge_anonymous_claude]]
- [[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_52|sutherland_2026_verification_alpoge_anonymous_claude / erdos_52]]

<!-- END problem library links -->
