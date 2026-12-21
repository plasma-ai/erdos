---
name: factorials_binomials/kearney_2026_how_close_can_the_factors_of_a_factorial_be/theorem_1
title: "Theorem 1 and its width-one consequence"
desc: |
  Kearney claims $f(n)\to\infty$ by applying abc to the two endpoints.
created: 2026-12-20T03:10:44Z
updated: 2026-12-20T03:10:44Z
---

***

## Statement

For $n\ge2$ minimize $a_t-a_1$ over factorizations $n!=a_1\cdots a_t$
with $t\ge2$ and $1\le a_1<\cdots<a_t$. This minimum $f(n)$ tends to
infinity. In particular the set of $n$ with $f(n)=1$ is finite.

**Source.** [[factorials_binomials/kearney_2026_how_close_can_the_factors_of_a_factorial_be/_index|Kearney]], p. 1, Theorem 1.
The port gives `Erdos393.erdos_393` and `Erdos393.finite_width_one` in
`Challenge.lean` and `Solution.lean`. Its finite set contains both
endpoints of an interval of positive width. A product equal to $n!$
rules out zero, so this gives precisely the minimum above for $n\ge2$.

**Read status.** Claims checked. The printed statement, Lean definition and
target declarations were read. The Lean proof was read for its structure.

## Proof pointer

Divide the two endpoints and their difference $m$ by their common
divisor. The exponent-two abc bound and a primorial bound then give
$a_t\le Cm16^n$. A fixed bound on $m$ also bounds $t$ by $m+1$, which
would bound $n!$ exponentially. Width one forces consecutive factors.

## Dependencies

The constant form of
[[diophantine_problems/openai_2026_abc_conjecture_lean/abc|OpenAI's abc theorem]], an unrefereed input.

## Bears on

- [[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]] for divergence.
