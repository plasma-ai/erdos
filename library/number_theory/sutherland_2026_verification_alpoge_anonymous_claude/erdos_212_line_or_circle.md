---
name: number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_212_line_or_circle
title: "rationalDistance_lineOrCircle in project 03"
desc: |
  The Lean statement puts a planar rational-distance set larger than
  Ackermann's function at (12, 5) on one line with at most four exceptions
  or one circle with at most three.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Levent Alpöge, an anonymous collaborator and Claude, in
[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/_index|Andrew V. Sutherland's readable edition]]
of 16 December 2026. The source declaration is
`Arithmetic.CurveAndDistanceBounds.rationalDistance_lineOrCircle` in
[project 03, `UniformBounds.lean`, line 64](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/03-effective-mordell-skolem-ridout/src/P/DiophantineApplications/CurveAndDistanceBounds/UniformBounds.lean#L64).
Sutherland wrote the
[standalone statement](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/statements/RationalDistanceSetsLineOrCircle.lean)
for this edition. Its `NOTICE` gives Apache-2.0, read 2026-12-20.

## Statement

Put $N=\operatorname{ack}(12,5)$, with Mathlib's Ackermann function.
Suppose every two points of $S\subseteq\mathbb R^2$ have rational
distance and $|S|>N$, allowing infinite $S$. The statement asserts that
some $T\subseteq S$ satisfies one of the following.

- $T$ is collinear and $|S\setminus T|\le4$.
- $T$ lies on a circle and $|S\setminus T|\le3$.

## Proof pointer

The declaration takes `cardEqGenus.line_or_circle` at parameter zero.
The edition's
[`theoremProved`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/bridges/RationalDistanceSetsLineOrCircleProved.lean)
identifies the definitions by reflexivity and transfers the result.
Sutherland's
[check report](https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html)
of 16 December 2026 records passing comparisons, kernel checks and
`lake comparator` for the standalone statement.

**Read status.** Claims checked on 2026-12-20 against the standalone file,
the source declaration and the transfer. The underlying proof was not
verified here. Nothing was built or replayed.

**Bears on.**

- [[../wiki/problems/distance_problems/E0212/_index|Problem 212]] follows
  in the negative by
  [[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_212|Sutherland's implication]].
