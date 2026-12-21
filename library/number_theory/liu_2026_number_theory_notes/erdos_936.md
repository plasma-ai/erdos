---
name: number_theory/liu_2026_number_theory_notes/erdos_936
title: "JSP-000778, Theorem: a cutoff for all four sequences"
desc: |
  Liu claims that beyond the fifth iterate of exponentiation with base two
  at $3\cdot10^{15}$, neither neighbor of $2^n$ or of $n!$ is powerful.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

Peilin Liu, *An explicit cutoff for powerful neighbours of powers of two and
factorials*,
[JSP-000778, version 1](https://github.com/peilinliu66-dev/number-theory-notes/blob/4853e74b7fb3b88e7124f0db68ab9716074b48ea/JSP-000778.md),
Section 1, Theorem, in
[[number_theory/liu_2026_number_theory_notes/_index|Liu's notes]].
The note prints 13 December 2026. The
[prize submission](https://github.com/TheJustinSunPrize/awards/pull/5762)
links it on 12 December UTC. The note itself gives no license.

Set $T_0(t)=t$ and $T_{j+1}(t)=2^{T_j(t)}$. Liu claims that if an integer
$n$ exceeds $B=T_5(3\cdot10^{15})$, each of $2^n-1$, $2^n+1$, $n!-1$ and
$n!+1$ has a prime divisor of multiplicity one. This gives one cutoff for
all four sets of indices in
[[../wiki/problems/diophantine_problems/E0936/_index|Problem 936]].

## Proof pointer

Sections 1–3 use Theorem A of OpenAI's unrefereed *The abc conjecture*
at $\varepsilon=1/2$. If $Y=X\pm1$ is powerful and $c=\max(X,Y)>2^B$,
Liu uses $c\le\operatorname{rad}(XY)^{3/2}$ and
$\operatorname{rad}(Y)^2\le c$ to get $X\le\operatorname{rad}(X)^6$.
For $X=2^n$ the right side is $64$. For $X=n!$ the note bounds the
primorial by $4^n$ using the middle binomial coefficient, then compares
$4^{6n}$ with the product of the largest half of the factors of $n!$.
The [[diophantine_problems/liu_2026_jsp_000778_lean/erdos_936|Lean statements]]
give finiteness without the cutoff.

**Read status.** Claims checked. The theorem and the argument of Sections
1–3 were read in version 1 on 2026-12-20. The proof and its input were not
independently checked.
