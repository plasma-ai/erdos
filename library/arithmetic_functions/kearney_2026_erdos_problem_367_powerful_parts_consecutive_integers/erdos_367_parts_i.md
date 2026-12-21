---
name: arithmetic_functions/kearney_2026_erdos_problem_367_powerful_parts_consecutive_integers/erdos_367_parts_i
title: "Erdos367.erdos_367.parts.i"
desc: |
  Kearney states in Lean that the product of the powerful parts of any
  fixed number of consecutive integers near $n$ is at most $n^{2+o(1)}$.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

For each fixed integer $k\ge1$, put $D(n)=\prod_{n\le m<n+k}B_2(m)$,
where $B_2$ keeps exactly the whole prime powers of exponent at least
two. There exists $e:\mathbb N\to\mathbb R$ with $e(n)\to0$ such that
$D(n)\le n^{2+e(n)}$ for all sufficiently large $n$.

The declaration is `Erdos367.erdos_367.parts.i` in
[`Solution.lean`](https://github.com/steven-khimba/palomar367/blob/fc7eca507e6365f073981286848dac09f1215be1/Solution.lean)
of
[[arithmetic_functions/kearney_2026_erdos_problem_367_powerful_parts_consecutive_integers/_index|Kearney's package]].
There is no conjectural hypothesis in the statement.

## Proof pointer

For $k\ge3$ and each integer $r\ge1$, `power_bound` in `Transfer367.lean`
takes $\ell=k-1$ and $\varepsilon=1/r$ in Kearney's
[[diophantine_problems/kearney_2026_open_math_agents/erdos_935_parts_i|bound for Problem 935(i)]].
Since $D(n)$ is a powerful divisor of the product of the $k$ integers,
raising the estimate to the power $r$ gives $D(n)^r\le n^{2r+1}$
eventually. In `Support935.lean`, lines 1530–1543, the input uses
[[diophantine_problems/openai_2026_abc_conjecture_lean/abc|OpenAI's lt_constant_mul]]
through `Results.abcBound` and `E935.shift`.

`OMA.bridge367` in `Bridge367.lean` treats $k\le2$ directly and uses
$e(n)=\max(0,\log D(n)/\log n-2)$ for $n\ge2$. The integer power bounds
give $e(n)\le1/r$ eventually for each $r$.

**Read status.** Claims checked on 2026-12-20 against the definition and
statement in the challenge, the theorem in the solution and the proof
steps above. No verification or build here.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0367/_index|Problem 367]] asks
  for this bound first. No uniform bound on $n^{e(n)}$ is asserted.
