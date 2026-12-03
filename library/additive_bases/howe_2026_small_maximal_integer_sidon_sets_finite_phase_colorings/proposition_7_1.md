---
name: additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_7_1
title: "Proposition 7.1 (p. 6): one periodic word of labels covers every local window"
desc: |
  States that for a covering alphabet and modulus K there is a period R and a
  word of labels such that the periodic labeling makes some anchor in every
  admissible window of R consecutive anchors represent each nonmultiple of p
  as an anchor plus a seed difference.
created: 2026-11-17T16:27:05Z
updated: 2026-11-29T02:46:44Z
---

***

**Source.** Proposition 7.1, p. 6, with its proof in Sections 7.1–7.3, pp. 6–8,
of Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer, *Small maximal
integer Sidon sets by finite phase colorings*, manuscript dated 2 November 2026
(12 pp.); the edition read is named on the
[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/_index|source card]].

## Setting

P. 6. Fix a covering alphabet with size $b$ and bound $M$, and an integer
$K\ge1$. The baselines $B_h=p(Ka_r(h)+4p+T)$ do not depend on the labels,
and $A_h=B_h+p\delta_{\ell_h}+\varepsilon_{\ell_h}Q_p$ (see
[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/lemma_6_1|Lemma 6.1]]).

## Statement

**Proposition 7.1** (p. 6). There are $R\ge2$ and a word $w\in L^R$ such that
the labels $\ell_h=w_{h\bmod R}$ have this property: for every odd prime
$p$, every $r\ge1$, every $0\le h<r$, every $T\ge0$ and every integer
$x$ with $p\nmid x$, if $x-B_{h+j}\in I_p(M)$ for $0\le j<R$, then
$x\in A_{h+j}+D_p$ for some $0\le j<R$.

## Proof pointer

Pp. 6–8. The window's ruler increments are fixed by a carry vector, of which
there are $O(R^{24})$ (7.4). Whether a label is good in a row is an exact
criterion (7.6) from Lemma 3.2, expressed through fractional-part tests in 36
real parameters, so Lemma 2.2 bounds the good-label matrices by
$C_{b,M}R^{394}$ (7.9). Lemma 2.3, with all cyclic rotations, then gives a word
meeting every window's matrix once $C_{b,M}R^{395}(1-1/b)^R<1$; the covering
property makes every row nonempty.

## Dependencies

[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_4_2|Proposition 4.2]] (the covering property), and Lemmas
2.1–2.3 and 3.2 of the same source.

Read depth: claims checked. The statement was read clause by clause on the
print, and the proof was read but not checked line by line.

## Bears on

- [[../wiki/problems/additive_bases/E0156/_index|Problem 156]]: a step of the
  construction behind [[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/theorem_1_1|Theorem 1.1]].
