---
name: number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_213
title: "rationalDistance_generalPosition in project 03"
desc: |
  The Lean statement bounds the size of a planar rational-distance set
  with no three points collinear and no four concyclic by Ackermann's
  function at (12, 5).
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Levent Alpöge, an anonymous collaborator and Claude, in
[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/_index|Andrew V. Sutherland's readable edition]]
of 16 December 2026. The source declaration is
`Arithmetic.CurveAndDistanceBounds.rationalDistance_generalPosition` in
[project 03, `UniformBounds.lean`, line 59](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/03-effective-mordell-skolem-ridout/src/P/DiophantineApplications/CurveAndDistanceBounds/UniformBounds.lean#L59).
Sutherland wrote the
[standalone statement](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/statements/RationalDistanceSetsGeneralPosition.lean)
for this edition. Its `NOTICE` gives Apache-2.0, read 2026-12-20.

## Statement

Suppose $S\subseteq\mathbb R^2$ has rational distances between all
pairs. Suppose no three-element subset of $S$ is collinear and no
four-element subset lies on a circle. The statement asserts that
$|S|\le\operatorname{ack}(12,5)$, with Mathlib's Ackermann function.
The Lean bound uses `Set.encard`, so finiteness is part of the conclusion.

## Proof pointer

The declaration specializes `cardEqGenus.general` at parameter zero.
Sutherland's
[check report](https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html)
of 16 December 2026 records passing comparison and kernel checks and
`lake comparator` for `RationalDistanceSetsGeneralPosition`. It lists
`propext`, `Classical.choice` and `Quot.sound` for this target.

**Read status.** Claims checked against the standalone definitions and
statement and the source declaration on 2026-12-20. The report was
read for this target. No underlying proof was verified or replayed here.

**Bears on.**

- [[../wiki/problems/distance_problems/E0213/_index|Problem 213]] asks
  for integers as distances. These are rational, so the bound would
  exclude every $n>\operatorname{ack}(12,5)$ in that question.
