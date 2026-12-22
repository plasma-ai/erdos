---
name: number_theory/liu_2026_number_theory_notes/erdos_323
title: Liu's Theorem 2 on sums of like powers
desc: |
  Liu's note states a near-linear lower bound for distinct sums of $k$
  nonnegative $k$th powers and claims an asymptotic formula when there
  are fewer summands. The formula remains unverified.
created: 2026-12-20T02:30:32Z
updated: 2026-12-22T04:33:25Z
---

***

## Statement

**Theorem 2.** Peilin Liu,
[*Equal sums of like powers below the critical moment*](https://github.com/peilinliu66-dev/number-theory-notes/blob/1259b752537e08ad94cc27d19e34fc41f674e887/JSP-000269.md),
version 1, printed 13 December 2026, linked on 12 December UTC in
[submission 5776](https://github.com/TheJustinSunPrize/awards/pull/5776).
The [[number_theory/liu_2026_number_theory_notes/_index|collection]] and
the note show no license for this manuscript as read on 2026-12-20.

For integers $1\le m\le k$, let $f_{k,m}(x)$ count distinct integers at most
$x$ representable by $m$ nonnegative $k$th powers. For each fixed $k$ and
every $\epsilon>0$, Liu claims $f_{k,k}(x)\gg_{k,\epsilon}x^{1-\epsilon}$.
For $1\le m<k$ he claims

$$
f_{k,m}(x)=\frac{\Gamma(1+1/k)^m}{m!\,\Gamma(1+m/k)}x^{m/k}
+O_{k,m,\epsilon}\!\left(x^{(m-1+\epsilon)/k}\right).
$$

## Proof pointer

Section 1 takes the empty-boundary case of Theorem C(i) of OpenAI's
unrefereed *Vojta's conjecture and strong Bombieri–Lang* to supply weak
Bombieri–Lang over $\mathbb Q$. For $k=m\ge3$, §4 applies Cauchy–Schwarz
to positive tuples in a box of side $\lfloor(x/k)^{1/k}\rfloor$, using
Davidson and Wooley's conditional Theorem 1.2
([version 1, p. 2](https://hexagonmath.org/pdf/2612.01182v1#page=2)).
It treats $k=2$ by a divisor bound and $k=1$ directly.

Below $k$ summands, §§1–3 adapt those authors' Lemma 4.1 to blocks of
$m+1$ coordinates. They use dimension growth and a Hessian determinant to
control the exceptional components. Section 4 counts unordered tuples by
volume and uses the resulting collision estimate to bound overcounting.

**Read status.** Claims checked against the whole note on 2026-12-20.
The separate
[[number_theory/liu_2026_number_theory_notes/erdos_323_lean|Lean proof]]
establishes the lower bounds by a different argument. The written
proof, its inputs and the asymptotic formula for $m<k$ remain unverified
here. A lower bound for $f_{k,m}(x)/x^{m/k}$ does not imply that the
ratio converges.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0323/_index|#323]] asks for
  these two lower bounds. For $m<k$ take $0<\epsilon<1$ in the formula.
