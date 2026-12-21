---
name: primes/henriksson_2026_solution_composite_form_erdos_problem_462/theorem_1_2
title: "Theorem 1.2 on the composite sum for each positive coefficient"
desc: |
  Henriksson claims an upper bound without hypotheses and a positive
  lower bound under the Riemann hypothesis for each fixed coefficient.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

**Theorem 1.2** (p. 2 of
[[primes/henriksson_2026_solution_composite_form_erdos_problem_462/_index|Henriksson, version 3]]).
Let $\mu_C(x)$ sum the least prime factor of $n$ divided by $n$ over
composite $n\in[x,x+C\sqrt{x}(\log x)^2]$, for $x>1$. The paper states
that there is an absolute $K$ such that for each $C>0$ one has
$\mu_C(x)\le K(1+C)$ for all sufficiently large $x$ depending on $C$.
Assuming the Riemann hypothesis, for each $C>0$ there are $c_C>0$
and $x_C$ with $\mu_C(x)\ge c_C$ for all $x\ge x_C$.

## Proof pointer

Section 3 uses a prime-pair sieve and a mean-square estimate of
Cully-Hugill and Dudek for prime counts at different scales. The ratio
of the scales depends on $C$. Section 4 bounds the terms with small
least prime factor separately and estimates the remaining products by
summing second moment bounds over dyadic ranges.

**Read status.** Claims checked against the print on 20 December 2026.
Selected proof steps on pp. 4--5 were read. No proof was verified.

## Bears on

- [[../wiki/problems/primes/E0462/_index|Problem 462]] for every fixed $C>0$.
