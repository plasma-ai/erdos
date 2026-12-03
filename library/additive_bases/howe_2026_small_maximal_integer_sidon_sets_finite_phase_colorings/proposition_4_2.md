---
name: additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/proposition_4_2
title: "Proposition 4.2 (p. 4): covering alphabets of translates exist, with any prescribed separation"
desc: |
  States that covering alphabets exist, finite sets of translates whose sums
  with the differences of the quadratic seed cover every nonmultiple of p in
  a long interval for every odd prime p, and that their pair sums can be
  separated by any prescribed amount.
created: 2026-11-17T16:27:05Z
updated: 2026-11-17T16:27:05Z
---

***

**Source.** Proposition 4.2, p. 4, with Definition 4.1 (p. 4), Lemmas 2.1–2.3
(pp. 2–3) and Lemmas 3.1–3.2 (p. 3), of
Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer, *Small maximal
integer Sidon sets by finite phase colorings*, manuscript dated 2 November 2026
(12 pp.); the edition read is named on the
[[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/_index|source card]].

## Setting

Pp. 3–4. For an odd prime $p$ put $Q_p=2p^2$,
$C_p=\{t+2p\langle t^2\rangle_p:0\le t<p\}$, where $\langle z\rangle_p$ is
the least nonnegative residue, and $D_p=C_p-C_p$. $C_p$ is a Sidon set of
$p$ elements in $[0,Q_p)$ (Lemma 3.1), and for $1\le d<p$ and $1\le H<p$
an explicit pair of its elements has difference $d-p\sigma+2pH-\varepsilon Q_p$
with $\sigma,\varepsilon\in\{0,1\}$ (Lemma 3.2). A covering alphabet
(Definition 4.1) is a finite label set $L$ of size $b\ge2$ with integers
$\delta_\ell\in[0,M]$ and $\varepsilon_\ell\in\{0,1\}$ such that the
pair sums $\delta_i+\delta_j$ determine the unordered label pair, and for
every odd prime $p$ every nonmultiple of $p$ in
$I_p(M)=[2p(M+2),2p(p-1))$ lies in
$D_p+\{p\delta_\ell+\varepsilon_\ell Q_p:\ell\in L\}$.

## Statement

**Proposition 4.2** (p. 4). Covering alphabets exist. For every $G\ge0$ there
is one with $|\delta_i+\delta_j-\delta_k-\delta_l|>G$ whenever
$\{i,j\}\ne\{k,l\}$ as multisets of labels.

## Proof pointer

P. 4. The translates are $\delta_i=2\lambda a_i+s_i$ on the Sidon sequence
$a_i=i+2mi^2$, $0\le i<m$, with $2\lambda-4>G$ and a choice
$(s_i,\varepsilon_i)\in\{0,1,2\}\times\{0,1\}$ per row, which gives the
separation for every choice. Which choice succeeds for a given prime and target
is decided by fractional-part tests (4.4) in a bounded number of parameters, so
Lemma 2.2 bounds the family of success matrices polynomially in $m$, and Lemma
2.3 gives one word of choices meeting all of them for large $m$; Lemma 3.2 then
supplies the exact representation.

## Dependencies

Lemmas 2.1–2.3 (affine sign patterns through the Sauer–Shelah bound, and a
common hitting word by a union bound) and Lemmas 3.1–3.2 of the same source.

Read depth: claims checked. Definition 4.1 and the statement were read clause by
clause on the print, and the proof was read but not checked line by line.

## Bears on

- [[../wiki/problems/additive_bases/E0156/_index|Problem 156]]: a step of the
  construction behind [[additive_bases/howe_2026_small_maximal_integer_sidon_sets_finite_phase_colorings/theorem_1_1|Theorem 1.1]].
