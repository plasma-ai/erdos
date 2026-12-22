---
name: analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/evidence/verify/statement_fidelity/grade
title: "Problem 517 statement fidelity grade"
desc: |
  Grade for Problem 517. The review covers the full affirmative answer when
  the powers enumerate the nonzero Taylor coefficients. It excludes lists with
  canceling repeated powers.
created: 2026-12-22T03:40:25Z
updated: 2026-12-22T03:40:25Z
---

# Problem 517 statement fidelity grade

***

**PASS** for the focused review of `Bounty.target`. The target gives the
full affirmative answer when the powers enumerate the nonzero Taylor
coefficients. The problem sentence alone leaves that convention implicit.

## Record and independence

Graded 2026-12-22 03:33:47 UTC. The report is
`library/analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/evidence/verify/statement_fidelity/report.md`,
examined by the independent statement reviewer (GPT-6) at 03:31:30 UTC
on the subject frozen at 03:30:50 UTC that day.

I am the independent grader (GPT-6), in a fresh context, distinct from
the authors of the subject and challenge and from the reviewer. I had
no part in their work. I read the report, the supplied review rules,
the frozen problem, claim, result and metadata excerpts, and the
challenge and selector. The license was allowed and unused. The reviewer
records the same subject boundaries, fresh context and exclusions.
Both assignments allowed two problems. No mathematical premise or
verdict from the other problem enters this grade. I find no evidence
of an independence breach.

## Reasons and scope

The selector names only `Bounty.target`. The report accounts for the
affirmative biconditional, all binders, nonvanishing at every index,
summation everywhere and infinitely many distinct points in each fiber.
It checks both clauses of `HasFabryGaps`. The zero denominator affects
one term only, and the index shift changes the tail ratios by a factor
tending to one. The comparison with the metadata correctly stops at the
named predicate since only the challenge supplies its body.

The convergence attack resolves a real difference in formulation.
Bounded terms at twice a disk's radius give a summable geometric bound
on that disk since the degree at index $j$ is at least $j$. This
justifies unordered summation and entirety. Initial segments recover
the ordinary series. The counting argument also covers distinct powers
listed out of order.

The cancellation example separates the other reading precisely.
Both indices in each pair have degree divided by index tending to
infinity, yet absolute convergence permits the pairs to cancel, leaving
the identity function. Thus the claim and `target.md` agree in full with
the challenge, but no affirmative answer extends to arbitrary repeated
powers. The report states this limit explicitly. No gap remains in the
focused comparison under the stated convention and ordinary Mathlib
meanings.

This grade satisfies the statement review requirement for that reading
only. Formalized acceptance also requires the separate rebuild and
replay evidence for this target and its definitions. I did not inspect
a proof, check a replay or assign a tier.
