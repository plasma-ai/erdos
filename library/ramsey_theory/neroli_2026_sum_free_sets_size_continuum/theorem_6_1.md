---
name: ramsey_theory/neroli_2026_sum_free_sets_size_continuum/theorem_6_1
title: Theorem 6.1 on a symmetric sum-free counterexample
desc: |
  Relative to consistency of ZFC, a symmetric sum-free set with no
  avoiding set of size continuum can exist at
  $\mathfrak c=\aleph_{\omega_1}$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T05:02:36Z
---

***

**Statement.**
[[ramsey_theory/neroli_2026_sum_free_sets_size_continuum/_index|Neroli]],
Theorem 6.1 (p. 18) and Definition 1.1 (p. 1). If ZFC is consistent,
so is ZFC with $\mathfrak c=\aleph_{\omega_1}$
and a set $S=-S\subseteq\mathbb R$ disjoint from $S+S$ such that every
$A\subseteq\mathbb R$ of size $\mathfrak c$ satisfies
$(A\cup(A+A))\cap S\ne\varnothing$. Both sumsets include doubles.

**Proof pointer.** The construction starts from the generalized
continuum hypothesis. After the
[[ramsey_theory/neroli_2026_sum_free_sets_size_continuum/theorem_2_2|preparatory forcing of Theorem 2.2]],
§§4–5 define a forcing on finite supports of the rational vector
space $\mathbb Q^{(\kappa)}$, $\kappa=\aleph_{\omega_1}$. Lemma 4.5
gives the countable chain condition. Lemma 5.1 verifies that the
extension adding a sum still passes the admissibility tests under
every finite sequence of the two copying operations.

Section 6, pp. 16–18, considers arbitrary names for avoiding sets
of size $\kappa$. It thins groups of conditions at regular sizes
cofinal in $\kappa$. Either two conditions within a group or two
from different groups have a common extension placing the sum of
two chosen vectors in the generic set, contradicting avoidance.
Property (D1) forces the continuum to be at least $\kappa$ already
in the prepared model. Counting names using $\kappa^\omega=\kappa$
gives the matching upper bound after the final forcing. A bijection
of rational bases gives a linear isomorphism onto the reals,
preserving symmetry, cardinality and both sum conditions.

**Read status.** Proof verified for this relative consistency
direction, including the finite copying argument, selection at a
singular cardinal, calculation of the continuum and transfer to
the reals. The
[[../wiki/problems/ramsey_theory/E0949/claims/evidence/verify/whole_claim/_index|review and grade]]
record the external set theory inputs. The proof uses consistency
of the generalized continuum hypothesis relative to ZFC at statement
depth. It produces one model and makes no assertion that singularity
alone suffices.

## Bears on

- [[../wiki/problems/ramsey_theory/E0949/_index|Problem 949]]
  for consistency of a negative answer.
