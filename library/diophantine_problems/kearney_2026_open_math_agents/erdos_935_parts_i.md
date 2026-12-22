---
name: diophantine_problems/kearney_2026_open_math_agents/erdos_935_parts_i
title: "Erdos935.erdos_935.parts.i: a polynomial construction"
desc: |
  Kearney proves the eventual $n^{2+\varepsilon}$ bound using polynomials
  with prescribed roots and an abc estimate for a fixed difference.
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T02:47:05Z
---

***

## Statement

Steven Kearney, with OpenAI Codex,
[[diophantine_problems/kearney_2026_open_math_agents/_index|Erdős 935 in Lean]],
[version 1.0.0](https://github.com/steven-khimba/open-math-agents/releases/tag/erdos935-v1.0.0),
12 December 2026, `research/Erdos935/All935.lean`, and the
[Palomar package](https://github.com/steven-khimba/palomar935/blob/8cfba7dcdb2d3a9d616c43e7e7aaf8e140fbfc25/Solution.lean#L1535-L1543),
`Solution.lean`, `Erdos935.erdos_935.parts.i`. The registry records
Apache-2.0 for the package.

For every real $\varepsilon>0$ and integer $\ell\ge1$, Kearney proves that
$Q_2(M)<n^{2+\varepsilon}$ for all sufficiently large integers $n$, where
$M=n(n+1)\cdots(n+\ell)$ and $Q_2$ retains each full prime power of
exponent at least two.

## Proof pointer

`E935.covering` and `extract_certificate` give integer polynomials $P,T$
of degrees $D,t$ with $t+\ell\le D$, the leading coefficient of $P$
positive, and integers $k\ne0$ and $m\ge0$ such that

$$
P(P-k)\mid\left(T\prod_{i=0}^{\ell}(X+i)\right)^m.
$$

`E935.shift` uses the package's port of
[[diophantine_problems/openai_2026_abc_conjecture_lean/abc|OpenAI's uniform-constant abc theorem]]
at the fixed difference $k$. Applying this at $P(n)$, `transfer` obtains
$n^D\ll(\operatorname{rad}(M)n^t)^{1+\delta}$ for every $\delta>0$.
Here the radical is the product of the distinct prime factors. `finish`
uses $Q_2(M)\operatorname{rad}(M)^2\le M^2$ and takes $\delta$ small
enough for the desired exponent.

**Read status.** Proof verified for part (i) in `palomar935`. Both
statements, the definition of `Erdos367.B`, the release outline and the
cited steps in `Solution.lean` were read on 2026-12-20. The
[[diophantine_problems/kearney_2026_open_math_agents/evidence/verify/replay_receipt|kernel replay]]
of 22 December 2026 includes the proof of abc used by `Results.abcBound`.
The
[[diophantine_problems/kearney_2026_open_math_agents/evidence/verify/statement_fidelity/grade|graded statement review]]
checks the strict bound with a threshold depending on $\varepsilon$
and $\ell$.

## Bears on

- [[../wiki/problems/diophantine_problems/E0935/_index|Problem 935]] asks for
  this eventual strict inequality in part (i).
