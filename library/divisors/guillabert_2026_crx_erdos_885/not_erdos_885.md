---
name: divisors/guillabert_2026_crx_erdos_885/not_erdos_885
title: Erdos885.not_erdos_885
desc: |
  Guillabert claims that some $k\ge1$ precludes $k$ positive integers
  with at least $k$ common factor differences.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.** [[divisors/guillabert_2026_crx_erdos_885/_index|Guillabert]],
`Solution.lean`, `Erdos885.not_erdos_885`, with `Definitions.lean`.

**Statement.** For a positive integer $n$ put
$D(n)=\{|a-b|:a,b\in\mathbb N,\ ab=n\}$. The Lean theorem negates the
assertion that for every $k\ge1$ there is a set $S$ of $k$ positive
integers with $\lvert\bigcap_{n\in S}D(n)\rvert\ge k$.

**Proof pointer.** `GridChart.obstruction` in `GridVojta.lean` uses
`grid_bound_charge` from `Access.lean`, which applies `Menu.bound_charge`
to OpenAI's unrefereed `Jacobian.integerJacobianBound`. The obstruction
is a nonzero rational polynomial $P$ vanishing on all ten-tuples of
rationals $x_1,\ldots,x_5,y_1,\ldots,y_5$ with every $y_j-x_i$ a square.
Take $x_i$ from the values $-4n$ and $y_j$ from the squares of the common
differences. Each $y_j-x_i$ is the square of a sum of factors.
`transfer` takes $k=\deg P+1$. With $k$ choices per coordinate the
Combinatorial Nullstellensatz would force $P=0$.

**Read status.** Claims checked. Read the definition, the conclusion and
transfer proof, and the calls to the Jacobian estimate on 2026-12-20.
No build or proof verification.

**Bears on.** The set $S$ can be ordered increasingly, giving the exact
negation of [[../wiki/problems/divisors/E0885/_index|Problem 885]].
