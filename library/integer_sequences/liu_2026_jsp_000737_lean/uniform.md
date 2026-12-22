---
name: integer_sequences/liu_2026_jsp_000737_lean/uniform
title: Erdos873.uniform
desc: |
  Liu proves that for each positive exponent one block length suffices
  for all strictly increasing sequences of positive integers and all
  positive real thresholds.
created: 2026-12-22T03:53:47Z
updated: 2026-12-22T03:53:47Z
---

***

**Source.** [[integer_sequences/liu_2026_jsp_000737_lean/_index|Liu]],
`JSP724.lean`, lines 31–35 and 106–171, `Erdos873.F` and
`Erdos873.uniform`.

**Statement.** For every real $\varepsilon>0$ there is a positive
integer $k$ such that for every infinite strictly increasing sequence
$A=(a_i)_{i\ge1}$ of positive integers and every real $X>0$,

$$
F(A,X,k)=\#\{i\ge1:L_{i,k}<X\}<X^\varepsilon,
\qquad L_{i,k}=\operatorname{lcm}(a_i,\ldots,a_{i+k-1}).
$$

Two different starts count separately even if their blocks overlap or
have the same least common multiple. Lean indexes the first term by
zero. For $k>0$, a qualifying start in the displayed indexing satisfies
$i\le a_i\le L_{i,k}<X$, so the count is finite. A length of zero
cannot work, since the empty least common multiple is one and every
start would qualify at $X=2$.

**Proof pointer.** Put $\delta=\varepsilon/4$. In `JSP737/Divisors.lean`,
`ShortDivisors.short_interval` uses OpenAI's `jointRadicalBound` to
give a bound $r$ depending only on $\delta$ for the number of divisors
of $n\ge1$ in $[u,u(1+n^{-\delta})]$ for any $u>0$. For $k>r$, the
first $r+1$ terms of a block are distinct divisors of $L_{i,k}$.
Thus `few_close` gives $a_{i+r}>a_i(1+L_{i,k}^{-\delta})$.

For $X>k$, let $g_i=\log\min(a_i,X)$. Every counted block has
$a_i,a_{i+r}<X$, so

$$
g_{i+r}-g_i\ge\log(1+X^{-\delta})\ge X^{-\delta}/2.
$$

The increments are nonnegative at every start. By cancellation their
sum over any initial segment is at most $r\log X$ (`shifts`).
Choose $k>r$ so large that $2rX^\delta\log X<X^\varepsilon$ for
all $X>k$ (`growth`). For $0<X\le k$ the count vanishes because
$L_{i,k}\ge a_{i+k-1}\ge k$.

**Read status.** Proof verified for `Erdos873.uniform`. The
[[integer_sequences/liu_2026_jsp_000737_lean/evidence/verify/replay_receipt|kernel replay]]
of 22 December 2026 includes the divisor bound and its dependencies.
The
[[integer_sequences/liu_2026_jsp_000737_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
of that day confirms the order of quantifiers and the strict bound
for positive terms and thresholds.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0873/_index|Problem 873]].
  The theorem gives the
  [[integer_sequences/liu_2026_jsp_000737_lean/erdos_873|answer for a given sequence]]
  with a length independent of that sequence.
