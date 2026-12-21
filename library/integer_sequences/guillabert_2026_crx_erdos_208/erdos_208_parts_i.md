---
name: integer_sequences/guillabert_2026_crx_erdos_208/erdos_208_parts_i
title: Erdos208.erdos_208.parts.i on gaps between squarefree numbers
desc: |
  Guillabert claims in Lean that the gaps are bounded by every positive
  power of their starting points, up to an exponent-dependent constant.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

Let $s(n)$ be `Nat.nth Squarefree n`, the increasing enumeration of the
squarefree natural numbers starting at index zero. For every real
$\varepsilon>0$,

$$
s(n+1)-s(n)=O_\varepsilon(s(n)^\varepsilon)\qquad(n\to\infty).
$$

**Source.** Max Guillabert,
[`Solution.lean`](https://github.com/max-otc/crx-erdos-208/blob/87931bb4580e5e9846def9cd66d1cf8e6760aadc/Solution.lean#L515-L536),
`Erdos208.erdos_208.parts.i`, line 522 of the registered version and line
517 of the first version, as identified on the
[[integer_sequences/guillabert_2026_crx_erdos_208/_index|card]].

**Read status.** Claims checked on 2026-12-20 against the definitions and
both statements. The final implication and steps in the short-interval
estimate were read. No proof was verified or replayed.

## Proof pointer

`Erdos145.sparse_large_squares` applies the unrefereed
`OAI.NumberTheory.Vojta.Unbounded.LinearForms.jointRadicalBound` from
[OpenAI's Lean development](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Vojta/Unbounded/LinearForms/Bounds.lean#L27-L28).
For fixed $\delta>0$ the asserted bound on positions $u+t$ divisible
by some $p^2$ with $p\ge u^\delta$ is independent of the fixed window
length $W$ for $1\le t\le W$ and all sufficiently large $u$ depending
on $W$. A sieve for small divisors then gives `granville_short_intervals`.
Applied at $y=s(n)$ with exponent $\varepsilon$, it supplies a squarefree
$m$ in $(y,y+y^\varepsilon]$, so the next squarefree integer is at most $m$.

## Bears on

- [[../wiki/problems/integer_sequences/E0208/_index|Problem 208]] (i)
  is the statement. It makes no claim about the logarithmic bound in (ii).
