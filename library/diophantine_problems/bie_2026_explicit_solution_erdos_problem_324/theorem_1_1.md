---
name: diophantine_problems/bie_2026_explicit_solution_erdos_problem_324/theorem_1_1
title: Theorem 1.1 on an explicit step
desc: |
  Bie claims that a single lower threshold for the step suffices in every
  degree at least nine, even with equal indices within a pair.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

**Theorem 1.1**, p. 1, equation (1.1) of
[[diophantine_problems/bie_2026_explicit_solution_erdos_problem_324/_index|Bie's version 2]].
Set $U_0=1000$, $U_{j+1}=4^{U_j}$ and $M=U_{541}$. For integers
$d\ge9$, $m\ge M$ and $u\ge1$ with $\gcd(m,u)=1$, Bie claims that for
$f(X)=(mX+u)^d$ and $a,b,c,e\in\mathbb Z_{\ge0}$,

$$
f(a)+f(b)=f(c)+f(e)
\quad\Longrightarrow\quad
(a,b)=(c,e)\ \text{or}\ (a,b)=(e,c).
$$

In particular $(MX+1)^9$ is the proposed example. Version 1's Theorem 1.1
gives the degree-nine case with $u=1$ for all sufficiently large steps.

## Proof pointer

Version 2, §2, reduces a collision to a primitive solution whose coordinate
differences have greatest common divisor divisible by the step. The
deduction from Theorem 1.3 on p. 3 bounds that positive divisor strictly
below $M$. The weighted height estimate uses OpenAI's integer Jacobian
estimate, discussed in §1.1 and Appendix A.

**Read status.** Claims checked against both printed statements and the
version 2 recurrence on 2026-12-20. The reduction was read without
verifying the argument or the height estimate.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0324/_index|#324]] only needs
  the case of pairs with strictly increasing entries.
