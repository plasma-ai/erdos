---
name: diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/erdos_943
title: "Erdos943.erdos_943: the count including zero"
desc: |
  Van Rijn proves in Lean that the number of ordered representations of
  $n$ as a sum of two powerful numbers, including zero, is at most $n^{o(1)}$.
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T03:14:38Z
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
`jointRadicalBound` from the OAI library in
[Max Guillabert's port](https://github.com/max-otc/crx-erdos-208/blob/9b28466e157ed400f12ef1a4721d5a193a9690aa/OAI/NumberTheory/Vojta/Unbounded/LinearForms/Bounds.lean#L27).
In `Erdos943Solution.lean`, `sumRep_exact` adds
two pairs for positive powerful $n$ and none for other positive $n$.
Writing $r(n)$ for that count, the final proof takes
$e(n)=\log(1+r(n))/\log n$ for $n>1$.

**Read status.** Claims checked. The definitions, target, endpoint
identity and steps above were read on 2026-12-20 in the version registered
with Palomar.

**Standing.** Accepted as formalized. On 2026-12-22 Plasma AI rebuilt
the registered package on Lean `v4.35.0-rc2`. Comparator accepted the
solution and the
[[diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/evidence/verify/replay_receipt|kernel replay]]
checked the full dependency closure, including the joint radical bound.
The
[[diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/evidence/verify/statement_fidelity/grade|graded statement review]]
of that day covers the Statement above. Its conclusion concerns sums
alone.
