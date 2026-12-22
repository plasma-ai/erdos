---
name: diophantine_problems/kearney_2026_open_math_agents/erdos_935_parts_ii
title: "Erdos935.erdos_935.parts.ii: Kearney's port of Veljjanoski's proof"
desc: |
  Kearney adapts Veljjanoski's Lean proof of the infinite limsup for
  every fixed block length of at least three.
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T02:47:05Z
---

***

## Statement

Steven Kearney, with OpenAI Codex,
[[diophantine_problems/kearney_2026_open_math_agents/_index|Erdős 935 in Lean]],
[version 1.0.0](https://github.com/steven-khimba/open-math-agents/releases/tag/erdos935-v1.0.0),
12 December 2026, `research/Erdos935/All935.lean`, and the
[Palomar package](https://github.com/steven-khimba/palomar935/blob/8cfba7dcdb2d3a9d616c43e7e7aaf8e140fbfc25/Solution.lean#L1545-L1547),
`Solution.lean`, `Erdos935.erdos_935.parts.ii`. The registry records
Apache-2.0 for the package. The release's `Pell-LICENSE` gives MIT for
Daniel Veljjanoski's proof.

For every integer $\ell\ge2$ and real $C$, Kearney proves that
$Q_2(n(n+1)\cdots(n+\ell))>Cn^2$ for arbitrarily large positive integers
$n$, where $Q_2$ denotes the largest powerful divisor.

## Proof pointer

`Pell935.lean` in the release and `Erdos935Proof.parts_ii` in the package
adapt
[[diophantine_problems/veljjanoski_2026_erdos_935_powerful_parts_products_consecutive_integers/erdos_935_parts_ii|Veljjanoski's proof]].
For $x^2-8y^2=1$ with $3^{k+1}\mid x$ and $k\ge1$, take $n=x-1$.
Then $8y^2\,3^{k+1}$ is a powerful divisor of the first three factors.
Cubing $x+y\sqrt8$ repeatedly provides arbitrarily large $k$. This part
does not use abc.

**Read status.** Proof verified for part (ii) in `palomar935`. The
statements and the Pell construction were read on 2026-12-20. The
[[diophantine_problems/kearney_2026_open_math_agents/evidence/verify/replay_receipt|kernel replay]]
of 22 December 2026 covers Kearney's adaptation. The
[[diophantine_problems/kearney_2026_open_math_agents/evidence/verify/statement_fidelity/grade|graded statement review]]
checks that exceeding each bound arbitrarily far out is equivalent to
infinite limsup.

## Bears on

- [[../wiki/problems/diophantine_problems/E0935/_index|Problem 935]] asks for
  this infinite limsup in part (ii).
