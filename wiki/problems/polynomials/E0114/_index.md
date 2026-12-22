---
name: problems/polynomials/E0114
title: Problem 114
desc: |
  Among monic complex polynomials of degree $n\ge1$, $z^n-1$
  maximizes the length of the unit lemniscate. The maximizer
  is unique up to translation and rotation.
tags:
- Polynomials
- Analysis
status: solved
claim: proved
erdosproblems_label: falsifiable
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T06:38:29Z
---

# Problem 114

[[problems/polynomials/_index|..]]

[[problems/polynomials/E0114/claims/_index|claims/]]: The 8 claim pages of Problem 114, one per claimant's result; the problem's standing derives from them.

***

**Statement.** If $p(z)\in\mathbb{C}[z]$ is a monic polynomial of degree $n$
then is the length of the curve $\{ z\in \mathbb{C} : \lvert p(z)\rvert=1\}$
maximised when $p(z)=z^n-1$?

**Formulation.** Take $n\ge1$ and ordinary Euclidean arclength
of the level set, counted without multiplicity. The monic
constant $1$ has the entire plane as its level set.

**Status.** Yes. [[problems/polynomials/E0114/claims/2026_11_09_zhang|Teng Zhang]]
proved the bound in every positive degree, with equality exactly
for $p(z)=(z-z_0)^n-e^{i\theta}$, where $z_0\in\mathbb C$
and $\theta\in\mathbb R$.

**Source.** [erdosproblems.com/114](https://www.erdosproblems.com/114), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #114,
https://www.erdosproblems.com/114.

**References.**

- [Bo95] Borwein, Peter, The arc length of the lemniscate $\{|p(z)|=1\}$. Proc.
  Amer. Math. Soc. (1995), 797-799.
- [Da07] Danchenko, V. I., The lengths of lemniscates. Variations of rational
  functions. Mat. Sb. 198 (2007), no. 8, 51-58.
- [Do61] Dol\v zenko, E. P., Some estimates concerning algebraic hypersurfaces
  and derivatives of rational functions. Dokl. Akad. Nauk SSSR (1961),
  1287-1290.
- [EHP58] Erdős, P. and Herzog, F. and Piranian, G., Metric properties of
  polynomials. J. Analyse Math. (1958), 125-148.
- [ErHa99] Eremenko, Alexandre and Hayman, Walter, On the length of lemniscates.
  Michigan Math. J. 46 (1999), no. 2, 409-415.
- [FrNa09] Fryntov, Alexander and Nazarov, Fedor, New estimates for the length
  of the Erd\H os-Herzog-Piranian lemniscate. In Linear and Complex Analysis,
  Amer. Math. Soc. Transl. Ser. 2, 226 (2009), 49-60.
- [Ha74] Hayman, W. K., Research problems in function theory: new problems.
  (1974), 155-180.
- [Po59] Pommerenke, Ch., On some problems by Erdős, Herzog and Piranian.
  Michigan Math. J. 6 (1959), no. 3, 221--225, DOI 10.1307/mmj/1028998227.
  Theorem 2, p. 222: "If $E$ is connected, the length of $C$ is at least $2\pi$,
  with equality only for $f(z)=z^n$", $C$ the lemniscate $|f(z)|=1$ and $E$ its
  interior; this is the result behind the erdosproblems.com remark that
  Pommerenke [Po59] settled the connected-case question of [EHP58]. The paper
  does not treat this page's question, whether $z^n-1$ maximizes the length.
  Library home:
  [[../library/analysis/pommerenke_1959_some_problems_erdos_herzog_piranian/_index|pommerenke_1959_some_problems_erdos_herzog_piranian]]
  and its
  [[../library/analysis/pommerenke_1959_some_problems_erdos_herzog_piranian/theorem_2|theorem_2]]
  page.
- [Po61] Pommerenke, Ch., On metric properties of complex polynomials. Michigan
  Math. J. 8 (1961), no. 2, 97--115, doi:10.1307/mmj/1028998561; the sentence on
  Problem 12a and Theorem 9, p. 104. Library home:
  [[../library/analysis/pommerenke_1961_metric_properties_complex_polynomials/_index|pommerenke_1961_metric_properties_complex_polynomials]]
  and its result page
  [[../library/analysis/pommerenke_1961_metric_properties_complex_polynomials/theorem_9|theorem_9]].
- [Ta25] T. Tao, The maximal length of the Erdős-Herzog-Piranian leminscate
  length in high degree. arXiv:2512.12455 (2025).
- [Va99] Various, Some of Paul's favorite problems. Booklet produced for the
  conference "Paul Erdős and his mathematics", Budapest, July 1999 (1999).
- [Wa98] Wang, Chunjie, The arc length of the lemniscate $\lvert w^2+c\rvert=1$.
  Acta Math. Sci. (Chin. Ed.) 18 (1998), no. 3, 297–301; Zbl 0926.31001.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/114.lean),
added on 9 October 2026. Zhang's Lean development is described on
[[problems/polynomials/E0114/claims/2026_11_09_zhang|his claim page]].

## Current assessment

The maximum in degree $n$ is
$2^{1/n}B(1/(2n),1/2)$, where $B$ is the beta function.
For $n=1$ every monic affine polynomial gives a unit circle.
In higher degrees Zhang's
[[../library/polynomials/zhang_2026_proof_erdos_herzog_piranian_lemniscate_conjecture/theorem_1_3|Theorem 1.3]]
uses a variation of the critical values to show that every
maximizer has its critical values on the unit circle. Deforming
the circle to a line allows a comparison by counting missing
intersections with straight lines. The resulting length deficit
rules out two distinct critical values. If the only critical
value is $v$, counting zeros of $p'$ forces $p-v$ to have one
distinct root. Conversely, translation and rotation carry each
polynomial in the equality class to the model without changing
length.

The cubic comparison uses
[[problems/polynomials/E0114/claims/2026_05_20_dahlke|B. E. Dahlke's argument]],
including strictness when two unit critical values differ.
The proof uses computer-assisted bounds in degrees 4 through
255 and uniform estimates in higher degrees. The
[[problems/polynomials/E0114/claims/evidence/verify/whole_claim/_index|written review]]
includes local replacements for the numerical calculations.

### Earlier results and other approaches

[[problems/polynomials/E0114/claims/1998_01_01_wang|Wang]]
and [[problems/polynomials/E0114/claims/1999_09_01_eremenko_hayman|Eremenko and Hayman]]
proved the quadratic case. General bounds on the maximal length
$f(n)$ include $f(n)\le2\pi n$ [Da07] and
$f(n)\le2n+O(n^{7/8})$ [FrNa09].
[[problems/polynomials/E0114/claims/2025_12_13_tao|Tao's preprint]]
claims the inequality with uniqueness up to translation and
rotation for all sufficiently large degrees. Its
[[../library/polynomials/tao_2025_maximal_length_erdos_herzog_piranian_lemniscate/_index|Remark 1.3]]
explains the effectivity of the constants. Zhang treats the
large degrees directly.

Dahlke announced the cubic result on 21 May 2026.
[[problems/polynomials/E0114/claims/2026_08_22_chatelet|Chatelet's separate cubic claim]]
uses a reduction whose formal statement at the cited version
has a false hypothesis. The formal implication is vacuous.
[[problems/polynomials/E0114/claims/2026_03_23_mendoza|Mendoza]]
withdrew a search over degrees 3 through 14 on 1 October 2026.
The lengths and margins were estimates and half the coefficient
box was omitted for $n\ge6$. A research note posted on
10 August 2026 describes partial progress on degree four.

**A separate cubic proof.**
[[problems/polynomials/E0114/claims/2026_10_19_plasma_ai|Plasma AI's cubic argument]]
uses a different one-parameter comparison.
[[research/erdos_114/cubic_extremizer_reduction|Cubic extremizers with critical values on the unit circle]] gives the
argument and source boundaries: an existential reduction of a cubic lemniscate
maximizer to a compact real family. The project claim
[[theory/polynomials/L144_cubic_lemniscate_length/_index|L144]] proves the
inequality for that family with a written reduction to explicit integrals and
ball-arithmetic bounds, and with Lemmas 4 and 5 of [ErHa99] and the
deformation in the proof of Lemma 5 deduces that $z^3-1$ maximizes the length
among monic complex cubics and is the only maximizer up to rotation and
translation. Its [independently graded whole-claim examination](../../../theory/polynomials/L144_cubic_lemniscate_length/evidence/verify/_index.md)
warrants tier 1 for this computer-assisted degree-3 result, with the source,
arithmetic and exposure qualifications retained on L144. This
argument treats degree three only.

For degree four, the
[[research/erdos_114/_index|quartic research account]] combines compact
coordinates, an explicit small-curvature estimate and certified strict
bounds on both collision pencils, all at author-recorded tier 0. Practical
neighborhoods of those pencils and the regular two-dimensional complement
remain unresolved; these results do not establish the full quartic bound.
In every degree, the author-recorded identities
[[theory/polynomials/L290_lemniscate_length_variation/_index|L290]] and
[[theory/polynomials/L291_lemniscate_length_green_identity/_index|L291]]
write the logarithm of the length of a polynomial with unit critical values
over that of $z^n-1$ as a Green integral of $4/n$ minus an arclength
variance $\beta$. The inequality $\beta\ge4/n$ is unproved, so they settle
no degree
([[research/erdos_114/all_degree_variance|all-degree variance page]]).

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/analysis/pommerenke_1959_some_problems_erdos_herzog_piranian/_index|pommerenke_1959_some_problems_erdos_herzog_piranian]]
- [[../library/analysis/pommerenke_1959_some_problems_erdos_herzog_piranian/theorem_2|pommerenke_1959_some_problems_erdos_herzog_piranian / theorem_2]]
- [[../library/analysis/pommerenke_1961_metric_properties_complex_polynomials/_index|pommerenke_1961_metric_properties_complex_polynomials]]
- [[../library/analysis/pommerenke_1961_metric_properties_complex_polynomials/theorem_9|pommerenke_1961_metric_properties_complex_polynomials / theorem_9]]
- [[../library/polynomials/danchenko_2007_lengths_lemniscates/_index|danchenko_2007_lengths_lemniscates]]
- [[../library/polynomials/danchenko_2007_lengths_lemniscates/lemma_1|danchenko_2007_lengths_lemniscates / lemma_1]]
- [[../library/polynomials/danchenko_2007_lengths_lemniscates/theorem_1|danchenko_2007_lengths_lemniscates / theorem_1]]
- [[../library/polynomials/danchenko_2007_lengths_lemniscates/theorem_2|danchenko_2007_lengths_lemniscates / theorem_2]]
- [[../library/polynomials/erdos_1958_metric_properties_polynomials/_index|erdos_1958_metric_properties_polynomials]]
- [[../library/polynomials/erdos_1958_metric_properties_polynomials/problem_12|erdos_1958_metric_properties_polynomials / problem_12]]
- [[../library/polynomials/eremenko_1999_length_lemniscates/_index|eremenko_1999_length_lemniscates]]
- [[../library/polynomials/eremenko_1999_length_lemniscates/lemma_1|eremenko_1999_length_lemniscates / lemma_1]]
- [[../library/polynomials/eremenko_1999_length_lemniscates/lemma_4|eremenko_1999_length_lemniscates / lemma_4]]
- [[../library/polynomials/eremenko_1999_length_lemniscates/lemma_5|eremenko_1999_length_lemniscates / lemma_5]]
- [[../library/polynomials/eremenko_1999_length_lemniscates/lemma_6|eremenko_1999_length_lemniscates / lemma_6]]
- [[../library/polynomials/eremenko_1999_length_lemniscates/remark_p5|eremenko_1999_length_lemniscates / remark_p5]]
- [[../library/polynomials/eremenko_1999_length_lemniscates/theorem_1|eremenko_1999_length_lemniscates / theorem_1]]
- [[../library/polynomials/eremenko_1999_length_lemniscates/theorem_2|eremenko_1999_length_lemniscates / theorem_2]]
- [[../library/polynomials/fryntov_2009_new_estimates_length_erdos_herzog/_index|fryntov_2009_new_estimates_length_erdos_herzog]]
- [[../library/polynomials/fryntov_2009_new_estimates_length_erdos_herzog/estimate_p11|fryntov_2009_new_estimates_length_erdos_herzog / estimate_p11]]
- [[../library/polynomials/fryntov_2009_new_estimates_length_erdos_herzog/estimate_p17|fryntov_2009_new_estimates_length_erdos_herzog / estimate_p17]]
- [[../library/polynomials/fryntov_2009_new_estimates_length_erdos_herzog/local_maximum_p4|fryntov_2009_new_estimates_length_erdos_herzog / local_maximum_p4]]
- [[../library/polynomials/tao_2025_maximal_length_erdos_herzog_piranian_lemniscate/_index|tao_2025_maximal_length_erdos_herzog_piranian_lemniscate]]
- [[../library/polynomials/tao_2025_maximal_length_erdos_herzog_piranian_lemniscate/lemma_3_2|tao_2025_maximal_length_erdos_herzog_piranian_lemniscate / lemma_3_2]]
- [[../library/polynomials/tao_2025_maximal_length_erdos_herzog_piranian_lemniscate/proposition_1_2|tao_2025_maximal_length_erdos_herzog_piranian_lemniscate / proposition_1_2]]
- [[../library/polynomials/tao_2025_maximal_length_erdos_herzog_piranian_lemniscate/theorem_1_1|tao_2025_maximal_length_erdos_herzog_piranian_lemniscate / theorem_1_1]]
- [[../library/polynomials/wang_2026_proposed_complete_solution_erdos_problem_1038/_index|wang_2026_proposed_complete_solution_erdos_problem_1038]]
- [[../library/polynomials/zhang_2026_proof_erdos_herzog_piranian_lemniscate_conjecture/_index|zhang_2026_proof_erdos_herzog_piranian_lemniscate_conjecture]]
- [[../library/polynomials/zhang_2026_proof_erdos_herzog_piranian_lemniscate_conjecture/theorem_1_3|zhang_2026_proof_erdos_herzog_piranian_lemniscate_conjecture / theorem_1_3]]

<!-- END problem library links -->
