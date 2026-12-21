---
name: number_theory/liu_2026_number_theory_notes/erdos_367_lean
title: Erdos367.erdos_367.parts.i
desc: |
  Liu's Lean theorem states the upper bound $n^{2+o(1)}$ for the product
  of the powerful parts of any fixed number of consecutive integers.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

Peilin Liu, with assistance from OpenAI Codex,
[`JSP303.lean`, lines 43–75](https://github.com/peilinliu66-dev/jsp-000737-lean/blob/169e1368586f65b0a468dc5e55f40328df5132d7/JSP303.lean#L43-L75),
12 December 2026 UTC, companion Lean development to the
[[number_theory/liu_2026_number_theory_notes/_index|notes]].
The file carries the Apache-2.0 notice of the Formal Conjectures authors,
read on 2026-12-20.

For every integer $k\ge1$ there is a real sequence $e(n)\to0$ such that
for all sufficiently large natural numbers $n$,

$$
\prod_{n\le m<n+k}B_2(m)\le n^{2+e(n)}.
$$

The definition in `JSP777/Parts.lean`, lines 23–24, multiplies the whole
prime powers of exponent at least two in $m$. The theorem has no abc
hypothesis.

## Proof pointer

For $K=\max(k,2)$ put $F=\prod_{i=0}^{K-1}(n+i)$. In `JSP777/Bound.lean`,
`bound` applies `uniformFormsBound` from OpenAI's Vojta development to
obtain $(K-1-\eta)\log n\le\log\operatorname{rad}(F)+A$ eventually for
$0<\eta\le1$. As in
[[number_theory/liu_2026_number_theory_notes/erdos_935_parts_i|Liu's bound for Problem 935(i)]],
the theorem `upper` in `JSP777/Upper.lean` takes
$\eta=\min(\varepsilon/4,1)$ to give $B_2(F)<n^{2+\varepsilon}$ eventually
for each $\varepsilon>0$. The product $P$ on the left is at most $B_2(F)$
by `block_mono` and `B_product`. The proof takes
$e(n)=\max(0,\log P/\log n-2)$ for $n>1$.

**Read status.** Claims checked on 2026-12-20 against the definition,
the statement and the cited proof steps. The imported development and
proofs have not been verified or rebuilt here.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0367/_index|Problem 367]] asks
  for this bound first. The
  [[number_theory/liu_2026_number_theory_notes/erdos_367|written theorem]]
  covers all $r$-full parts by a different route.
