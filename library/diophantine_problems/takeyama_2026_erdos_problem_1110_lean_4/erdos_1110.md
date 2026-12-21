---
name: diophantine_problems/takeyama_2026_erdos_problem_1110_lean_4/erdos_1110
title: Erdos1110Solution.erdos_1110
desc: |
  Takeyama's Lean theorem gives an infinite pairwise coprime set of
  exceptions for each coprime $p>q\ge2$ with $(p,q)\ne(3,2)$.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Statement.** In
[[diophantine_problems/takeyama_2026_erdos_problem_1110_lean_4/_index|Takeyama's Zenodo deposit]],
`Erdos1110Solution.lean`, lines 50–62 and 3194–3211, suppose $p>q\ge2$
are coprime integers with $(p,q)\ne(3,2)$. There exists an infinite
pairwise coprime set $A$ of positive integers such that no $n\in A$ is the
sum of a finite subset of $\{p^iq^j:i,j\ge0\}$ in which no two distinct
elements divide one another.

**Proof.** The theorem branches on $(5,2),(9,2),(5,3)$. In these cases
the README describes a descent excluding numbers $u p^a+q^B$ in suitable
ranges, with $u=11,31,4$ respectively. The proofs use
`erdos_1110_of_euler_family` to arrange pairwise coprimality. For the
other cases `erdos_1110_except_three_pairs` uses congruences for $(4,3)$
and $(7,2)$ and a count of antichains elsewhere.

**Read status.** Claims checked against the definitions and final
declaration. The proof outline and last case split were read. No Lean
build or replay was made here.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E1110/_index|Problem 1110]]
  asks about numbers prime to $pq$ under one reading. Removing at
  most one member per prime dividing $pq$ leaves infinitely many.
