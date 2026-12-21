---
name: number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_264_variants_ko_tao_neg
title: Erdos264.erdos_264.variants.ko_tao_neg
desc: |
  Niedzielski formalizes Kovač and Tao's criterion for bounded nonzero integer
  shifts to give a rational reciprocal sum.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Skyler Niedzielski,
[[number_theory/niedzielski_2026_formal_conjectures_proofs/_index|formal-conjectures-proofs]],
[FormalConjecturesProofs/Erdos264FC.lean](https://github.com/ChironTheCentaur/formal-conjectures-proofs/blob/6ae55c74e39741652d5c8a33a0b3fd84185253c7/FormalConjecturesProofs/Erdos264FC.lean),
lines 26–29 and 136–442, in the version registered by
[Palomar](https://palomar-registry.org/entry?id=PALOMAR-2026-12-04-000002&version=1)
on 4 December 2026. The repository's `LICENSE` gives Apache-2.0
(read 2026-12-20).

**Statement.** Suppose $a_n$ are strictly increasing positive integers,
$\sum_n1/a_n$ converges, and some $C>0$ satisfies

$$
a_n^2\sum_{k>n}a_k^{-2}\ge C
$$

for all sufficiently large $n$. The Lean theorem denies that every bounded
integer sequence $b_n$ with $b_n\ne0$ and $a_n+b_n\ne0$ for every $n$
gives an irrational sum $\sum_{n\ge0}1/(a_n+b_n)$.

**Proof.** The file imports Mathlib. It uses `step_cover` to choose
successive shifts bounded in absolute value by
$B=\max(1,\lceil2/C\rceil)$. The two tails given by the extreme shifts
bound the remaining sum. The proof ends by identifying the limit with a
chosen rational.

**Read status.** Claims checked. The predicates, hypotheses and steps
at the beginning and end of the proof were read. No build or replay was
made.

**Bears on.**

- [[../wiki/problems/irrationality/E0264/_index|Problem 264]] has a geometric
  case meeting the tail
  hypothesis and a factorial case that misses it.
