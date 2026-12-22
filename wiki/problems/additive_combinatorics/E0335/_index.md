---
name: problems/additive_combinatorics/E0335
title: Problem 335
desc: |
  Howe, Huffman, Kohlmeyer and Kruer propose a characterization of
  equality of sumset densities by a modular infimum and three alternatives.
tags:
- Number theory
- Additive combinatorics
status: claimed
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T15:17:39Z
---

# Problem 335

[[problems/additive_combinatorics/_index|..]]

[[problems/additive_combinatorics/E0335/claims/_index|claims/]]: The 2 claim pages of Problem 335, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $d(A)$ denote the density of $A\subseteq \mathbb{N}$.
Characterise those $A,B\subseteq \mathbb{N}$ with positive density such that

$$
d(A+B)=d(A)+d(B).
$$

**Status.** Let $s=d(A)+d(B)$ and let $\gamma$ be the infimum over all
moduli of the proportion of residue classes met by $A+B$. Equality
holds for $\gamma=s$ and is impossible for $\gamma<s$. For $\gamma>s$
each of the
[[../library/additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/theorem_1_1|three alternatives]]
suffices. Two alternatives test the density of exceptional sums.
[[problems/additive_combinatorics/E0335/claims/2026_11_12_howe_huffman_kohlmeyer_kruer|Howe, Huffman, Kohlmeyer and Kruer]]
claim that these alternatives exhaust the equality cases for $\gamma>s$.

**Source.** [erdosproblems.com/335](https://www.erdosproblems.com/335), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #335,
https://www.erdosproblems.com/335.

**References.**

- [AcRi26] E. Ackelsberg and F. K. Richter,
  [[../library/additive_combinatorics/ackelsberg_2026_inverse_theorem_sumsets_sets_positive_density/_index|An inverse theorem for sumsets of sets of positive density in the integers]].
  arXiv:2604.12864 (2026).
- [HHKK26] W. Howe, G. Huffman, J. Kohlmeyer and L. Kruer,
  [[../library/additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/_index|A periodic-summand characterization for Erdős problem 335]].
  Hexagon 2611.00773v1, 21 November 2026.

**Formalization.** The
[[problems/additive_combinatorics/E0335/claims/2026_11_12_howe_huffman_kohlmeyer_kruer|Lean development of Howe et al.]]
states the unrestricted criterion. The authors report a kernel replay.
The reviews here cover the written argument.

## Current assessment

Densities are ordinary natural densities on the positive integers.
Each class met even once counts towards the modular proportion. It
bounds the upper density of $A+B$. If $\gamma=s$ and the lower density
were smaller, Kneser's theorem would make $A+B$ ultimately periodic.
For such a set the modular infimum equals its density, a contradiction.
In particular, when $s=1$ equality means meeting every class at every
modulus. Equality is impossible for $s>1$.

For $\gamma>s$ the alternatives are parallel circle intervals with
full background classes, two periodic sets up to density zero, or one
sparse exceptional section with a partner of intermediate density.
In the last two cases the exact packing tests retain the actual
exceptional elements. The proposed criterion covers all pairs without
promising a finite decision procedure or a construction by rotations
alone.

The proof uses the
[[../library/additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/evidence/verify/scale_theorem/review|independent proof of Theorem 8.7]]
of [AcRi26]. The ordering of scales in (8.14) can fail.
The replacement establishes the same statement, including a common
subsequence for every intermediate scale. The
[[../library/additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/evidence/verify/whole_claim/_index|review of the characterization]]
uses fixed opposite prefixes in the two local sumset estimates.
The necessity argument for $\gamma>s$ still assumes those estimates
([AcRi26], Theorem 9.1, I–III) and the case of Theorem 1.4 that puts
both positive distinguished sections inside parallel arc preimages
with omissions of density zero.

## Known Results

- The erdosproblems.com commentary asks about constructions in other
  groups analogous to rotation on the circle. For instance, preimages
  of two positive-length arcs under a common irrational rotation give
  equality when their lengths sum to at most one. By contrast, in
  [AcRi26], Example 1.6, choosing each even number independently
  with probability $1/2$ gives $d(A)=1/4$ and $d(A+A)=1/2$ almost
  surely.
- The curator credits
  [[problems/additive_combinatorics/E0335/claims/2026_04_14_ackelsberg_richter|Ackelsberg and Richter]]
  with the case where one set meets every residue class and $s<1$.
  Their Theorem 1.4 states that either the sets arise from parallel
  Bohr intervals on $h\mathbb N$ with full background classes or the
  degenerate case of shift invariance along the given sequence of
  scales holds.
- [[problems/additive_combinatorics/E0335/claims/2026_11_12_howe_huffman_kohlmeyer_kruer|Howe et al.]]
  propose the unrestricted criterion and credit
  [White and Claude](https://www.erdosproblemaday.com/report/335)
  with an earlier criterion for ultimately periodic pairs.

**Search scope.** The recorded OPEN label comes from the curator's
listing cited in the Ackelsberg–Richter claim. The July working report,
November submission and Hexagon overview were read on 2026-12-20.
The written review of 22 December 2026 covers the November proof notes
and the application to this question assuming the two inputs above.

## A periodic case outside the residue-class hypothesis

The sets $A=B=\{n\ge1:n\bmod7\in\{0,1,3\}\}$ have density $3/7$.
Their sumset eventually contains exactly the six residues

$$
\{0,1,3\}+\{0,1,3\}=\{0,1,2,3,4,6\}\pmod7,
$$

so $d(A+B)=6/7=d(A)+d(B)<1$. Yet $B$ misses a residue class modulo $7$,
while $\gcd(B-B)=1$ because $7,8\in B$. Dividing out a common difference
therefore cannot bring this equality case under Ackelsberg–Richter's
all-residue-class hypothesis. Translations still miss a residue class;
an integral dilation of absolute value greater than one misses residue
classes modulo that dilation.

This finite calculation by Plasma AI is an author-recorded obstruction to that
normalization step, not a counterexample to the theorem or to a broader
classification. In the criterion of Howe et al. this example lies on the
boundary $\gamma=s$. The modulus $7$ gives the upper bound $6/7$, and the
density of the sumset bounds every modular proportion from below.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_combinatorics/ackelsberg_2026_inverse_theorem_sumsets_sets_positive_density/_index|ackelsberg_2026_inverse_theorem_sumsets_sets_positive_density]]
- [[../library/additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/_index|howe_et_al_2026_periodic_summand_characterization_erdos_problem_335]]
- [[../library/additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/evidence/verify/whole_claim/_index|howe_et_al_2026_periodic_summand_characterization_erdos_problem_335 / evidence/verify/whole_claim/_index]]
- [[../library/additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/theorem_1_1|howe_et_al_2026_periodic_summand_characterization_erdos_problem_335 / theorem_1_1]]

<!-- END problem library links -->
