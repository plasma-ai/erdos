---
name: number_theory/liu_2026_number_theory_notes/erdos_935_parts_i
title: "JSP777.lean: Erdos935.erdos_935.parts.i"
desc: |
  Liu's Lean theorem states the eventual $n^{2+\varepsilon}$ bound on
  the powerful part of a fixed block of consecutive integers.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

Peilin Liu, with OpenAI Codex,
[JSP777.lean](https://github.com/peilinliu66-dev/jsp-000737-lean/blob/9a4682e058fb40deda6e28dd299baaaf91dccc02/JSP777.lean),
12 December 2026 UTC, `Erdos935.erdos_935.parts.i`, in the Lean companion
to [[number_theory/liu_2026_number_theory_notes/_index|Liu's notes]].
The file carries an Apache-2.0 notice.

For every real $\varepsilon>0$ and integer $\ell\ge1$, Liu states that
$Q_2(n(n+1)\cdots(n+\ell))<n^{2+\varepsilon}$ eventually. The definition
`Erdos367.B 2` in `JSP777/Parts.lean` multiplies the full prime powers of
exponent at least two. No conjecture is assumed.

## Proof pointer

For $k=\ell+1$ and $M=\prod_{i=0}^{k-1}(n+i)$, `JSP777/Bound.lean`,
`bound`, invokes `uniformFormsBound` from OpenAI's unrefereed Lean
development of Vojta's conjecture. For $0<\eta\le1$ it obtains
$(k-1-\eta)\log n\le\log\operatorname{rad}(M)+A$ eventually.
`JSP777/Upper.lean`, `upper`, combines this with $M\le(2n)^k$ and the
primewise bound $Q_2(M)\operatorname{rad}(M)^2\le M^2$. The final step
`prod_eq` identifies the product with that on $[n,n+\ell]$.

**Read status.** Claims checked. The definition, theorem and cited steps
were read on 2026-12-20. Neither the proof nor its imports were rebuilt
or verified here.

## Bears on

- Part (i) of [[../wiki/problems/diophantine_problems/E0935/_index|Problem 935]]
  is the fixed block case. The
  [[number_theory/liu_2026_number_theory_notes/erdos_935_theorem_2|written uniform estimate]]
  also treats varying shifts.
