---
name: set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/corollary_1_3
title: Corollary 1.3 on independence for finite targets
desc: |
  The paper claims relative independence both for the universal finite
  assertion and for a single fixed finite graph.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.**
[[set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/_index|Howe, Huffman, Kohlmeyer and Kruer]],
Corollary 1.3, proof in §7.

**Statement.** Assuming ZFC is consistent, the authors claim that each
of the following assertions is independent of ZFC.

- $\omega_1^2\to(\omega_1\omega,H)^2$ for every finite $K_4$-free $H$,
  the second assertion in
  [[../wiki/problems/set_theory/E0597/_index|Problem 597]].
- The same relation holds for the particular $H_0$ of
  [[set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/theorem_1_2|Theorem 1.2]].

**Proof pointer.** Theorem 1.2 makes both statements false under the
continuum hypothesis and true under Martin's axiom for $\aleph_1$ dense
sets. The manuscript invokes the relative consistency results of Gödel
and of Solovay and Tennenbaum. In the Lean development,
`formal/object_language/Erdos597Object/Solution.lean` states in
`finite_clause_independent` that neither `finiteAssertion` nor its
negation is derivable from Flypitch's ZFC. This concerns the universal
finite assertion only.

**Read status.** Claims checked on 2026-12-20 against the TeX statement.
The argument in §7 and the Lean endpoint were read. The interpretation
of the first-order sentence and the model constructions were not audited.
