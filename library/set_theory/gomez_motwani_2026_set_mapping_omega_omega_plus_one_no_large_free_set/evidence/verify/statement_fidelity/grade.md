---
name: set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/evidence/verify/statement_fidelity/grade
title: "Problem 1173 — Grade of the statement review"
desc: |
  Grade for Problem 1173. Full GCH is a hypothesis of the formalized answer.
  This check does not reduce the hypothesis to a single instance.
created: 2026-12-22T00:57:28Z
updated: 2026-12-22T00:57:28Z
---

# Problem 1173 — Grade of the statement review

***

**PASS.** The **refutation-failed** verdict in `1173/report.md` is
supported for the full negative answer under the generalized continuum
hypothesis (GCH). The report correctly limits coverage of the claim and
result page. Their ordered conclusion follows under GCH, but the target
requires a stronger hypothesis than either page states.

## Subject and independence

Graded 2026-12-22 UTC. The 2026-12-22 00:48 UTC extraction comprises the
problem Statement, Claim and result Statement in `1173/subject.md` and
the challenge in `1173/Challenge.lean` (registry
`PALOMAR-2026-12-05-000026-v1`). The comparison covers `Cardinal.GCH`,
`Erdos1173.IsSetMapping`, `Erdos1173.IsFreeSet` and
`Erdos1173.under_GCH`.

The independent statement reviewer (GPT-6) records a fresh context,
separation from authorship and no prior judgments or outside input. The
independent grader (GPT-6) worked in a separate fresh context and took
no part in authorship or review. The allowed and actual reading was
`verification.md`, `subject.md` and `Challenge.lean` in each of `145/`,
`1110/` and `1173/` for the reviewer and those same files plus each
corresponding `report.md` for the grader. No excluded material was
reported or encountered. The other problems supply no premises.

## Independent checks

Put \(\kappa=\aleph_\omega\) and \(\lambda=\kappa^+\). The domain
realizes the initial ordinal of size \(\lambda\). An arbitrary subset
as a function value, together with the pointwise bound \(\le\kappa\),
gives precisely the required range. Only intersections of images at
distinct arguments are bounded strictly below \(\kappa\). The map
avoids each argument. This agrees with the result page and suffices
even if the problem permits loops.

Classically, negating the universal implication gives a single admissible
map with no free subset of size \(\lambda\). An inadmissible map makes
the implication true and cannot witness the negation. For every candidate
of that size there must be two distinct members, one in the image of the
other. This negates the problem's assertion with the right quantifier
order.

### Does the order of the pair matter?

An edge from a smaller point to a larger point alone violates freeness
on that pair and need not give a downward edge there. The report's
passage to a large subset is essential. Suppose some \(Y\) of size
\(\lambda\) has no downward edge. Choose successive points of \(Y\)
above all earlier ones and outside every earlier image. At any stage
\(\xi<\lambda\), at most \(\kappa\) earlier points have been chosen.
Each of their closed initial segments and images has size at most
\(\kappa\). Together they exclude at most
\(2\cdot\kappa\cdot\kappa=\kappa<\lambda\) points. This argument
needs no regularity of \(\kappa\). The recursion therefore produces
\(\lambda\) distinct points with no forward edges by construction and
no backward edges by hypothesis. This contradicts the conclusion for
the same map. Conversely a downward edge in every large subset prevents
any such subset from being free.

### Can the stated assumption be reduced?

The universal equality in `Cardinal.GCH` specializes at the ordinal
\(\omega\) to \(2^\kappa=\lambda\). The target requires the entire
universal equality, including its instance at zero. The single equality
in the claim and result page provides no such universal argument in
the frozen statements. The order argument only transfers the conclusion.
The report correctly identifies the difference without claiming an
independence result or a disproof of the weaker-hypothesis theorem.

## Scope of the grade

The report addresses the relevant conventions, attacks and source limits.
This comparison uses classical logic, the standard ordinal and cardinal
interpretations, transfinite recursion and infinite cardinal multiplication.
It relies on no other claim, computation or manuscript proof. No proof,
replay, build, provenance of definitions or tier is certified.
