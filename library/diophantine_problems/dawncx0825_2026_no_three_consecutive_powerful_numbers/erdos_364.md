---
name: diophantine_problems/dawncx0825_2026_no_three_consecutive_powerful_numbers/erdos_364
title: Erdos364.erdos_364
desc: |
  The Lean theorem excludes a powerful triple starting at any natural number.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Statement.** In the
[[diophantine_problems/dawncx0825_2026_no_three_consecutive_powerful_numbers/_index|15 December 2026 development]],
`relative/Solution.lean`, lines 7–12, states that there is no $n\in\mathbb N$
for which each of $n,n+1,n+2$ is divisible by the square of every prime
in its factorization. `JSP300/Basic.lean` defines `Nat.Powerful` as
`Nat.Full 2`. Zero satisfies it, but the triple starting there contains
$2$, which fails it.

**Proof.** The theorem applies `Relative.remaining64` to
`Finite.forms32 Relative.Three.budget`. The README describes a bound on
the center in terms of its squarefree part, then a division into intervals
with a search using constraints from both neighbors. It credits
[[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_1_1|OpenAI's Theorem 1.1]]
and says the finite argument does not assume completeness of the paper's
pair table.

**Read status.** Claims checked in the definition, the theorem and
`StatementCheck.original`. The final proof term and the README's outline
were read. The underlying proofs and certificates were not checked here.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0364/_index|Problem 364]]
  is the same assertion in question form for positive starts.
