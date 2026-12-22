---
name: diophantine_problems/kearney_2026_open_math_agents/erdos_935_parts_iii
title: "Erdos935.erdos_935.parts.iii: the limit from the three-factor case"
desc: |
  Kearney proves the zero limit for each fixed block length of at least three
  by applying abc to three of them and controlling their common primes
  with the rest.
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T02:47:05Z
---

***

## Statement

Steven Kearney, with OpenAI Codex,
[[diophantine_problems/kearney_2026_open_math_agents/_index|Erdős 935 in Lean]],
[version 1.0.0](https://github.com/steven-khimba/open-math-agents/releases/tag/erdos935-v1.0.0),
12 December 2026, `research/Erdos935/All935.lean`, and the
[Palomar package](https://github.com/steven-khimba/palomar935/blob/8cfba7dcdb2d3a9d616c43e7e7aaf8e140fbfc25/Solution.lean#L1549-L1552),
`Solution.lean`, `Erdos935.erdos_935.parts.iii`. The registry records
Apache-2.0 for the package.

For every integer $\ell\ge2$, Kearney proves that the largest powerful
divisor of $n(n+1)\cdots(n+\ell)$, divided by $n^{\ell+1}$, tends to
zero as $n\to\infty$.

## Proof pointer

`ABCConsequences.consecutivePowerfulPart` combines arguments credited to
Left to Solve. For $A=n(n+1)(n+2)$ the step credited to `tox5tox5`
applies the package's port of
[[diophantine_problems/openai_2026_abc_conjecture_lean/abc|OpenAI's uniform-constant abc theorem]]
with exponent $5/4$ to $1+n(n+2)=(n+1)^2$. Together with
$Q_2(A)\operatorname{rad}(A)^2\le A^2$ this gives $Q_2(A)=o(n^3)$.

For $B=\prod_{i=3}^{\ell}(n+i)$ every prime dividing both $A$ and $B$ is
at most $\ell$. The reduction credited to `Oceanswave` bounds $Q_2(AB)$
by $Q_2(A)B\prod_{p\le\ell}p$, with the last product over primes. Since
$B=O_\ell(n^{\ell-2})$, the three-factor estimate suffices.

**Read status.** Proof verified for part (iii) in `palomar935`. The
statements, reduction and use of abc in `Solution.lean` were read on
2026-12-20. The
[[diophantine_problems/kearney_2026_open_math_agents/evidence/verify/replay_receipt|kernel replay]]
of 22 December 2026 covers the three-factor argument and the extension
to longer blocks. The
[[diophantine_problems/kearney_2026_open_math_agents/evidence/verify/statement_fidelity/grade|graded statement review]]
checks the zero limit with denominator $n^{\ell+1}$ for every fixed
$\ell\ge2$.

## Bears on

- [[../wiki/problems/diophantine_problems/E0935/_index|Problem 935]] asks for
  the zero limit in part (iii).
