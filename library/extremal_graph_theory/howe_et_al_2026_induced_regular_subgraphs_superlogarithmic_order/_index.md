---
name: extremal_graph_theory/howe_et_al_2026_induced_regular_subgraphs_superlogarithmic_order
title: Induced regular subgraphs of superlogarithmic order
desc: |
  Howe, Huffman, Kohlmeyer and Kruer claim a Lean proof that every graph on
  sufficiently many vertices has a regular induced subgraph of order greater
  than any prescribed constant times the logarithm of the number of vertices.
license: reserved
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# Induced regular subgraphs of superlogarithmic order

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/howe_et_al_2026_induced_regular_subgraphs_superlogarithmic_order/bounty_target|bounty_target]]: The Lean target says that the largest order of a regular induced subgraph
guaranteed in every graph on $n$ vertices, divided by $\log n$, tends to
infinity.

***

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer, *Induced regular
subgraphs of superlogarithmic order*, Lean 4, December 2026. The
[Conjectures.io record](https://conjectures.io/results/d1dfe82e-e8ad-4fa3-bee6-52bcfd23b73e)
credits the account JenW1N. The
[header of Main.lean](https://conjectures.io/results/d1dfe82e-e8ad-4fa3-bee6-52bcfd23b73e/solution)
names the four authors in this order and credits assistance from OpenAI
systems. The record dates verification to 12 December, approval to 15 December
and certification to 17 December.

**License.** The header credits the
[polynomial Freiman–Ruzsa formalization](https://github.com/teorth/pfr)
and gives the Apache License 2.0 for the code adapted from it. Neither the
header nor the record, read on 20 December 2026, gave terms for the whole
file. The
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/conjectures_io_2026_lean_solutions_erdos_problems|site terms as read on 14 October 2026]]
license the submission to the site alone. No file of this source is held.

**Digest.** The authors claim the full limit in
[[../wiki/problems/extremal_graph_theory/E0082/_index|Problem 82]].
The review describes a proof by excluding graphs with no large regular
induced subgraph. It uses sampling, Fourier and moment estimates, and
corrections modulo powers of two. The adapted code supplies an entropy
argument for groups of bounded torsion.

**Read status.** Claims checked. The
[[extremal_graph_theory/howe_et_al_2026_induced_regular_subgraphs_superlogarithmic_order/bounty_target|target of the Lean proof]]
was read in the record and compared with the definitions in
formal-conjectures. The source preview shows the first 500 lines of
`Main.lean`. The full proof was neither read nor replayed here.
