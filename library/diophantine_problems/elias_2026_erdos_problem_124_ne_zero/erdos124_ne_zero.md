---
name: diophantine_problems/elias_2026_erdos_problem_124_ne_zero/erdos124_ne_zero
title: "Conjectures.io formal target for Problem 124"
desc: |
  The Lean submission credited to Elias claims that distinct powers with
  exponents at least $k$ represent every sufficiently large integer for
  each $k\ge1$ under the reciprocal sum and gcd conditions.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Formal statement.** The
[[diophantine_problems/elias_2026_erdos_problem_124_ne_zero/_index|record]]
gives an affirmative answer for `erdos124.ne_zero`. For every natural
$k\ne0$ and every finite set $D$ of integers at least three with
$\sum_{d\in D}1/(d-1)\ge1$ and $\gcd D=1$, the claim is that every
sufficiently large natural number lies in

$$
\sum_{d\in D}\left\{\sum_{j\in J}d^j:
         J\subseteq\{k,k+1,\ldots\},\ J\text{ finite}\right\}.
$$

This is the right side of the record's equivalence with truth. The empty
set contributes zero. Two different bases may contribute the same power.

**Proof pointer.** The opening of `Main.lean` describes the last theorem as
a specialization of `ep_all_powers`. It points to a grouped digit model,
a Fourier estimate and two signed cases in `ep_all_conditional`. The
review also describes the use of entropy estimates.

**Read status.** Claims checked. The result page's formal statement was
compared with the problem on 2026-12-20. The preview stops at line 500,
before the final theorem. No proof was rebuilt or replayed here.
