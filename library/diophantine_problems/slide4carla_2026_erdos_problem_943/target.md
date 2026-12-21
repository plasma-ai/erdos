---
name: diophantine_problems/slide4carla_2026_erdos_problem_943/target
title: "Bounty.target: the upper bound for powerful sums"
desc: |
  Slide4Carla's displayed Lean target bounds the count of ordered pairs of
  powerful natural numbers of sum $n$ by $n^{o(1)}$ for all large $n$.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

The
[[diophantine_problems/slide4carla_2026_erdos_problem_943/_index|Conjectures.io record]]
for [[../wiki/problems/diophantine_problems/E0943/_index|Problem 943]]
gives the formal statement of `Bounty.target` in the prove direction.
The right side of its equivalence with `True` asks for a real function
$e$ on the natural numbers with $e(n)\to0$ such that eventually

$$
\operatorname{sumRep}(\operatorname{Nat.Powerful},n)\le n^{e(n)}.
$$

The count is over ordered pairs of powerful natural numbers summing to
$n$, with zero allowed. For $n>0$ the only possible additions to the
positive count are $(0,n)$ and $(n,0)$.

## Proof record

The verification report of 13 December 2026 says the submitted solution
compiled with the required type, the Lean kernel accepted the proof and
the axioms fell within `propext`, `Quot.sound` and `Classical.choice`.
It explicitly marks the second kernel check as omitted. The report
gives no mathematical argument.

**Read status.** Claims checked. The displayed target and verification
report were read on 2026-12-20. Neither the submission file nor its
dependencies were examined and no check was replayed here.
