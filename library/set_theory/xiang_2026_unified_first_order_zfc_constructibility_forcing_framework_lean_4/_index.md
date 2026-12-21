---
name: set_theory/xiang_2026_unified_first_order_zfc_constructibility_forcing_framework_lean_4
title: "A Unified First-Order ZFC, Constructibility, and Forcing Framework in Lean 4"
desc: |
  Xiang reports Lean formalizations of three independence results. For the
  free-set question at $\aleph_\omega$ the hypothesis is satisfiability of
  ZFC plus a measurable cardinal.
license: CC-BY-4.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# A Unified First-Order ZFC, Constructibility, and Forcing Framework in Lean 4

[[set_theory/_index|..]]

[[set_theory/xiang_2026_unified_first_order_zfc_constructibility_forcing_framework_lean_4/theorem_4_1|theorem_4_1]]: Xiang's Lean development states relative independence of the infinite
free-set assertion at $\aleph_\omega$, assuming a model of ZFC with a
measurable cardinal.

***

Chucheng Xiang, *A Unified First-Order ZFC, Constructibility, and Forcing
Framework in Lean 4: Three Formalized Independence Results from Erdős's
Combinatorial Set Theory*,
[Hexagon 2612.00709v1](https://hexagonmath.org/2612.00709v1),
[aiXiv 2612.02563](https://aixiv.online/abs/2612.02563) and
[Zenodo 24947274](https://zenodo.org/records/24947274), 7 December 2026.
The Lean source read is
[zfc-forcing-lean v1.0.0](https://github.com/xccElephant/zfc-forcing-lean/releases/tag/v1.0.0).

[[set_theory/xiang_2026_unified_first_order_zfc_constructibility_forcing_framework_lean_4/theorem_4_1|Theorem 4.1]]
reports relative independence for
[[../wiki/problems/set_theory/E0623/_index|Problem 623]].
Section 4 builds a model of the negative answer using constructibility
and one of the positive answer using forcing over a model with a
measurable cardinal. The
[prize submission](https://github.com/TheJustinSunPrize/awards/pull/5700)
of 5 December 2026 credits Koepke and Lee for the mathematics. Xiang
claims the formalization and acknowledges AI assistance in the README.

**License.** On 20 December 2026 the two preprint records listed CC BY 4.0.
The repository's LICENSE and the Zenodo record specify Apache-2.0 for the
development. No file of this source is held.

**Read status.** Claims checked on 20 December 2026 for Theorem 4.1 in
[the Hexagon PDF](https://hexagonmath.org/pdf/2612.00709v1)
and the corresponding Lean declarations. The account of the proof in §4
was read for its structure. No Lean build or replay was made here.
