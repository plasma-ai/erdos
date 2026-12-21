---
name: primes/henriksson_2026_solution_composite_form_erdos_problem_462/theorem_1_1
title: "Theorem 1.1 on the explicit interval with coefficient 384"
desc: |
  Under the Riemann hypothesis Henriksson claims at least 14/9 in weight
  from products of primes on opposite sides of the square root of x.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

**Theorem 1.1** (p. 1 of
[[primes/henriksson_2026_solution_composite_form_erdos_problem_462/_index|Henriksson, version 3]]).
Assume the Riemann hypothesis. The paper states that for every real
$x\ge9.6\cdot10^{37}$, the interval

$$
(x,x+384\sqrt x(\log x)^2)
$$

contains at least $(14/3)\sqrt x$ distinct integers $n=pq$ with $p,q$
prime and $\sqrt x/2<q<\sqrt x<p<3\sqrt x$. With each integer weighted
by its least prime factor divided by itself, the total is at least $14/9$.

## Proof pointer

Section 2 (pp. 2--3) sets $N=\sqrt x$ and $\delta=512(\log N)^2/N$.
Using Chirre and Hagen's mean-square estimate for the Chebyshev function
$\theta$, the author bounds the measure of $t\in[3N/2,2N]$ where either
of the two intervals $(v,(1+\delta)v]$, $v=t,x/t$, has too few primes.
Each ordered pair contributes on a set of measure at most $2\delta N$.
The factor ranges fix the order uniquely and each weight is $1/p$.

**Read status.** Claims checked against p. 1 on 20 December 2026. The
proof on pp. 2--3 was read without verifying the estimates.

## Bears on

- [[../wiki/problems/primes/E0462/_index|Problem 462]] even in the open
  interval.
