---
name: ramsey_theory/neroli_2026_sum_free_sets_size_continuum/corollary_8_1
title: Corollary 8.1 on independence of the avoidance statement
desc: |
  If ZFC is consistent, neither universal sum-free avoidance on the
  reals nor its negation follows from ZFC.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T05:02:36Z
---

***

**Statement.**
[[ramsey_theory/neroli_2026_sum_free_sets_size_continuum/_index|Neroli]],
Corollary 8.1 (p. 20). Let $\Phi$ assert that for every
$S\subseteq\mathbb R$ with $S\cap(S+S)=\varnothing$ there exists
$A\subseteq\mathbb R$ of size $\mathfrak c$ such that
$(A\cup(A+A))\cap S=\varnothing$, allowing repeated summands.
If ZFC is consistent, so are $\mathrm{ZFC}+\Phi$ and
$\mathrm{ZFC}+\neg\Phi$. In particular ZFC then proves neither
$\Phi$ nor its negation.

**Proof pointer.** The paper takes the positive instance in the
constructible universe. The consistency of the generalized continuum
hypothesis relative to ZFC suffices, since it gives the regular
continuum $\aleph_1$ and hence $\Phi$ by
[[ramsey_theory/neroli_2026_sum_free_sets_size_continuum/theorem_7_3|Theorem 7.3]].
In the opposite direction,
[[ramsey_theory/neroli_2026_sum_free_sets_size_continuum/theorem_6_1|Theorem 6.1]]
gives a symmetric counterexample in a forcing extension with
$\mathfrak c=\aleph_{\omega_1}$. For each finite list of required
axioms, the construction needs only finitely many ground axioms and
instances of the forcing theorem. Reflection and collapse give a
suitable countable model internally for this fragment. Compactness
then gives the consistency conclusion without assuming a countable
transitive model of full ZFC.

**Read status.** Proof verified for both directions in the independent
[[../wiki/problems/ramsey_theory/E0949/claims/evidence/verify/whole_claim/report|review]]
and [[../wiki/problems/ramsey_theory/E0949/claims/evidence/verify/whole_claim/grade|grade]].
The
[[../wiki/problems/ramsey_theory/E0949/claims/evidence/verify/whole_claim/_index|premise record]]
gives the reading depth for Itay Neeman's Spring 2011 forcing notes.
The consistency implication after Lemma 2.29 on p. 16 was checked
at statement depth. The review checks the adaptation of the
finite-fragment argument in §2.1, relying on reflection and collapse
as standard facts.

## Bears on

- [[../wiki/problems/ramsey_theory/E0949/_index|Problem 949]]
  for independence assuming consistency of ZFC.
