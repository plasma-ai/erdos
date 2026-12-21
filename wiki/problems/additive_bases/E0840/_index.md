---
name: problems/additive_bases/E0840
title: Problem 840
desc: |
  Asks how fast the largest quasi-Sidon subset of $\{1,\ldots,N\}$ grows, where
  $A$ is quasi-Sidon if $\lvert A+A\rvert=(1+o(1))\binom{\lvert A\rvert}{2}$.
tags:
- Additive combinatorics
- Sidon sets
status: claimed
claim: answered
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:33:13Z
---

# Problem 840

[[problems/additive_bases/_index|..]]

[[problems/additive_bases/E0840/claims/_index|claims/]]: The 2 claim pages of Problem 840, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Let $f(N)$ be the size of the largest quasi-Sidon subset
$A\subset\{1,\ldots,N\}$, where we say that $A$ is quasi-Sidon if

$$
\lvert A+A\rvert=(1+o(1))\binom{\lvert A\rvert}{2}.
$$

How does $f(N)$ grow?

**Status.** [[problems/additive_bases/E0840/claims/2026_12_11_davis|Davis]]
and
[[problems/additive_bases/E0840/claims/2026_12_12_howe_huffman_kohlmeyer_kruer|Howe, Huffman, Kohlmeyer and Kruer]]
claim $f(N)=(\sqrt{2/C}+o(1))\sqrt N$, where $C$ is the infimum of
$\|\rho*\rho\|_\infty$ over probability densities on $[0,1]$ extended by
zero. They leave the numerical value of $C$ open.

**Source.** [erdosproblems.com/840](https://www.erdosproblems.com/840), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #840,
https://www.erdosproblems.com/840.

**References.**

- [Er81h] Erdős, P., Some problems and results on additive and multiplicative
  number theory. Analytic number theory (Philadelphia, Pa., 1980) (1981),
  171-182.
- [ErFr91] Erdős, P. and Freud, R., On sums of a Sidon-sequence. J. Number
  Theory 38 (1991), no. 2, 196--205, DOI 10.1016/0022-314X(91)90083-N. The
  Definition of a quasi-Sidon sequence, p. 203; the construction of
  $(2/\sqrt3+o(1))n^{1/2}$ elements, the trivial bound (37),
  $k\le(2+o(1))n^{1/2}$, and the unproved $1.98$ in its place, p. 204.
  Library home:
  [[../library/additive_bases/erdos_freud_1991_sums_sidon_sequence/_index|erdos_freud_1991_sums_sidon_sequence]];
  result page
  [[../library/additive_bases/erdos_freud_1991_sums_sidon_sequence/definition_p203|Definition (p. 203)]].
- [Pi06] Pikhurko, Oleg, Dense edge-magic graphs and thin additive bases.
  Discrete Math. (2006), 2097-2107.

**Formalization.** The
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/840.lean)
asks for the supremum of attainable coefficients. Both claims include Lean
statements of attainment and of the upper bound for all families.

## Current assessment

The $o(1)$ condition concerns families $A_N$ of growing size. A sharp answer
bounds $\limsup |A_N|/\sqrt N$ for each such family and realizes the same
coefficient as a limit along all $N$. Both claims give these conclusions.
The coefficient is specified by a separate optimization problem.

Davis uses densities. Howe and coauthors use rational probability vectors
$w$ of length $B$ and the infimum of $B\|w*w\|_\infty$ for discrete
convolution. These are the same optimization in the following sense. The
step density of height $Bw_i$ on the $i$th cell of width $1/B$ has that
peak. Davis's note describes approximation in the other direction by
smoothing, rescaling and taking cell averages. At each fixed width the
peak is continuous in the weights, so rational approximation suffices.

The comparison covers the two written claims and concluding Lean statements,
without independent proof review, replay or a comprehensive search.

## Known Results

The
[[research/sidon_extension_interfaces/constants_and_polynomial_images|comparison of Sidon constants]]
discusses the Erdős–Freud construction with coefficient $2/\sqrt3$ and
[[../library/additive_bases/pikhurko_2006_dense_edge_magic_graphs_thin_additive/theorem_3|Pikhurko's Theorem 3]],
which gives the upper coefficient
$(1/4+1/(\pi+2)^2)^{-1/2}=1.863\ldots$.

[[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_840|Davis's construction]]
claims to attain the autoconvolution upper bound, which the online edition
also attributes to Jamar Johnson.
[[../library/additive_bases/howe_et_al_2026_elementary_proof_sharp_bound_quasi_sidon_sets/theorem_1|Theorem 1 of Howe and coauthors]]
uses a discrete construction with blocks of digits.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_bases/erdos_1981_problems_results_additive_multiplicative_number_theory/_index|erdos_1981_problems_results_additive_multiplicative_number_theory]]
- [[../library/additive_bases/erdos_1981_problems_results_additive_multiplicative_number_theory/construction_p175|erdos_1981_problems_results_additive_multiplicative_number_theory / construction_p175]]
- [[../library/additive_bases/erdos_1981_problems_results_additive_multiplicative_number_theory/question_p175|erdos_1981_problems_results_additive_multiplicative_number_theory / question_p175]]
- [[../library/additive_bases/erdos_freud_1991_sums_sidon_sequence/_index|erdos_freud_1991_sums_sidon_sequence]]
- [[../library/additive_bases/erdos_freud_1991_sums_sidon_sequence/definition_p203|erdos_freud_1991_sums_sidon_sequence / definition_p203]]
- [[../library/additive_bases/howe_et_al_2026_elementary_proof_sharp_bound_quasi_sidon_sets/_index|howe_et_al_2026_elementary_proof_sharp_bound_quasi_sidon_sets]]
- [[../library/additive_bases/howe_et_al_2026_elementary_proof_sharp_bound_quasi_sidon_sets/theorem_1|howe_et_al_2026_elementary_proof_sharp_bound_quasi_sidon_sets / theorem_1]]
- [[../library/additive_bases/pikhurko_2006_dense_edge_magic_graphs_thin_additive/_index|pikhurko_2006_dense_edge_magic_graphs_thin_additive]]
- [[../library/additive_bases/pikhurko_2006_dense_edge_magic_graphs_thin_additive/theorem_2|pikhurko_2006_dense_edge_magic_graphs_thin_additive / theorem_2]]
- [[../library/additive_bases/pikhurko_2006_dense_edge_magic_graphs_thin_additive/theorem_3|pikhurko_2006_dense_edge_magic_graphs_thin_additive / theorem_3]]
- [[../library/additive_bases/pikhurko_2006_dense_edge_magic_graphs_thin_additive/theorem_8|pikhurko_2006_dense_edge_magic_graphs_thin_additive / theorem_8]]
- [[../library/additive_bases/sarkozy_1997_additive_representation_functions/_index|sarkozy_1997_additive_representation_functions]]
- [[../library/additive_combinatorics/davis_2026_solved_conjectures/_index|davis_2026_solved_conjectures]]
- [[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_840|davis_2026_solved_conjectures / erdos_840]]

<!-- END problem library links -->
