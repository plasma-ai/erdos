---
name: problems/analysis/E1117/claims/2026_07_10_pardo_simon_sixsmith
title: "Pardo-Simón and Sixsmith's construction for the upper limit"
desc: |
  Pardo-Simón and Sixsmith's construction, with the restricted approximation
  proved in the review, gives one entire function with unbounded exact counts
  along escaping radii.
authors:
- Leticia Pardo-Simón
- David J. Sixsmith
status: accepted
claim: proved
scope: partial
settles: [limsup]
evidence:
- reviewed
published: 2026-07-10
submitted: null
links:
- url: https://arxiv.org/abs/2607.09462v1
  kind: preprint
  date: 2026-07-10
created: 2026-12-22T04:37:16Z
updated: 2026-12-22T04:37:16Z
---

***

**Claim.** There exists a nonzero nonmonomial entire function $f$
and a sequence $r_n\to\infty$ such that $\nu_f(r_n)\ge2n+1$ for
every $n\ge1$. Here $\nu_f(r)$ counts distinct points of maximum
modulus on $|z|=r$. This follows from the §4 construction of
Leticia Pardo-Simón and David J. Sixsmith with the approximation
argument below.

**Covers.** The first question of
[[problems/analysis/E1117/_index|Problem 1117]] has answer yes.
The sequence gives no lower bound at all large radii. The
historical answer is credited to
[[problems/analysis/E1117/claims/1968_01_01_herzog_piranian|Herzog and Piranian]].
The historical proof was unavailable.

**Dating.** The first edition of
[*A finite-order answer to a problem of Erdős on maximum modulus points*](https://arxiv.org/abs/2607.09462v1)
is dated 10 July 2026. The claim date refers to the authors'
construction. The
[[../library/analysis/pardo_simon_sixsmith_2026_finite_order_answer_erdos_maximum_modulus_points/_index|source card]]
identifies the version and the stronger printed conclusion.

**Depends on.** The argument uses the construction for
[[../library/analysis/pardo_simon_sixsmith_2026_finite_order_answer_erdos_maximum_modulus_points/theorem_1_1|Theorem 1.1]]
with a restriction of
[[../library/analysis/pardo_simon_sixsmith_2026_finite_order_answer_erdos_maximum_modulus_points/theorem_2_2|Theorem 2.2]].
The external inputs include Rempe-Gillen's Cauchy integral
estimates, strip distortion from Pardo-Simón and Sixsmith's
earlier paper, the kernel theorem with fixed interior
normalization and Brouwer's fixed point theorem. No native
claim or result on the lower limit is a premise.

**Correction.** The universal error estimate (2.3) fails for
general normalized models. A pair of long side passages opening
only to the left keeps the model function bounded away from
zero near a distant boundary, contradicting the two error
estimates there. In §4 the chambers open to the right and have
bounded length. Plasma AI's mathematical reviewer supplied the
uniform estimate on this family and proved continuity of the
chosen entire approximants for the gate parameters. The proof
uses the same construction and simultaneous equalities of
maxima as the authors. It gives one function with exact maxima
on a central passage and $n$ reflected pairs of chambers.

**Acceptance.** Plasma AI accepted this written argument on
22 December 2026 UTC. The independent mathematical reviewer
(GPT-6) returned **refutation-failed** for the first answer with
the specialization and **refuted-as-stated** for the unrestricted
estimate in the
[[problems/analysis/E1117/claims/evidence/verify/whole_claim/report|first part of the report]].
A separate mathematical grader (GPT-6) gave the
[[problems/analysis/E1117/claims/evidence/verify/whole_claim/grade|first grade]]
**PASS**, including both the counterexample and the repair.
Both worked in fresh contexts. The verdict covers existence,
nonmonomiality and the unbounded upper limit. It does not certify
finite order, class membership, interpolation or the general
theorem as printed.
