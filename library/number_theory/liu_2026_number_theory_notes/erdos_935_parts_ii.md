---
name: number_theory/liu_2026_number_theory_notes/erdos_935_parts_ii
title: "JSP777.lean: Erdos935.erdos_935.parts.ii"
desc: |
  Liu's Lean theorem states an infinite limsup for the ratio of the
  powerful part to $n^2$, using a Chebyshev polynomial recurrence.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

Peilin Liu, with OpenAI Codex,
[JSP777.lean](https://github.com/peilinliu66-dev/jsp-000737-lean/blob/9a4682e058fb40deda6e28dd299baaaf91dccc02/JSP777.lean),
12 December 2026 UTC, `Erdos935.erdos_935.parts.ii`, in the Lean companion
to [[number_theory/liu_2026_number_theory_notes/_index|Liu's notes]].
The file carries an Apache-2.0 notice.

For each integer $\ell\ge2$ and real $C$, Liu states that arbitrarily
large positive integers $n$ satisfy
$Q_2(n(n+1)\cdots(n+\ell))>Cn^2$. Here $Q_2$ is the largest powerful
divisor. The theorem takes no conjecture as a hypothesis.

## Proof pointer

In `JSP777/Recurrence.lean`, `climb` and `sequence` start with $x=5$ and
iterate $x\mapsto x(16x^4-20x^2+5)$. Each step gains a factor of $5$
while preserving $x-1=a^2$ and $x+1=6b^2$ for some integers $a,b$.
At $n=x-1$, `triples` uses the squares $a^2,b^2$ and a large even power
of $5$ dividing $x$. Then `lower_product` and `B_product` pass from the
product of individual powerful parts to the powerful part of the block.

**Read status.** Claims checked. The statement and recurrence were read
on 2026-12-20. The Lean proof was not built or verified here.

## Bears on

- [[../wiki/problems/diophantine_problems/E0935/_index|Problem 935]] asks
  for the infinite limsup in part (ii). Liu's
  [[number_theory/liu_2026_number_theory_notes/erdos_935|written argument]]
  uses a Pell sequence.
