---
name: divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/theorem_1
title: Theorem 1
desc: |
  Bowes claims an eventual upper bound of five, attained for arbitrarily
  large nonsquares for each $C>2\sqrt3$.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/_index|Bowes]],
p. 1, Theorem 1, and `Erdos887Verification.optimal` and `attained` in
`Erdos887.lean`.

**Statement.** Let $D_C(n)$ count the divisors $d$ of a positive integer
$n$ with $\sqrt n<d<\sqrt n+Cn^{1/4}$. Bowes claims that for every $C>0$
there is an $N(C)$ such that $D_C(n)\le5$ for $n\ge N(C)$. For each
$C>2\sqrt3$ he claims arbitrarily large nonsquares $n$ with $D_C(n)=5$.
In particular, the least universal eventual bound would be five.

**Proof pointer.** Section 2 puts $s=\lfloor2\sqrt n\rfloor$. The
integers $a=d+n/d-s$ increase strictly with the divisors in the window
and lie in $(0,C^2+1)$. Each makes $(s+a)^2-4n$ an integer square. For six
offsets,
[[divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/theorem_2|Theorem 2]]
would give only finitely many polynomials and hence finitely many $n$,
since their discriminants are $16n$.

For sharpness, Section 6 takes solutions of $j(j+1)=3k(k+1)$ with
unbounded $k$, sets $M=3k(k+1)-3$ and factors $n=M^2-9$ in five ways.
The largest upper factor is $M+6k+9$ and its excess over $\sqrt n$,
divided by $n^{1/4}$, tends to $2\sqrt3$. The upper bound is needed for
equality, while the family alone is intended to give at least five.

**Read status.** Claims checked. Read the printed statements, the reduction
in Section 2, the construction in Section 6 and the two Lean conclusions
on 2026-12-20. No proof verification or build.

**Bears on.** The existence question in
[[../wiki/problems/divisors/E0887/_index|Problem 887]] would follow from
the upper bound alone.
