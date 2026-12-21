---
name: problems/integer_sequences/E0145/claims/2026_12_13_an
title: An's Lean proof by uniform control of the tails
desc: |
  An Xiru claims convergence for every nonnegative real moment of the
  gaps between squarefree numbers, using a bound for the tail of each
  integer moment.
authors:
- An Xiru
status: claimed
claim: proved
scope: full
published: 2026-12-13
submitted: null
links:
- url: https://github.com/dawncx0825/jsp-000146-lean/blob/1d8dfeb93fc4b2135e1076cdbef748bf826623bb/PROOF.md
  kind: preprint
  date: 2026-12-13
- url: https://github.com/dawncx0825/jsp-000146-lean/tree/1d8dfeb93fc4b2135e1076cdbef748bf826623bb
  kind: formalization
  date: 2026-12-13
- url: https://github.com/TheJustinSunPrize/awards/pull/5801
  kind: record
  date: 2026-12-13
created: 2026-12-20T02:37:39Z
updated: 2026-12-20T02:37:39Z
---

***

**Claim.** An Xiru claims that for every real $\alpha\ge0$, the sum of
$(s_{n+1}-s_n)^\alpha$ over squarefree $s_n\le x$ divided by $x$ tends to
a finite real limit as $x\to\infty$. This is the whole statement of
[[problems/integer_sequences/E0145/_index|Problem 145]].

**Depends on.** The theorem
[[../library/integer_sequences/an_2026_erdos_problem_145_lean_4/erdos_145|Erdos145.erdos_145]]
adapts Eonwoo Yoo's Cauchy criterion for exponents through two, replacing
the quadratic estimate by a tail bound for each integer power. This uses
Peilin Liu's specialization of OpenAI's unrefereed linear forms estimate to
products of consecutive integers. The Lean theorem takes no abc hypothesis.

**Dating.** The commit is dated 13 December 2026 at 06:29 UTC. The Justin
Sun Prize submission opened that day at 07:17 UTC. It names An Xiru as
the formalization author behind `dawncx0825` and Claude as the assistant.

**Standing.** Claimed. The statement and definitions were read in Lean
and the argument in part in `PROOF.md`. No proof was checked or replayed
here.
