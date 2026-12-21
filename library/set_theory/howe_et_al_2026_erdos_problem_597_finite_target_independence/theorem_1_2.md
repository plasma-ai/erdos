---
name: set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/theorem_1_2
title: Theorem 1.2 on finite targets under CH and Martin's axiom
desc: |
  The authors claim failure at one fixed finite target under the continuum
  hypothesis and success at every finite target under Martin's axiom for
  aleph-one dense sets.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.**
[[set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/_index|Howe, Huffman, Kohlmeyer and Kruer]],
Theorem 1.2, Sections 4–7.

**Statement.** The authors claim there is a fixed finite $K_4$-free
graph $H_0$ such that the continuum hypothesis gives
$\omega_1^2\not\to(\omega_1\omega,H_0)^2$. Under
$\mathrm{MA}_{\aleph_1}$ they claim
$\omega_1^2\to(\omega_1\omega,H)^2$ for every finite graph $H$, even
without the clique restriction of
[[../wiki/problems/set_theory/E0597/_index|Problem 597]]. Blue copies
need only preserve edges.

**Proof pointer.** Sections 4–6 construct a sparse graph under the
continuum hypothesis with no red set of the required type in its
complement and an excluded ordered graph on six vertices. The ordering
property of Nešetřil and Rödl supplies $H_0$ forcing that ordered graph
in every ordering. Ordering a proposed copy by its rows would give the
obstruction, since consecutive vertices in the prescribed order are
adjacent and cannot occupy the same row.

Section 7 invokes
[[set_theory/baumgartner_1989_remarks_partition_ordinals/main_theorem|Baumgartner's partition theorem]]
on the initial segment of type $\omega_1\omega$. A blue clique of size
$|H|$ suffices. The Lean file `formal/single_file_conditional/Erdos597.lean`
instead supplies a proof from `MartinAxiomAlephOne` via weak independent
rows in `finite_partition_under_MA`.

**Read status.** Claims checked on 2026-12-20 against Theorem 1.2 in the
TeX source. The ordered obstruction, the end of §6, the positive argument
in §7 and the Lean statement under Martin's axiom were read. The proofs
were not verified.
