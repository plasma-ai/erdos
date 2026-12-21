---
name: integer_sequences/an_2026_erdos_problem_145_lean_4/erdos_145
title: Erdos145.erdos_145 by a uniform bound on the tails
desc: |
  An Xiru claims convergence of each normalized squarefree gap moment
  for a nonnegative real exponent.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

For $s_0<s_1<\cdots$ the squarefree integers, every real $\alpha\ge0$
admits a real $\beta$ such that

$$
\lim_{x\to\infty}\frac1x\sum_{s_n\le x}(s_{n+1}-s_n)^\alpha=\beta.
$$

The definitions in `Erdos145/Defs.lean` use `Nat.nth Squarefree` and the
indices with $s_n\le\lfloor x\rfloor$ for a real cutoff $x\ge0$.

**Source.** An Xiru, 13 December 2026,
[`Erdos145/Main.lean`](https://github.com/dawncx0825/jsp-000146-lean/blob/1d8dfeb93fc4b2135e1076cdbef748bf826623bb/Erdos145/Main.lean),
`Erdos145.erdos_145`, in the version on the
[[integer_sequences/an_2026_erdos_problem_145_lean_4/_index|card]].

**Read status.** Claims checked on 2026-12-20 in the definitions and
theorem. The proof pointer follows the final Lean reduction and the
opening sections of `PROOF.md`. No proof was verified or replayed.

## Proof pointer

`erdos_145_of_nonneg` takes $k=\lceil\alpha\rceil$. Below a fixed gap
size the sum converges by the densities in Eonwoo Yoo's argument.
`Erdos145Tail.uniform_power_tail` controls the complementary sum with
exponent $k$, giving the Cauchy criterion. An's write-up traces that
tail bound to double counting and the Chinese remainder theorem after
excluding large prime squares in fixed blocks. The exclusion uses Peilin
Liu's `Consecutive.bound` in `JSP777/Bound.lean`. At line 94 it invokes
OpenAI's unrefereed
[`uniformFormsBound`](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Vojta/Unbounded/LinearForms/Bounds.lean#L23-L25).

## Bears on

- [[../wiki/problems/integer_sequences/E0145/_index|Problem 145]] is
  the conclusion, with no restriction on $\alpha$ beyond nonnegativity.
