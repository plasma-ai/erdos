---
name: distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/not_erdos_212
title: "Erdos212.not_erdos_212"
desc: |
  Guillabert's Lean theorem proves that no dense subset of the complex
  plane has rational distances between all distinct pairs of points.
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T02:30:42Z
---

***

**Source.** Max Guillabert,
[[distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/_index|Lean development for Problem 212]],
[`Solution.lean`](https://github.com/max-otc/crx-erdos-212/blob/730fd86d540a676e68fb07e9af8e95a85a53518d/Solution.lean),
`Erdos212.not_erdos_212`, the version in Palomar entry
PALOMAR-2026-12-19-000062, version 1.

## Statement

Guillabert states that there is no dense $S\subseteq\mathbb C$ such that
$|z-w|\in\mathbb Q$ whenever $z,w\in S$ are distinct. The theorem has no
hypothesis. Its type negates `Erdos212.erdos_212` in Formal Conjectures.

## Proof pointer

`Solution.lean` applies `not_erdos_212_of_costs` to `five_costs`.
In `Distances.lean` a similarity puts two points at $0,1$, and the pairs
$(z,\bar z)$ are Zariski dense with coordinates in one quadratic field.
The README describes how the arithmetic files use the squares
$(z-a)(\bar z-\bar a)$ for five fixed $a$ and compare estimates for
the joint radical of two Belyi polynomial values. The resulting height
bound off a proper algebraic subset would give only finitely many points
there by Northcott's theorem, contradicting density.

**Read status.** Claims checked on 2026-12-20 against the challenge,
solution and Formal Conjectures statement. The proof outline and parts
of the geometric reduction were read.

**Standing.** Accepted as formalized. On 2026-12-22 Plasma AI rebuilt
the registered Lean `v4.35.0-rc2` development. Comparator accepted the
solution and the
[[distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/evidence/verify/replay_receipt|kernel replay]]
checked the theorem's entire dependency closure. The
[[distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/evidence/verify/statement_fidelity/grade|graded statement review]]
covers the full negative answer under the Euclidean metric. The review
used the challenge itself and did not compare the separate Formal
Conjectures file.

**Bears on.**

- [[../wiki/problems/distance_problems/E0212/_index|Problem 212]] uses
  the same metric under the identification $\mathbb C=\mathbb R^2$.
