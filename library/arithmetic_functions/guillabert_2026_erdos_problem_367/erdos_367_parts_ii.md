---
name: arithmetic_functions/guillabert_2026_erdos_problem_367/erdos_367_parts_ii
title: "AbcCond.Erdos367.erdos_367_parts_ii"
desc: |
  Guillabert claims a Lean proof of van Doorn's negative answer to the
  quadratic bound by a Pell construction with a large power of three in
  the middle term.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

The assertion that $\prod_{n\le m<n+k}B_2(m)=O_k(n^2)$ as $n\to\infty$
for every integer $k\ge1$ is false, according to `erdos_367_parts_ii` in
[`AbcCond/Erdos367Full.lean`](https://github.com/max-otc/crx-erdos-367/blob/969a588b802f920e9c7275f4f066ee93e25146ad/AbcCond/Erdos367Full.lean),
lines 26–28 and 53 of the 8 December 2026 version of
[[arithmetic_functions/guillabert_2026_erdos_problem_367/_index|Guillabert's work]].
The proof takes $k=3$ and claims that for infinitely many $n$,

$$
B_2(n)B_2(n+1)B_2(n+2)\ge \tfrac18 n^2\log n.
$$

## Proof pointer

In
[`AbcCond/Erdos367Solved.lean`](https://github.com/max-otc/crx-erdos-367/blob/969a588b802f920e9c7275f4f066ee93e25146ad/AbcCond/Erdos367Solved.lean),
lines 119–219, `exists_pell_bound` adapts a lemma of Daniel Veljjanoski.
After $j$ cubings of $3+\sqrt8$ the coefficients $x,y$ satisfy
$x^2=8y^2+1$, $3^{j+1}\mid x$ and $2x\le6^{3^j}$. For $n=x-1$, each
odd prime dividing $n(n+2)=8y^2$ divides just one endpoint and occurs
there to even order. Each endpoint thus loses at most a factor two on
taking its powerful part. For $j\ge1$ the middle powerful part is at
least $3^{j+1}$, giving the logarithmic gain.

**Read status.** Claims checked on 2026-12-20 against `FC_parts_ii`,
`parts_ii_proof` and the Pell and lower bound steps. No build or proof
verification here.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0367/_index|Problem 367]] asks
  for the quadratic bound second. Guillabert credits
  [[../wiki/problems/arithmetic_functions/E0367/claims/2025_11_20_van_doorn|van Doorn's answer]],
  whose posted construction uses powers of five.
