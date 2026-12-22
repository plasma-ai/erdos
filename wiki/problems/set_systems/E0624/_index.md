---
name: problems/set_systems/E0624
title: Problem 624
desc: |
  For maps from the subsets of an $n$-element set to its points, the least
  covering threshold satisfies $H(n)<\log_2 n+B$ for some fixed $B$ and
  arbitrarily large $n$.
tags:
- Combinatorics
status: solved
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T22:39:15Z
---

# Problem 624

[[problems/set_systems/_index|..]]

[[problems/set_systems/E0624/claims/_index|claims/]]: The 2 claim pages of Problem 624, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Let $X$ be a finite set of size $n$ and $H(n)$ be such that there
is a function $f:\{A : A\subseteq X\}\to X$ so that for every $Y\subseteq X$
with $\lvert Y\rvert \geq H(n)$ we have

$$
\{ f(A) : A\subseteq Y\}=X.
$$

Prove that

$$
H(n)-\log_2 n \to \infty.
$$

**Status.** The proposed divergence is false.
[[problems/set_systems/E0624/claims/2026_12_07_chen|Ying Chen's Lean proof]]
uses the method of Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam
Kruer. For the least possible threshold $H(n)$, the gap $H(n)-\log_2 n$
stays below a fixed constant for arbitrarily large $n$.

**Source.** [erdosproblems.com/624](https://www.erdosproblems.com/624), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #624,
https://www.erdosproblems.com/624.

**References.**

- [ErHa68] Erdős, P. and Hajnal, A., On a combinatorial problem. Mat. Lapok
  (1968), 345-348.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/624.lean).
[[../library/set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/erdos_624|Chen's theorem]]
disproves the limit for unrestricted maps. Howe, Huffman, Kohlmeyer and
Kruer give separate Lean developments for both conventions below.

## Current assessment

The Statement allows any threshold that works. For $n>0$ the least one
exists, since sending each singleton to its point suffices at threshold
$n$. The choice of threshold matters. The gap diverges for the choice
$n$ but fails to diverge for the minimum.

Chen adapts the four authors' coloring by ratios over finite fields,
then assigns colors to a reserved family of subsets to supply missing
values. Chen states $H(2^{8k})\le8k+31$ for $k\ge30$. The theorem
disproving the limit specifies neither a sequence nor a constant.

The [[research/methods/finite_set_thresholds|cube-counting argument]] proves
$H(2^h)\ge h+1$ for $h\ge2$, and hence $H(n)>\log_2n$ for $n\ge3$.
It uses the unrestricted map in the Statement. The argument is
author-recorded, supplies only a unit gap on powers of two, and does not
prove the gap diverges. The
[[problems/set_systems/E0624/claims/2026_11_13_howe_huffman_kohlmeyer_kruer|constant-gap construction]]
of Howe, Huffman, Kohlmeyer and Kruer claims $H(2^{100k})\le100k+1217$
for every $k\ge2000$. Restricting to $n$ points from the next such
power of two and mapping the palette onto those points gives the
claimed bound $H(n)\le\log_2 n+1317$ for all large $n$.

Their paper calls this unrestricted threshold $H_0(n)$. The Erdős–Hajnal
convention requires $f(A)\in X\setminus A$ for proper subsets of $X$.
The authors'
[[../library/set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem/lemma_2_1|Lemma 2.1]]
bounds the cost of the restriction by one. To preserve a witness for
color $c$ in a set of size at least $H_0(n)+1$, first look for it after
deleting $c$. Changing the forbidden images leaves this witness intact.
The paper therefore claims a gap of at most $1318$ for that convention.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/_index|chen_2026_formalized_disproof_erdos_problem_624_lean_4]]
- [[../library/set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/erdos_624|chen_2026_formalized_disproof_erdos_problem_624_lean_4 / erdos_624]]
- [[../library/set_systems/erdos_1968_egy_kombinatorikus_problemarol/_index|erdos_1968_egy_kombinatorikus_problemarol]]
- [[../library/set_systems/erdos_1968_egy_kombinatorikus_problemarol/conjecture_p346|erdos_1968_egy_kombinatorikus_problemarol / conjecture_p346]]
- [[../library/set_systems/erdos_1968_egy_kombinatorikus_problemarol/theorem_p345|erdos_1968_egy_kombinatorikus_problemarol / theorem_p345]]
- [[../library/set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem/_index|howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem]]
- [[../library/set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem/lemma_2_1|howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem / lemma_2_1]]
- [[../library/set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem/theorem_1_1|howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem / theorem_1_1]]
- [[../library/set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem/theorem_1_2|howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem / theorem_1_2]]
- [[../library/set_systems/kunen_2013_impact_paul_erdos_set_theory/_index|kunen_2013_impact_paul_erdos_set_theory]]
- [[../library/set_systems/kunen_2013_impact_paul_erdos_set_theory/theorem_p359_free_set_lemma|kunen_2013_impact_paul_erdos_set_theory / theorem_p359_free_set_lemma]]
- [[../library/set_systems/kunen_2013_impact_paul_erdos_set_theory/theorem_p359_nowhere_dense|kunen_2013_impact_paul_erdos_set_theory / theorem_p359_nowhere_dense]]
- [[../library/set_systems/kunen_2013_impact_paul_erdos_set_theory/theorem_p360_erdos_hajnal_mate|kunen_2013_impact_paul_erdos_set_theory / theorem_p360_erdos_hajnal_mate]]
- [[../library/set_theory/komjath_2025_erdos_hajnal_problem_list/_index|komjath_2025_erdos_hajnal_problem_list]]

<!-- END problem library links -->
