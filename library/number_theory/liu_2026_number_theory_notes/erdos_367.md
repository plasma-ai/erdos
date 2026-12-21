---
name: number_theory/liu_2026_number_theory_notes/erdos_367
title: Products of full parts at nearby integers
desc: |
  Peilin Liu claims an upper exponent $r/(r-1)+o(1)$ for the product of
  the $r$-full parts of consecutive integers and a lower bound with a
  squared logarithm for three or more powerful parts.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

Peilin Liu,
[*Products of full parts at nearby integers*](https://github.com/peilinliu66-dev/number-theory-notes/blob/617e245a954e99ba74f8f9cf05a6016af8895687/JSP-000303.md),
version 1, §1, Theorem. The note prints 13 December 2026 and is linked in
[submission 5764](https://github.com/TheJustinSunPrize/awards/pull/5764)
of 12 December UTC. The note in the
[[number_theory/liu_2026_number_theory_notes/_index|collection]]
shows no license as read on 2026-12-20.

For integers $m\ge1$ and $r\ge2$, let $B_r(m)$ retain the exact prime powers
in $m$ with exponent at least $r$. For each fixed $r$ and each fixed integer
$k\ge1$, Liu claims

$$
P_{r,k}(n)=\prod_{i=0}^{k-1}B_r(n+i)\le n^{r/(r-1)+o(1)}.
$$

For $r=2$ he claims $P_{2,k}(n)=O_k(n^2)$ exactly when $k\le2$. For each
$k\ge3$ he claims $P_{2,k}(n)\gg n^2(\log n)^2$ infinitely often.

## Proof pointer

Section 2 invokes Theorem B of OpenAI's unrefereed $abc$ manuscript
for $Y\prod_i(X+a_iY)$ at $(n:1)$, with $k\ge2$ distinct integer shifts
$0\le a_i\le H\le n$. For $M=\prod_i(n+a_i)$, the truncated count is
$\log\operatorname{rad}(M)$. The product of the full parts is at most
$(M/\operatorname{rad}(M))^{r/(r-1)}$. The resulting estimate allows
$\log(1+H)=o(\log n)$, in particular $a_i=i-1$ for $1\le i\le k$.
For $k=1$ use $B_r(n)\le n$.

Section 3 writes $x_t+y_t\sqrt8=(3+\sqrt8)^t$. Starting at $t=1$, it
replaces $t$ by $td$ with $d=x_t/t^2$ odd. The binomial expansion gives
$dx_t=(td)^2\mid x_{td}$, preserving the divisibility at the new index. For
$n=x_t-1$, the two outer powerful parts multiply to $n(n+2)/2$, while
the middle one is at least $t^2$ and $\log n<t\log(3+\sqrt8)$.

**Read status.** Claims checked against the note, §§1–5, on 2026-12-20.
The statement of
[Theorem B](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L167-L197)
was read on the same day. Neither proof was verified here.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0367/_index|Problem 367]] is
  the case $r=2$. Liu's
  [[number_theory/liu_2026_number_theory_notes/erdos_367_lean|Lean proof of the upper bound]]
  treats that case. The exponent for general $r$ and the squared logarithm
  are claims of the written argument.
