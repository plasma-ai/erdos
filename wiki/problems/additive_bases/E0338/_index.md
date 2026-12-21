---
name: problems/additive_bases/E0338
title: Problem 338
desc: |
  Asks when a basis has a restricted order, defined with distinct summands only,
  and whether that order is bounded in terms of the ordinary order.
tags:
- Number theory
- Additive bases
status: open
claim: none
parts:
- existence
- boundedness
- equality
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:33:13Z
---

# Problem 338

[[problems/additive_bases/_index|..]]

[[problems/additive_bases/E0338/claims/_index|claims/]]: The 6 claim pages of Problem 338, one per claimant's result; the problem's standing derives from them.

***

**Statement.** The restricted order of a basis is the least integer $t$ (if it
exists) such that every large integer is the sum of at most $t$ distinct
summands from $A$. What are necessary and sufficient conditions that this
exists? Can it be bounded (when it exists) in terms of the order of the basis?
What are necessary and sufficient conditions that this is equal to the order of
the basis?

**Status.**
[[problems/additive_bases/E0338/claims/2026_11_15_chen_yang_zhao|Chen, Yang and Zhao]]
claim that the restricted order exists exactly when the finite subset sums
of $A$ meet every residue class modulo every positive integer.
[[problems/additive_bases/E0338/claims/2026_12_13_iqbal|Iqbal]]
claims a bound for the restricted order, when finite, in terms of the
ordinary order alone. A general criterion for equality of the two orders
remains open.

**Source.** [erdosproblems.com/338](https://www.erdosproblems.com/338), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #338,
https://www.erdosproblems.com/338.

**References.**

- [HHP07] Hegyvári, Norbert and Hennecart, Fran\c cois and Plagne, Alain, Answer
  to a question by Burr and Erdős on restricted addition, and related results.
  Combin. Probab. Comput. (2007), 747-756.
- [He05] Hennecart, Fran\c cois, On the restricted order of asymptotic bases of
  order two. Ramanujan J. (2005), 123-130.
- [Ke57] Kelly, John B., Restricted bases. Amer. J. Math. 79 (1957), no. 2,
  258-264, DOI 10.2307/2372681.
- [Pa33] Pall, Gordon, On Sums of Squares. Amer. Math. Monthly (1933), 10-18.
- [Sc54] Schinzel, A., Sur la décomposition des nombres naturels en sommes de
  nombres triangulaires distincts. Bull. Acad. Polon. Sci. Cl. III. (1954),
  409-410.

**Formalization.** The
[formal-conjectures file](https://github.com/google-deepmind/formal-conjectures/blob/9406e4c357d185bfeee98355c7e8c5b2be84080b/FormalConjectures/ErdosProblems/338.lean)
uses at most $h$ summands, a multiset for ordinary order and a finite set
for restricted order.
[Veljjanoski](https://github.com/veljjanoski/erdos338-palomar/tree/a699263d0f7cdce0e5b3026bce86eab30973d0f8)
states the positive-density existence result in Lean.
[Vogel](https://github.com/DanDaDaDanDan/lean/tree/34d1fa992deaf7efe86dd5c69c2b79bf75eb9630/Erdos338)
formalizes the criterion and the finite-deletion result of Chen, Yang and
Zhao.
[Niedzielski](https://github.com/ChironTheCentaur/formal-conjectures-proofs/blob/f3043aeea679b12dae5f447c0b11adab07bbde77/FormalConjecturesProofs/Erdos338RestrictedBasesFC.lean)
states Lean results for Bateman's example, two bounds at order $2$, the
squares and the Hegyvári–Hennecart–Plagne construction.
[Iqbal](https://github.com/abdulrahimiqbal/erdos338-bounded-by-order/tree/352b50d93607c6b39961820718e6f588265e7bec)
states the uniform bound and the two examples below in Lean.

## Current assessment

Write $h$ for the ordinary order and $R_h(A)$ for sums of at most $h$
distinct elements. If a finite restricted order exists then finite subset
sums meet every residue class, since every class contains arbitrarily large
integers. In the converse direction,
[[../library/additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order/theorem_2|Chen, Yang and Zhao]]
claim that a common bound on the sizes of the representing subsets works
for all moduli. A progression of restricted sums survives bounded
deletions. Reserving elements to shift the target into this progression
would give a finite restricted order.

The resulting bound depends on $A$. In the argument for
[[../library/additive_bases/iqbal_2026_uniform_bounds_restricted_order_asymptotic_additive_bases/theorem_1|Theorem 1]],
Iqbal claims a lower density of at least $2^{-h}$ for $R_h(A)$ and a
bound for the residue representatives depending only on $h$. These would
give the same upper bound for all bases of order $h$ with finite restricted
order. Neither argument characterizes equality with $h$.

This assessment covers the catalog and thread, [HHP07], the cited reports,
the preprint and Lean statements and Yu's Zenodo abstracts through
20 December 2026. The arguments of Chen, Yang and Zhao and of Iqbal
have not been independently verified or replayed here.

## Known Results

- Bateman's example, as given by Chen, Yang and Zhao on p. 2, is
  $\{1\}\cup h\mathbb N$ for $h\ge3$. The ordinary order is $h$, but
  subset sums have only residues $0,1$ modulo $h$.
- [[problems/additive_bases/E0338/claims/1957_04_01_kelly|Kelly]]
  proved the bound $4$ for classical bases of order $2$ and the bound $3$
  for asymptotic bases of order $2$ with counting function at least
  $Cx/\log\log x$ for some $C>0$.
  [[problems/additive_bases/E0338/claims/2005_03_01_hennecart|Hennecart]]
  proved the sharp bound $4$ for all asymptotic bases of order $2$.
  The erdosproblems.com remarks credit the latter bound to Kelly and the
  example attaining it to Hennecart.
- [[../library/additive_bases/hegyvari_2007_answer_question_burr_erdos_restricted_addition/theorem_4|Hegyvári, Hennecart and Plagne]]
  construct bases of order $h$ and restricted order $2^{h-2}+h-1$ for
  every $h\ge3$.
- [[problems/additive_bases/E0338/claims/2026_07_28_white|White]]
  claims that for eventually periodic bases the restricted order equals
  $h$ if every finite deletion leaves a basis of order $h$. His example
  of order $3$ has claimed restricted order $6$. The forum discussion of
  17 August 2026 also reports constructions at orders $4$ through $8$.
- [[problems/additive_bases/E0338/claims/2026_10_01_veljjanoski|Veljjanoski]]
  claims a bound $3\lceil8/\delta^2\rceil-2$ for sets of positive lower
  density $\delta$ remaining a basis after every finite deletion.
  [[../library/additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order/theorem_1|Chen, Yang and Zhao]]
  claim existence under the deletion hypothesis alone.
- Yi Yu claims the bound $3h$ for sparse bases, first when
  [the counting function](https://zenodo.org/records/24720991)
  $M(x)=1+|A\cap[1,x]|$ satisfies $M(x)^{h-1}=o(x)$, then for $h\ge2$
  when the [lower sumset](https://zenodo.org/records/24802037)
  $(h-1)(A\cup\{0\})$ has density zero. A
  [further note](https://zenodo.org/records/24802036) claims a thin
  subbasis with this bound when $M(x)\ll x^\alpha$ and
  $1/h\le\alpha<1/(h-1)$.
- Iqbal claims
  [[../library/additive_bases/iqbal_2026_uniform_bounds_restricted_order_asymptotic_additive_bases/theorem_3|examples]]
  of orders $3$ and $4$ with restricted orders $7$ and $16$ respectively.
  His
  [[../library/additive_bases/iqbal_2026_uniform_bounds_restricted_order_asymptotic_additive_bases/theorem_2|Theorem 2]]
  also claims that for each $h\ge2$ some fixed number of distinct summands
  gives a sumset with bounded gaps for every basis of order at most $h$.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order/_index|chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order]]
- [[../library/additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order/theorem_1|chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order / theorem_1]]
- [[../library/additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order/theorem_2|chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order / theorem_2]]
- [[../library/additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order/theorem_3|chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order / theorem_3]]
- [[../library/additive_bases/hegyvari_2007_answer_question_burr_erdos_restricted_addition/_index|hegyvari_2007_answer_question_burr_erdos_restricted_addition]]
- [[../library/additive_bases/hegyvari_2007_answer_question_burr_erdos_restricted_addition/theorem_4|hegyvari_2007_answer_question_burr_erdos_restricted_addition / theorem_4]]
- [[../library/additive_bases/iqbal_2026_uniform_bounds_restricted_order_asymptotic_additive_bases/_index|iqbal_2026_uniform_bounds_restricted_order_asymptotic_additive_bases]]
- [[../library/additive_bases/iqbal_2026_uniform_bounds_restricted_order_asymptotic_additive_bases/theorem_1|iqbal_2026_uniform_bounds_restricted_order_asymptotic_additive_bases / theorem_1]]
- [[../library/additive_bases/iqbal_2026_uniform_bounds_restricted_order_asymptotic_additive_bases/theorem_2|iqbal_2026_uniform_bounds_restricted_order_asymptotic_additive_bases / theorem_2]]
- [[../library/additive_bases/iqbal_2026_uniform_bounds_restricted_order_asymptotic_additive_bases/theorem_3|iqbal_2026_uniform_bounds_restricted_order_asymptotic_additive_bases / theorem_3]]

<!-- END problem library links -->
