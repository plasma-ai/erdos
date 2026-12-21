---
name: number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_264_parts_i
title: Erdos264.erdos_264.parts.i
desc: |
  The Lean theorem gives a negative answer for the powers of two.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Skyler Niedzielski,
[[number_theory/niedzielski_2026_formal_conjectures_proofs/_index|formal-conjectures-proofs]],
[FormalConjecturesProofs/Erdos264FC.lean](https://github.com/ChironTheCentaur/formal-conjectures-proofs/blob/6ae55c74e39741652d5c8a33a0b3fd84185253c7/FormalConjecturesProofs/Erdos264FC.lean),
lines 26–29 and 448–489, in the version registered by
[Palomar](https://palomar-registry.org/entry?id=PALOMAR-2026-12-04-000002&version=1)
on 4 December 2026. The repository's `LICENSE` gives Apache-2.0
(read 2026-12-20).

**Statement.** The sequence $a_n=2^n$ fails the universal irrationality
condition. Some bounded sequence of integers $b_n$, with $b_n\ne0$ and
$2^n+b_n\ne0$ at every index, gives a rational sum
$\sum_{n\ge0}1/(2^n+b_n)$.

**Proof.** Apply the
[[number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_264_variants_ko_tao_neg|negative criterion]].
The reciprocals form a summable geometric series. Retaining just the
$k=n+1$ term gives $4^n\sum_{k>n}4^{-k}\ge1/4$.

**Read status.** Claims checked. The definition, statement and
application of the criterion were read. No build or replay was made.

**Bears on.**

- [[../wiki/problems/irrationality/E0264/_index|Problem 264]] asks this in its
  first part.
