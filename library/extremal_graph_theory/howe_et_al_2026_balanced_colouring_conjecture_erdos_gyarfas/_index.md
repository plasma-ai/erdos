---
name: extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas
title: The balanced colouring conjecture of Erdős and Gyárfás
desc: |
  Howe, Huffman, Kohlmeyer and Kruer claim that every edge coloring of
  $K_{r^2+1}$ with $r\ge3$ colors misses a color on some $r+1$ vertices.
  They give a manuscript and a Lean development.
license: unstated
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# The balanced colouring conjecture of Erdős and Gyárfás

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/theorem_1|theorem_1]]: For each integer $r\ge3$ the authors claim a set of $r+1$ vertices
avoiding some color in every $r$-coloring on $r^2+1$ vertices.

***

**Source.** Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
*The balanced colouring conjecture of Erdős and Gyárfás*, 17 December
2026. The version read is the authors'
[214-page manuscript](https://github.com/H0W4RD-dev/erdos-617-proof/blob/609ef9b72d6d8bcdb7fa8d2207f61ee0ffe61cdf/Erdos-617-complete.pdf)
and its accompanying
[Lean development](https://github.com/H0W4RD-dev/erdos-617-proof/blob/609ef9b72d6d8bcdb7fa8d2207f61ee0ffe61cdf/Lean/Erdos617.lean).
The authors credit OpenAI Codex with developing the argument and preparing
the manuscript and formalization under Howe's direction.

**License.** No license found for the repository PDF. The
[Hexagon v1 record](https://hexagonmath.org/abs/2612.03219v1) lists
CC BY 4.0 for its edition. `Lean/LICENSE` gives Apache-2.0 for the Lean
project. Terms read 2026-12-20. No file of this source is held.

**Result.**
[[extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/theorem_1|Theorem 1]]
would rule out a coloring in which every $r+1$ vertices see all $r$
colors. The argument chooses a sparsest color and studies independent
sets in its graph. The paper uses computer-assisted inequalities. The
authors say the Lean proof establishes the requisite bounds internally.

**Read status.** Claims checked. The statement and outline on pp. 1--2,
Section 59 and the final Lean declaration with its case split were
read on 2026-12-20. The calculations and proof were not verified here.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0617/_index|Problem 617]].
  The claimed
  range covers every integer in the question.
