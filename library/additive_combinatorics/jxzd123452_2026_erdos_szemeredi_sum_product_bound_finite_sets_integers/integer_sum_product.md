---
name: additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/integer_sum_product
title: "Erdos52Registry.integer_sum_product"
desc: |
  The sum-product bound holds for all finite integer sets, including
  the empty set, when $0<\epsilon<1$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T03:05:59Z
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

**Proof pointer.** The entropy and sampling argument in `V9.lean`
reduces the nonempty case to two estimates. In `PrimeCover.lean` the
first concerns finite nonempty sets of rational $r$-tuples with nonzero
entries summing to one, $r\ge2$. Sum $\log_2 p$ once for each prime $p$
appearing in any numerator or denominator in lowest terms. If this sum is
at most $C$ times the least tuple height for some $C>0$, then at most
$B(r,C)$ hyperplanes through the origin cover the tuples. In
`V9Foundations.lean` the height of $x$ with least common denominator $D$
is $1+\log_2\max(D,|Dx_1|,\ldots,|Dx_r|)$.

For the second estimate, `Laurent.lean` derives cancellation for Laurent
polynomials from a logarithmic Jacobian bound in OpenAI's Lean
development of Vojta's conjecture.

In `Answer.lean`, `Erdos52.erdos_52` combines these inputs and treats
the empty set separately. `Solution.lean` applies
`IntegerSumProductCheck.to_direct` to express the pointwise finite-set
operations as images of $A^2$.

**Read status.** Proof verified. On 2026-12-22 Plasma AI rebuilt the
Lean `v4.35.0` port. Comparator accepted the registered theorem against
`Challenge.lean` and the
[kernel replay](evidence/verify/replay_receipt.md) checked its entire
dependency closure. The
[graded statement review](evidence/verify/statement_fidelity/grade.md)
confirms the quantifier order, the two image counts and the scope of
the exponent range.

## Bears on

- [[../wiki/problems/additive_combinatorics/E0052/_index|Problem 52]] in the
  range $0<\epsilon<1$, sufficient for the asymptotic question.
