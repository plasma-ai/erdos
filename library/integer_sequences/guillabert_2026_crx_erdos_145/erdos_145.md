---
name: integer_sequences/guillabert_2026_crx_erdos_145/erdos_145
title: Erdos145.erdos_145 on all nonnegative real moments
desc: |
  Guillabert's Lean theorem states convergence for the gaps with left
  endpoint at most $x$, normalized by $x$.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

For every real $\alpha\ge0$ there is $\beta\in\mathbb R$ with

$$
\lim_{x\to\infty}\frac1x\sum_{s_n\le x}(s_{n+1}-s_n)^\alpha=\beta,
$$

where $s_n$ enumerates the positive squarefree integers and $x$ is real.
The definitions in `Challenge.lean` start `Nat.nth Squarefree` at index
zero and take the preimage of the integers from zero to
$\lfloor x\rfloor$ for $x\ge0$. The theorem assumes no conjecture.

**Source.** Max Guillabert,
[`Solution.lean`](https://github.com/max-otc/crx-erdos-145/blob/061c3fd468071be6b72594bcc363e2224c1557b1/Solution.lean),
`Erdos145.erdos_145`, 13 December 2026 UTC, at the
[[integer_sequences/guillabert_2026_crx_erdos_145/_index|card]]'s revision.

**Read status.** Claims checked on 2026-12-20 against the challenge,
definitions and solution. The proof outline below follows the README and
the final invocation in `Solution.lean`. No build or proof check was made.

## Proof pointer

`Moments.lean` adapts Granville's short-interval argument using
`OAI.NumberTheory.Vojta.Unbounded.LinearForms.jointRadicalBound` from
[OpenAI's Lean development](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Vojta/Unbounded/LinearForms/Bounds.lean#L27-L28).
This is the unrefereed input. The README describes periodic approximation
for each fixed gap and a sieve bounding the frequency of gaps of size $t$
by $C/t^B$ up to a small power of $x$. The short-interval estimate rules
out longer gaps for large $x$. With $B=\alpha+2$ the weighted majorant is
summable. `moments_of_local_sieve` takes the bound supplied by
`local_of_count sieve_count`.

## Bears on

- [[../wiki/problems/integer_sequences/E0145/_index|Problem 145]] asks
  for precisely this convergence.
