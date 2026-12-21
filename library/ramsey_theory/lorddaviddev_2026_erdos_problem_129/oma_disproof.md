---
name: ramsey_theory/lorddaviddev_2026_erdos_problem_129/oma_disproof
title: "OMA.disproof for Problem 129"
desc: |
  The Lean statement denies that each number of colors admits the proposed
  bound for every natural test size.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** The target of
[[ramsey_theory/lorddaviddev_2026_erdos_problem_129/_index|the Left to Solve entry]]
in `statements/erdos-129.lean` asserts that for every integer $r\ge2$
there exists a real $C>1$ such that for each natural $n$ there is a natural
$N<C^{\sqrt n}$ with the following property. Every map from unordered
vertex pairs of $K_N$ to $r$ colors admits an $n$-set and a color $i$
with no triangle of color $i$ on distinct vertices of the set. Values on
the diagonal are immaterial. In `proofs/erdos-129.lean`, `OMA.disproof`
negates the type of this target, `OMA.S_erdos_129.main`. Its placeholder
proof is not used.

**Proof pointer.** For even $n\ge2000$, `T_le_pow` bounds the number of
two-color maps without a red triangle, counting diagonal choices, by
$2^{(1/2-1/2000)n^2}$. In `E129.disproof_aux`, `exists_large` and
`exists_good` yield a coloring of order $\lfloor C^{\sqrt n}\rfloor+1$
for a suitable even $n$ in which every $n$-set has triangles of both
colors. The proof restricts this coloring to the proposed order $N$.

**Read status.** Claims checked on 2026-12-20 against the merged proof
and the statement file as read that day, with the proof steps above.
The statement file at the merge was not separately checked. No build or
replay here.

## Bears on

- [[../wiki/problems/ramsey_theory/E0129/_index|Problem 129]]. Existence of such
  an order below the bound is equivalent to the same inequality for the
  least forcing order.
