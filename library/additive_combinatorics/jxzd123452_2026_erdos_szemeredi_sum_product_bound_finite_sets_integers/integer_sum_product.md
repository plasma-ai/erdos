---
name: additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/integer_sum_product
title: "Erdos52Registry.integer_sum_product"
desc: |
  States the bound for all finite integer sets, including the empty set,
  when $0<\epsilon<1$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.** The
[[additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/_index|jxzd123452 development]],
[Solution.lean](https://github.com/jxzd123452/erdos-52-lean/blob/82bf06a5a58cb4b6a9390ceec41bb42fb70d13ef/Solution.lean),
the declaration compared with `Challenge.lean` in Palomar version 1.

**Statement.** For every real $0<\epsilon<1$ there is a real
$C_\epsilon>0$ such that for every finite $A\subset\mathbb Z$,

$$
C_\epsilon |A|^{2-\epsilon}
\le\max\bigl(|\{a+b:a,b\in A\}|,|\{ab:a,b\in A\}|\bigr).
$$

There is no sign restriction. The images count distinct values and the
two entries need not differ.

**Proof pointer.** The solution converts the pointwise finite-set
operations of `Erdos52.erdos_52` in `Answer.lean` to the two images.
That file handles the empty set separately and uses a result about a
common set of prime factors from `PrimeCover.lean`. The proof guide
describes entropy, sampling and cancellation estimates, and the project
metadata identifies logarithmic Jacobian bounds from OpenAI's Lean
development of Vojta's conjecture as an arithmetic input.

**Read status.** Claims checked against the challenge, solution and
theorem in `Answer.lean`. The final deduction was read. The imported
proofs and arithmetic estimates were not checked here.

## Bears on

- [[../wiki/problems/additive_combinatorics/E0052/_index|Problem 52]] in the
  range $0<\epsilon<1$, sufficient for the asymptotic question.
