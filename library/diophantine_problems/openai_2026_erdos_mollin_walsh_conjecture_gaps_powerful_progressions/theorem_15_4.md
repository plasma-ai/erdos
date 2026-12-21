---
name: diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_15_4
title: Theorem 15.4 (Heights for steps one and two)
desc: |
  OpenAI states explicit height bounds and parity conditions on the
  center of a powerful progression of step one or two.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Statement.** In the
[[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/_index|December 2026 preprint]],
Theorem 15.4 (p. 160), let $n>d$ be integers with $d\in\{1,2\}$ and
$n-d,n,n+d$ all powerful. Write $n=r^2s^3$ for positive integers $r,s$
with $s$ squarefree and put
$W_*(n)=n\prod_{p^m\parallel n,\,m\ge3}p^{3.09+1.801(m-3)}$.

- If $d=1$, then $4\mid n$ and $ns^3\le W_*(n)<2^{112.15}$.
- If $d=2$, then $n$ is odd and $ns^3\le W_*(n)<2^{127.35}$.

**Proof.** Page 171 excludes terms congruent to $2$ modulo $4$,
giving the parity conditions and $\gcd(n,d)=1$. In
[[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_15_3|Theorem 15.3]]
with $b=\sqrt3$ both
products of simple prime factors are one. The resulting inequality
bounds $W_*(n)$. Each prime in $s$ has exponent at least three in $n$,
giving the lower bound.

**Read status.** Claims checked against pp. 160 and 171. The deduction
was read. The underlying height estimate was not verified here.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0364/_index|Problem 364]]
  uses the first case to reduce the exclusion to a finite range.
