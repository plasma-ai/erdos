---
name: number_theory/liu_2026_number_theory_notes/erdos_935_parts_iii
title: "JSP777.lean: Erdos935.erdos_935.parts.iii"
desc: |
  Liu states a zero limit for the powerful part divided by $n^{\ell+1}$
  for every fixed $\ell\ge2$.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

Peilin Liu, with OpenAI Codex,
[JSP777.lean](https://github.com/peilinliu66-dev/jsp-000737-lean/blob/9a4682e058fb40deda6e28dd299baaaf91dccc02/JSP777.lean),
12 December 2026 UTC, `Erdos935.erdos_935.parts.iii`, in the Lean companion
to [[number_theory/liu_2026_number_theory_notes/_index|Liu's notes]].
The file carries an Apache-2.0 notice.

For every integer $\ell\ge2$, Liu states that
$Q_2(n(n+1)\cdots(n+\ell))/n^{\ell+1}\to0$ as $n\to\infty$, where $Q_2$
is the largest powerful divisor.

## Proof pointer

The theorem applies
[[number_theory/liu_2026_number_theory_notes/erdos_935_parts_i|part (i)]]
with $\varepsilon=1/2$. The quotient is nonnegative and eventually at most
$n^{-1/2}$ because $\ell+1\ge3$.

**Read status.** Claims checked. The statement and deduction were read on
2026-12-20. The Lean proof was not rebuilt or verified here.

## Bears on

- [[../wiki/problems/diophantine_problems/E0935/_index|Problem 935]] asks for
  this limit in part (iii).
