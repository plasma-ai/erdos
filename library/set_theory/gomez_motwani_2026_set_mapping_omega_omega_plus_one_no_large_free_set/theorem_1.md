---
name: set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/theorem_1
title: Theorem 1
desc: |
  Gomez and Motwani claim a map on $\omega_{\omega+1}$ whose values have
  small intersections but meet every subset of full size in a backwards
  pair.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T02:30:42Z
---

***

**Statement.** The
[[set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/_index|December manuscript]]
(p. 1) assumes $2^{\aleph_\omega}=\aleph_{\omega+1}$. It claims a mapping
$f:\omega_{\omega+1}\to[\omega_{\omega+1}]^{\le\aleph_\omega}$ avoiding
its argument with $|f(\alpha)\cap f(\beta)|<\aleph_\omega$ for distinct
$\alpha,\beta$. Each $Y$ of size $\aleph_{\omega+1}$ contains $x<\alpha$
with $x\in f(\alpha)$.

**Proof pointer.** Sections 2–3, pp. 1–2, use Shelah's diamond theorem
and König's theorem to assign guesses $A_\delta$ and distinct branches
$b_\alpha\in\aleph_\omega^\omega$. For each $\delta<\alpha$, choose a
point of $A_\delta$ whose branch matches a prescribed prefix of $b_\alpha$
if one exists. Few indices require short prefixes, so two distinct branches
give small intersections. For any $Y$ of full size the argument finds a
correct guess $A_\delta=Y\cap\delta$ and a later $\alpha\in Y$ whose every
prefix occurs among branches of that guess.

**Read status.** Claims checked on 20 December 2026 against p. 1, the Lean
definitions and final theorem. The proof was read for its construction.
The [[set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/under_gch|registered Lean theorem]]
assumes full GCH. The
[[set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/evidence/verify/statement_fidelity/grade|graded statement review]]
shows that the ordered pair follows under GCH. Theorem 1 under the single
equality remains unverified.

**Bears on.**

- [[../wiki/problems/set_theory/E1173/_index|Problem 1173]] under a weaker
  premise.
