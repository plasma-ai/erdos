---
name: ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_iii
title: Erdos1182.erdos_1182.parts.iii
desc: |
  Liesegang proves that $F(n)/n$ does not tend to infinity.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T02:47:05Z
---

***

**Source.**
[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/_index|Liesegang]],
`Solution.lean`, `erdos_1182.parts.iii`. Definitions are in
`Erdos1182/Defs.lean`.

**Statement.** For the maximum edge threshold $F(n)$ guaranteeing
$R(K_3,G)=2n-1$ for every connected $n$-vertex graph $G$ up to that
threshold, the ratio $F(n)/n$ does not tend to $+\infty$.

**Proof pointer.** The argument in `Erdos1182/PartII.lean` uses the
eventual bound $F(n)/n\le513$ from the proof of
[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_ii|the linear order]].

**Read status.** Proof verified by
[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/evidence/verify/replay_receipt|kernel replay]]
on 22 December 2026. The
[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
confirms the negated limit. Part (iii) alone says that for some real
$M$ there are arbitrarily large $n$ with $F(n)/n<M$. It leaves open
whether the ratio has a finite limit.

**Bears on.** Part (iii) concerns the universal threshold of
[[../wiki/problems/ramsey_theory/E1182/_index|Problem 1182]].
