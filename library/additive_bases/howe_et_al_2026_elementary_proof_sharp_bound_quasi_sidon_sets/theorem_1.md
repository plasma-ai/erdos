---
name: additive_bases/howe_et_al_2026_elementary_proof_sharp_bound_quasi_sidon_sets/theorem_1
title: Theorem 1 of Howe, Huffman, Kohlmeyer and Kruer
desc: |
  The authors claim a sharp quasi-Sidon coefficient in terms of the
  infimum of normalized peaks of discrete convolution squares.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.**
[[additive_bases/howe_et_al_2026_elementary_proof_sharp_bound_quasi_sidon_sets/_index|Howe, Huffman, Kohlmeyer and Kruer]],
12 December 2026, p. 1, (1.1) and Theorem 1.

**Statement.** For each positive integer $B$ take all probability vectors
$w=(w_0,\ldots,w_{B-1})$ with rational entries. Define

$$
L=\inf_{B,w} B\max_{s\in\mathbb Z}\sum_{i+j=s}w_iw_j,
\qquad c_*=\sqrt{2/L}.
$$

For $A_N\subseteq\{1,\ldots,N\}$ with $k=|A_N|\to\infty$ and
$|A_N+A_N|\sim\binom{k}{2}$, the authors claim
$\limsup_{N\to\infty}k/\sqrt N\le c_*$. They also claim such a family
with $k/\sqrt N\to c_*$ through all positive integer $N$.

**Proof pointer.** Section 2 gives the upper estimate. Sections 3–6 construct
digit blocks, obtain induced matchings among pairs with nearby sums and
encode those pairs in longer intervals. In `Erdos840.lean` the theorem
`Erdos840.uniform_upper` gives eventual strict bounds by each $a>c_*$.
The theorem `Erdos840.sharp_maximum` concerns families with a limiting
coefficient and includes attainment.

**Bears on.** The two conclusions give an asymptotic formula for
[[../wiki/problems/additive_bases/E0840/_index|Problem 840]] under the family
reading of
the quasi-Sidon condition.

**Read status.** Claims checked on 2026-12-20 against p. 1 and the Lean
statements, including the definition of an attainable coefficient. The
construction was read in outline only and no proof was replayed.
