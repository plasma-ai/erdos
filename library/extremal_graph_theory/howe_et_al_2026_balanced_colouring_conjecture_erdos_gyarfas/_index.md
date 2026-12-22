---
name: extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas
title: The balanced colouring conjecture of Erdős and Gyárfás
desc: |
  Howe, Huffman, Kohlmeyer and Kruer prove in Lean that every edge
  coloring of $K_{r^2+1}$ with $r\ge3$ colors misses a color on
  some $r+1$ vertices.
license: Apache-2.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T06:06:37Z
---

# The balanced colouring conjecture of Erdős and Gyárfás

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 617.

[[extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/theorem_1|theorem_1]]: For every integer $r\ge3$, each $r$-coloring of the edges of
$K_{r^2+1}$ misses a color on some $r+1$ vertices.

***

**Source.** Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
*The balanced colouring conjecture of Erdős and Gyárfás*, 17 December
2026. The version read is the authors'
[214-page manuscript](https://github.com/H0W4RD-dev/erdos-617-proof/blob/609ef9b72d6d8bcdb7fa8d2207f61ee0ffe61cdf/Erdos-617-complete.pdf)
and its accompanying
[Lean development](https://github.com/H0W4RD-dev/erdos-617-proof/blob/609ef9b72d6d8bcdb7fa8d2207f61ee0ffe61cdf/Lean/Erdos617.lean).
The authors credit OpenAI Codex with developing the argument and preparing
the manuscript and formalization under Howe's direction.

**Held source.** The
[archive](evidence/assets/erdos_617_formalization.tar.gz) contains
the 33 files in
[`Lean/`](https://github.com/H0W4RD-dev/erdos-617-proof/tree/609ef9b72d6d8bcdb7fa8d2207f61ee0ffe61cdf/Lean)
at revision `609ef9b72d6d8bcdb7fa8d2207f61ee0ffe61cdf` of
`H0W4RD-dev/erdos-617-proof`. It excludes the root README,
manuscript PDF and ZIP of supporting checks. The
[[extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/evidence/_index|reproduction instructions]]
identify the separate comparison statement and configuration.

**License.** The archive's `Lean/LICENSE` gives Apache-2.0.
`Lean/Erdos617.lean` retains the Formal Conjectures Authors'
copyright notice for the statement headers. The adaptation of
[harfe's fixed-point proof](https://github.com/harfe/fixed-point-theorems-lean4/tree/93a3eed3364281a9dbf9652bb52356a8db65057c)
retains the MIT notice in `Lean/Erdos617/FixedPoint.lean`. These
notices were read on 22 December 2026. On 20 December 2026 no
license was found for the repository PDF. The
[Hexagon v1 record](https://hexagonmath.org/abs/2612.03219v1) lists
CC BY 4.0 for its edition.

**Result.**
[[extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/theorem_1|Theorem 1]]
rules out a coloring in which every $r+1$ vertices see all $r$ colors.
The argument chooses a sparsest color and studies independent sets in
its graph. The [initial estimates](https://github.com/H0W4RD-dev/erdos-617-proof/blob/609ef9b72d6d8bcdb7fa8d2207f61ee0ffe61cdf/Lean/Erdos617/Graph.lean#L9-L11)
adapt [Robert Sneiderman's fixed-case work](https://github.com/Robby955/erdos-617-fixed-cases/tree/cutoff-2026-12-13)
and credit Davis and Astra. The formal proof establishes the bounds it
needs without the manuscript's external computations.

**Read status.** Proof verified for the Lean theorem `Erdos617.erdos_617`
by the [[extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/evidence/verify/replay_receipt|kernel replay]]
and [[extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026. The manuscript remains at claims checked.
The statement and outline on pp. 1--2, Section 59 and the final Lean
case split were read on 20 December 2026. The written proof, its
computations and the separate variants are outside the verification.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0617/_index|Problem 617]].
  The theorem covers every integer in the question.
