---
name: set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence
title: Erdős problem 597 and finite-target independence
desc: |
  Howe, Huffman, Kohlmeyer and Kruer claim a ZFC counterexample for an
  uncountable target and independence from ZFC for finite targets.
license: reserved
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# Erdős problem 597 and finite-target independence

[[set_theory/_index|..]]

[[set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/corollary_1_3|corollary_1_3]]: The paper claims relative independence both for the universal finite
assertion and for a single fixed finite graph.

[[set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/theorem_1_1|theorem_1_1]]: The authors claim a connected bipartite counterexample on aleph-one
vertices with diameter at most three and no infinite biclique.

[[set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/theorem_1_2|theorem_1_2]]: The authors claim failure at one fixed finite target under the continuum
hypothesis and success at every finite target under Martin's axiom for
aleph-one dense sets.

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

**Read status.** Claims checked against §1 of the TeX manuscript. The
proof of Theorem 1.1, parts of the finite argument and the Lean endpoints
were read. No verification or build was made here.
