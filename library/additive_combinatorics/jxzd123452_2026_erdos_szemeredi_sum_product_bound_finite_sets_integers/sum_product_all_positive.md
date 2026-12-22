---
name: additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/sum_product_all_positive
title: "Erdos52.sum_product_all_positive"
desc: |
  States the integer sum-product estimate for every positive exponent loss
  on nonempty finite sets.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T03:05:59Z
---

***

**Source.** The
[[additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/_index|jxzd123452 development]],
[Answer.lean](https://github.com/jxzd123452/erdos-52-lean/blob/82bf06a5a58cb4b6a9390ceec41bb42fb70d13ef/Answer.lean),
lines 39–50.

**Statement.** For every real $\epsilon>0$ the author claims that some
$c>0$ satisfies

$$
c|A|^{2-\epsilon}\le\max(|A+A|,|AA|)
$$

for all finite nonempty $A\subset\mathbb Z$.

**Proof pointer.** Apply the nonempty-set bound used for the
[[additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/integer_sum_product|registry statement]]
with loss $\min(\epsilon,1/2)$. The right exponent comparison follows
from $|A|\ge1$.

**Read status.** Claims checked against the Lean statement and the
exponent comparison. The [kernel replay](evidence/verify/replay_receipt.md)
covers the registered theorem alone. The
[graded statement review](evidence/verify/statement_fidelity/grade.md)
of 2026-12-22 verifies that this result follows from it. For $\epsilon\ge1$
and $b\in A$, the inclusion $A+b\subseteq A+A$ gives
$|A+A|\ge|A|\ge|A|^{2-\epsilon}$.

## Bears on

- [[../wiki/problems/additive_combinatorics/E0052/_index|Problem 52]] for all
  positive losses, with the usual nonempty-set convention.
