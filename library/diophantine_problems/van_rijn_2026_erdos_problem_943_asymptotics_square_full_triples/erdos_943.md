---
name: diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/erdos_943
title: "Erdos943.erdos_943: the count including zero"
desc: |
  Van Rijn's Lean theorem claims that the ordered representation count
  including zero is bounded by $n^{o(1)}$.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

In
[[diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/_index|van Rijn's registered Lean package]],
`Erdos943Solution.lean`, lines 76–78, `Erdos943.erdos_943` states that
there is a function $e:\mathbb N\to\mathbb R$ tending to zero for which
the number of ordered pairs of powerful natural numbers of sum $n$ is
at most $n^{e(n)}$ for all sufficiently large $n$. Here `Nat.Powerful`
requires $p^2\mid n$ for every prime divisor $p$ and includes zero.
This is the formal-conjectures upper bound in
[[../wiki/problems/diophantine_problems/E0943/_index|Problem 943]].

## Proof pointer

In `SquareFull/Pointwise.lean`, `SquareFull.erdos943` specializes
`pointwise` to positive summands bounded by the target. The input
`SquareFull.product` in `SquareFull/Product.lean` uses OpenAI's
`jointRadicalBound`. In `Erdos943Solution.lean`, `sumRep_exact` adds
two pairs for positive powerful $n$ and none for other positive $n$.
Writing $r(n)$ for that count, the final proof takes
$e(n)=\log(1+r(n))/\log n$ for $n>1$.

**Read status.** Claims checked. The definitions, target, endpoint
identity and steps above were read on 2026-12-20 in the version registered
with Palomar. The proof was not built or replayed.
