---
name: polynomials/plasma_ai_2026_nested_interpolation_nodes/nested_sharp_limsup
title: The almost-everywhere limsup bound for nested nodes, from the array theorem
desc: |
  For the prefixes of every sequence of distinct nodes in [-1, 1], the limsup
  of L_n(x)/log n is at least 2/pi for almost every x in (-1, 1); compiled in
  the separate Lean formalization as a specialization of an earlier array
  theorem, outside its Comparator selection.
created: 2026-12-02T23:06:00Z
updated: 2026-12-02T23:06:00Z
---

***

## Statement

Let $x_1,x_2,\ldots$ be a sequence of distinct points of $[-1,1]$ and let
$L_n$ be the Lebesgue function of its first $n$ terms. Then, for
Lebesgue-almost every $x\in(-1,1)$,

$$
\limsup_{n\to\infty}\frac{L_n(x)}{\log n}\ge\frac2\pi .
$$

**Source.** The separate formalization identified on the
[[polynomials/plasma_ai_2026_nested_interpolation_nodes/_index|source card]]:
`Erdos1132/SecondQuestion.lean` states `Erdos1132.nested_sharp_limsup`, with the
`lebesgue` definition of `Challenge.lean`, Lebesgue measure restricted to
$(-1,1)$, and the limsup taken in the extended reals after the quotient is
formed in the reals. The rows $n=0$ and $n=1$ have denominator $0$ under Lean's
conventions and do not affect the limsup. The theorem is not in
`Challenge.lean` and is not among the Comparator targets.

**Whose result.** The bound is the almost-everywhere statement of Qiyuan Gu's
claim for arbitrary triangular arrays
([[../wiki/problems/polynomials/E1132/claims/2026_09_05_gu|claim page]]). The
formalization's proof applies `Anonymous1132.ae_lebesgue_limsup`, the array
theorem of the vendored Lean archive, to the prefix rows of a sequence.

**Read depth.** Claims checked: the statement was read in
`Erdos1132/SecondQuestion.lean` on 2026-12-02. The
[[polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/replay_receipt|mechanical receipt]]
records that the default build compiled it and that it depends on the three
standard axioms only. It was not compared against a separate statement file,
it was not replayed from an empty environment, and no statement review covers
it. This page supports no acceptance.

**Bears on.**

- [[../wiki/problems/polynomials/E1132/_index|Problem 1132]]: the bound of the
  second question for the prefixes of a sequence. It is evidence for Gu's
  claim, not a claim of its own.
