---
name: number_theory/liu_2026_number_theory_notes/erdos_145
title: Erdos145.erdos_145 in JSP146
desc: |
  Liu's Lean theorem states convergence of the normalized squarefree gap
  moment for every real exponent at least zero and a real cutoff.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

For $s(n)$ the $n$-th squarefree number, indexed from zero, and each real
$\alpha\ge0$, there is a real $\beta$ such that

$$
\frac1x\sum_{n\in A(x)}(s(n+1)-s(n))^\alpha\longrightarrow\beta
\qquad (x\to\infty).
$$

In `JSP146/Basic.lean`, $s$ is `Nat.nth Squarefree` and $A(x)$ is the
preimage under $s$ of the integers from zero through $\lfloor x\rfloor$
for $x\ge0$. The theorem takes no extra hypothesis.

**Source.** Peilin Liu, with OpenAI Codex, 13 December 2026,
[`JSP146.lean`](https://github.com/peilinliu66-dev/jsp-000737-lean/blob/b9d5d0840dff05ca21088735f99836291af8c8a6/JSP146.lean),
`Erdos145.erdos_145`, in the
[[number_theory/liu_2026_number_theory_notes/_index|collection]].
The Lean repository's `LICENSE` gives Apache-2.0.

**Read status.** Claims checked on 2026-12-20 in the theorem and definitions.
The final reduction and the uses of `upper`, `bound` and `uniformFormsBound`
were read. Nothing was built or replayed here.

## Proof pointer

`integer_moment` groups by gap size $d$. It uses convergence of the
frequency of each $d$ and a bound $C_k/d^k$ for that frequency, choosing
$k>\alpha+1$ for dominated convergence. For a block of length $64k$,
`JSP146/Blocks.lean` applies `Consecutive.upper` with $\varepsilon=1$,
the
[[number_theory/liu_2026_number_theory_notes/erdos_935_parts_i|powerful part bound]]
in `JSP777/Upper.lean`. Its input `Consecutive.bound` at line 94 of
`JSP777/Bound.lean` invokes OpenAI's unrefereed
[`uniformFormsBound`](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Vojta/Unbounded/LinearForms/Bounds.lean#L23-L25).
The ratio $\lfloor x\rfloor/x\to1$ transfers the integer limit to real
cutoffs.

## Bears on

- [[../wiki/problems/integer_sequences/E0145/_index|Problem 145]] is the
  existence assertion of
  [[number_theory/liu_2026_number_theory_notes/erdos_145_corollary_2|Corollary 2]].
  The Lean statement omits the formula for the constant and the extensions
  to joint moments and short intervals.
