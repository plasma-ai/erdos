---
name: additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/lemma_6_1
title: "Lemma 6.1 (p. 6): the quadratic seed with labeled anchors on a Sidon ruler is Sidon"
desc: |
  States that for odd primes p and r and H < r, the quadratic seed together
  with the anchors A_0,...,A_H built on a Sidon ruler is a Sidon set for every
  choice of the anchors' labels.
created: 2026-11-17T16:27:05Z
updated: 2026-11-17T16:27:05Z
---

***

**Source.** Lemma 6.1, p. 6, of
Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer, *Small maximal
integer Sidon sets by finite phase colorings*, manuscript dated 2 November 2026
(12 pp.); the edition read is named on the
[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/_index|source card]].

## Setting

Pp. 5–6. For an odd prime $r$ the ruler $a_r(h)=2rh+\langle h^2\rangle_r$ is
Sidon for $0\le h<r$. With an alphabet and shift $T$ from
[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_5_1|Proposition 5.1]] and any labels $\ell_h$, put
$z_h=Ka_r(h)+4p+T+\delta_{\ell_h}+2p\varepsilon_{\ell_h}$ and the anchor
$A_h=pz_h$ (6.2).

## Statement

**Lemma 6.1** (p. 6). If $p,r$ are odd primes and $0\le H<r$, then
$C_p\cup\{A_h:0\le h\le H\}$ is a Sidon set for every choice of the labels.

## Proof pointer

P. 6. Among anchors, a pair-sum equality fixes the label pair modulo $K$, then
reduces to the ruler, and sum-freeness modulo $K$ excludes $z_i+z_j=z_k$. Seed
marks lie below $2p^2$ and anchors are multiples of $p$ of size at least
$4p^2$, which settles the mixed cases.

## Dependencies

[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_5_1|Proposition 5.1]] and Lemma 3.1 of the same source.

Read depth: claims checked. The statement was read clause by clause on the
print, and the proof was read but not checked line by line.

## Bears on

- [[../wiki/problems/additive_bases/E0156/_index|Problem 156]]: a step of the
  construction behind [[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/theorem_1_1|Theorem 1.1]].
