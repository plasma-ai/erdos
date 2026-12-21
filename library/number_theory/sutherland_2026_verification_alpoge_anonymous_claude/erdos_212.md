---
name: number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_212
title: "ErdosUlamBridge.fc_not_erdos_ulam_of_alpoge"
desc: |
  Sutherland's Lean theorem deduces the negative answer to the Erdős–Ulam
  problem from the line or circle bound of project 03.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Andrew V. Sutherland,
[`ErdosUlamBridge.lean`, lines 635–637](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/formal-conjectures/ErdosUlamBridge.lean#L635-L637)
in his
[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/_index|edition of the Alpöge–Anonymous–Claude proofs]],
16 December 2026. The edition's `NOTICE` gives Apache-2.0, read 2026-12-20.

## Statement

Assume
[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_212_line_or_circle|the project 03 line or circle bound]]
for planar rational-distance sets of size greater than
$\operatorname{ack}(12,5)$. Then there is no dense set in the Euclidean
plane in which the distance between every two points is rational.

The theorem takes `RationalDistanceSetsLineOrCircle.Statement` as an
argument. Its conclusion negates the copy of the Formal Conjectures
Wikipedia statement in lines 37–49, with the plane modeled by
`EuclideanSpace ℝ (Fin 2)`. The proof of the input is separate.

## Proof pointer

`not_erdos_ulam_of_upToFinite` in the same file applies the bound to
a dense set, which must be infinite. Removing finitely many points
preserves density in the plane, whereas a line or circle is nowhere dense.
The accompanying
[log](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/formal-conjectures/ErdosUlamBridge.log)
lists only `propext`, `Classical.choice` and `Quot.sound` for this
implication.

**Read status.** Claims checked on 2026-12-20 against the definitions,
the implication and its application of the finite-exception argument.
The log was read. No proof was verified or replayed here.

**Bears on.**

- [[../wiki/problems/distance_problems/E0212/_index|Problem 212]] asks
  exactly the existence question negated in the conclusion.
