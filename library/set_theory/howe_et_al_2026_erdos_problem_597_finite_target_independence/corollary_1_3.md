---
name: set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/corollary_1_3
title: Corollary 1.3 on independence for finite targets
desc: |
  Assuming consistency of ZFC, the universal finite assertion and the
  assertion for a single fixed finite graph are each independent of ZFC.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T05:02:36Z
---

***

**Source.**
[[set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/_index|Howe, Huffman, Kohlmeyer and Kruer]],
Corollary 1.3, proof in §7.

**Statement.** Assuming ZFC is consistent, each of the following
assertions is independent of ZFC.

- $\omega_1^2\to(\omega_1\omega,H)^2$ for every finite $K_4$-free $H$,
  the second assertion in
  [[../wiki/problems/set_theory/E0597/_index|Problem 597]].
- The same relation holds for the particular $H_0$ of
  [[set_theory/howe_et_al_2026_erdos_problem_597_finite_target_independence/theorem_1_2|Theorem 1.2]].

**Proof.** Theorem 1.2 makes both assertions false under the continuum
hypothesis (CH) and true under Martin's axiom for $\aleph_1$ dense sets.
The same finite graph $H_0$ works in both arguments. The manuscript
invokes the relative consistency results of Gödel and of Solovay and
Tennenbaum. Consistency of the CH extension rules out a ZFC proof of
either assertion. Consistency with Martin's axiom rules out a ZFC proof
of either negation. This reasoning needs no transitive model
from bare consistency. It establishes no such conclusion for every
individual finite target.

**External premises.** In Itay Neeman's
[Forcing, Math 223S, Spring 2011](https://www.math.ucla.edu/~ineeman/223s.1.11s/223s-spring11-lecture-notes-6-5.pdf)
the passage after Lemma 2.29 on printed p. 16 states that consistency of
ZFC implies consistency with the generalized continuum hypothesis, hence
with CH. The lemma itself concerns another value of the continuum.
Corollary 4.24 on p. 29 gives consistency of ZFC with Martin's axiom
and continuum $\aleph_2$ from the same assumption. Its proof explicitly
gives $\mathrm{MA}(\omega_1)$. The passage invoking Lemma 4.15 gives the
unrestricted version of §4.3, p. 26. The size of the continuum alone
does not supply that axiom.

**Formalization.** In the Lean development,
`formal/object_language/Erdos597Object/Solution.lean` states in
`finite_clause_independent` that neither `finiteAssertion` nor its
negation is derivable from Flypitch's ZFC. This concerns the universal
finite assertion only.

**Read status.** Proof verified for both deductions in §7 by the
[[../wiki/problems/set_theory/E0597/claims/evidence/verify/whole_claim/report|review]]
of 22 December 2026. The relative consistency statements and local
proof passages were checked in Neeman's notes. The underlying proofs
were not reconstructed. The Lean endpoint was read on 20 December 2026
without auditing its interpretation or the model constructions.
