---
name: number_theory/liu_2026_number_theory_notes/erdos_935
title: "JSP-000777, Theorem 1: the powerful part of a consecutive product"
desc: |
  Peilin Liu claims affirmative answers to all three questions of Problem
  935, with an upper bound from a moving binary form and a lower bound
  from a Pell sequence.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

Peilin Liu,
[*The powerful part of a product of consecutive integers*](https://github.com/peilinliu66-dev/number-theory-notes/blob/4cb58e7851bf3262696d54c3daea908f8d9c63c4/JSP-000777.md),
version 1, Section 1, Theorem 1, in the
[[number_theory/liu_2026_number_theory_notes/_index|collection]].
The note prints 13 December 2026. The
[prize submission](https://github.com/TheJustinSunPrize/awards/pull/5763)
links it on 12 December UTC. The note gives no license.

For integers $n,\ell\ge1$ put $P_\ell(n)=\prod_{i=0}^{\ell}(n+i)$. Write
$Q_2$ for the product of the full prime powers of exponent at least two.
Liu states the following for fixed $\ell$.

1. For each $\varepsilon>0$, eventually $Q_2(P_\ell(n))<n^{2+\varepsilon}$.
2. If $\ell\ge2$, then $\limsup_{n\to\infty}Q_2(P_\ell(n))/n^2=\infty$.
3. If $\ell\ge2$, then $Q_2(P_\ell(n))/n^{\ell+1}\to0$.

## Proof pointer

In Section 2 Liu specializes the
[[number_theory/liu_2026_number_theory_notes/erdos_935_theorem_2|uniform bound]]
to the shifts $0,\ldots,\ell$ for (1), then takes
$\varepsilon=(\ell-1)/2$ for (3).

For (2), Section 3 uses $x_t+y_t\sqrt8=(3+\sqrt8)^t$. Starting at $t=1$,
replace $t$ by $tq$ for $q=x_t/t^2$. The binomial expansion gives
$(tq)^2=qx_t\mid x_{tq}$, preserving the divisibility. At $n=x_t-1$ the
first three factors have the powerful divisor $8y_t^2t^2$. The note
obtains $Q_2(P_\ell(n))\gg n^2(\log n)^2$ along this sequence. Its
[[number_theory/liu_2026_number_theory_notes/erdos_935_parts_ii|Lean counterpart]]
uses a different sequence and states the infinite limsup.

**Read status.** Claims checked. The statement and Sections 2–4 were read
on 2026-12-20. The proofs and the cited moving forms theorem were not
independently checked here.

## Bears on

- [[../wiki/problems/diophantine_problems/E0935/_index|Problem 935]] asks all
  three questions. The other Lean declarations give the
  [[number_theory/liu_2026_number_theory_notes/erdos_935_parts_i|upper bound]]
  and the
  [[number_theory/liu_2026_number_theory_notes/erdos_935_parts_iii|limit]].
