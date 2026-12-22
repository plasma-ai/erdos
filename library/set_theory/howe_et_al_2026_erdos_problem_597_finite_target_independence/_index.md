---
name: set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence
title: Erdős problem 597 and finite-target independence
desc: |
  Howe, Huffman, Kohlmeyer and Kruer give a ZFC counterexample for an
  uncountable target. Assuming consistency of ZFC, they prove independence
  for the universal finite assertion and for one fixed finite graph.
license: reserved
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T05:02:36Z
---

# Erdős problem 597 and finite-target independence

[[set_theory/_index|..]]

[[set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/corollary_1_3|corollary_1_3]]: Assuming consistency of ZFC, the universal finite assertion and the
assertion for a single fixed finite graph are each independent of ZFC.

[[set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/theorem_1_1|theorem_1_1]]: A connected bipartite graph on $\aleph_1$ vertices with diameter at
most three and no $K_{\aleph_0,\aleph_0}$ gives a counterexample in ZFC.

[[set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/theorem_1_2|theorem_1_2]]: The relation fails for one fixed finite $K_4$-free graph under the
continuum hypothesis and holds for every finite graph under Martin's
axiom for $\aleph_1$ dense sets.

***

**Source.** Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
*Erdős problem 597 and finite-target independence*, 12 November 2026,
[manuscript source](https://github.com/Ghuffy1/erdos-597/blob/279825a39739918a2553880a32ec9ab1dee1f780/paper/erdos597.tex)
and
[Lean development](https://github.com/Ghuffy1/erdos-597/tree/279825a39739918a2553880a32ec9ab1dee1f780/formal).
The [Hexagon posting](https://hexagonmath.org/abs/2611.00783v1) is dated
21 November 2026.

**License.** At the linked revision `COPYRIGHT.md` reserves rights to the
original material. It identifies Flypitch and the adapted Formal
Conjectures statement as Apache 2.0. The Hexagon record labels its edition
CC BY 4.0 (all read 2026-12-20). No file of this source is held.

**Digest.** For [[../wiki/problems/set_theory/E0597/_index|Problem 597]],
[[set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/theorem_1_1|Theorem 1.1]]
uses nested intervals to omit a bipartite target. For finite graphs
[[set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/theorem_1_2|Theorem 1.2]]
gives opposite conclusions under the continuum hypothesis and Martin's
axiom for $\aleph_1$ dense sets.
[[set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/corollary_1_3|Corollary 1.3]]
draws the independence conclusions.

**Read status.** Proof verified for Theorems 1.1 and 1.2 and Corollary
1.3 in §§1–7 of the 12 November manuscript by the
[[../wiki/problems/set_theory/E0597/claims/evidence/verify/whole_claim/report|independent review]]
and
[[../wiki/problems/set_theory/E0597/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026. The finite ordering argument is proved in §6.
The external partition theorem was checked as stated by Chen, Garti
and Weinert, and the relative consistency statements in Neeman's notes.
The review excludes their proofs. The Lean endpoints were read on
20 December 2026 without a build or audit. The Hexagon edition was
outside the review.
