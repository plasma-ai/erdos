---
name: distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/evidence/verify/statement_fidelity/report
title: "Problem 212 — statement fidelity"
desc: |
  Review for Problem 212. The result rules out a dense rational distance set
  in the plane.
created: 2026-12-22T01:02:49Z
updated: 2026-12-22T01:02:49Z
---

# Problem 212 — statement fidelity

***

**Verdict — refutation-failed.** The type of `Erdos212.not_erdos_212` gives the
full negative answer. It agrees with both the result statement and the claim
under the Euclidean distance convention.

## Subject and independence

An independent mathematical reviewer (GPT-6) examined the statement on
2026-12-22 at 00:49 UTC. The subject was frozen at 00:48 UTC. The formal input
was `Challenge.lean` in the held archive of `max-otc/crx-erdos-212`, registry
`PALOMAR-2026-12-19-000062-v1`, revision
`730fd86d540a676e68fb07e9af8e95a85a53518d`. The comparison used the following
extracts in `subject.md`.

- Statement of `wiki/problems/distance_problems/E0212/_index.md`
- Claim of `wiki/problems/distance_problems/E0212/claims/2026_12_13_guillabert.md`
- Statement of `library/distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/not_erdos_212.md`

The reviewer had no role in writing the subject and worked in a fresh context
isolated from its authors. The allowed and actual reading comprised only the
frozen `subject.md`, `Challenge.lean` and `verification.md` for Problems 212,
324 and 885. Only the Problem 212 inputs bear on this finding. The files were
read as supplied, without changes. No outside search, proof, replay outcome,
prior judgment or author discussion entered the review.

## Restatement

The theorem has no hypotheses. It says that no set of complex numbers
satisfies both conditions below.

1. Every open ball of positive radius about every complex number meets the set.
2. For every two distinct members $z,w$ there exists $q\in\mathbb Q$ with
   $\operatorname{dist}(z,w)=(q:\mathbb R)$.

Here `Dense` means closure equal to the ambient space, equivalently the ball
condition. `Set.Pairwise` restricts both variables to the set and excludes
equality. Real-valued `dist` fixes the codomain of `Rat.cast` in `Set.range`.
The rational witness may depend on the pair. No coordinates need be rational.

## Weakest steps and strongest attack

The most serious possible mismatch is the metric. The maximum coordinate
distance induces the usual topology on the plane, but gives rational distances
on the dense set $\mathbb Q^2$. Thus agreement about open sets alone would
leave a real defect. In particular, the displacement $(1,1)$ has maximum
coordinate distance $1$ and Euclidean length $\sqrt 2$.

For the standard complex metric, the bijection $T(x,y)=x+iy$ has inverse
given by the real and imaginary parts and satisfies

$$
\operatorname{dist}(T(x,y),T(u,v))=|T(x,y)-T(u,v)|
=\sqrt{(x-u)^2+(y-v)^2}.
$$

This carries each Euclidean ball onto the corresponding complex ball of the
same radius. Images and inverse images therefore preserve density, distinctness
and every distance value. A witness in either formulation would give a witness
in the other, so the negations agree as well.

A second possible weakening would test the square of the distance. The same
displacement would pass that test. Membership in the displayed range applies
directly to the distance. Allowing negative rational inputs to the cast adds
no distances because the distance is nonnegative. Including identical points
in the prose would add only $0$, which is rational.

## Scope and dependency checks

- **Quantifiers and exceptions.** All subsets are eligible. Empty sets and
  singletons pass the pairwise condition vacuously but fail density. There is
  no exceptional set of pairs or restriction to countable sets.
- **Conventions and consequences.** The isometry supplies both directions.
  Density concerns the whole plane. Density in a line or rationality for
  almost all pairs would fail this comparison.
- **Premises and circularity.** Only standard meanings of the imported
  mathematical primitives and the displayed elementary identity are used.
  No local claim, solution theorem or source proof supplies a premise.
- **Other checks.** No induction, statistical inference, uniform estimate,
  extremum, numerical computation or rerun claim is involved. The example
  distinguishes two metrics and supplies no evidence for nonexistence.

The conclusion concerns the mathematical type alone. The challenge contains
a proof placeholder. Proof validity, agreement with a solution module and
the attribution to a separate conjecture file are outside this finding.
