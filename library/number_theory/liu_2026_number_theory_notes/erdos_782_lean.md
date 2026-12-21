---
name: number_theory/liu_2026_number_theory_notes/erdos_782_lean
title: The two Lean statements of Erdos782.erdos_782.parts
desc: |
  Liu's Lean development states that square quasi-progressions have bounded
  length at each fixed width and cubes of squares have bounded dimension.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

Peilin Liu, with assistance from OpenAI Codex,
[`JSP642.lean`](https://github.com/peilinliu66-dev/jsp-000737-lean/blob/46c8c6c823bdcbef8212df990884d5e3d81d7839/JSP642.lean),
13 December 2026, in the companion Lean repository of the
[[number_theory/liu_2026_number_theory_notes/_index|collection]]. The file
header and `LICENSE` give Apache-2.0, read on 2026-12-20.

The two theorems take no hypothesis. They use the definitions in lines
30–38, restated in expanded form in `Verify782.lean`.

- `Erdos782.erdos_782.parts.i` (line 53) denies that some integer $C>0$
  works for every length $k$, with $k$ natural squares whose successive
  gaps are all between $d$ and $d+C$ for some integer $d\ge1$.
- `Erdos782.erdos_782.parts.ii` (line 160) denies that for every $d$
  there exist integers $a,b_1,\ldots,b_d$ with every $b_i\ne0$ such that
  $a+\sum_{i\in I}b_i$ is a square for every subset $I$ of the indices.

## Proof pointer

Each applies `SquareGrid.integer_bound` in `SquareGrid.lean`, which rules
out finite sets $A,B$ of integers both arbitrarily large with $A+B$ in
the squares. Repeated strings of gap errors produce such sets of starts
and offsets. Splitting a cube's generators in half produces two sets of
subset sums, with the base added to one. The
[submission](https://github.com/TheJustinSunPrize/awards/pull/5798) credits
OpenAI's Vojta development for the uniform linear forms input.

**Read status.** Claims checked on 2026-12-20 against the definitions,
the two theorem statements and their restatements. The applications of
the rectangle bound and its statement were read. No proof verification,
build or replay here.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0782/_index|#782]] has both
  questions negated, without the numerical bounds of the
  [[number_theory/liu_2026_number_theory_notes/erdos_782|written note]].
