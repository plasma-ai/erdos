---
name: integer_sequences/liu_2026_jsp_000737_lean/evidence/verify/statement_fidelity/grade
title: "Problem 873 statement fidelity grade"
desc: |
  Grade for Problem 873. Both answers concern strictly increasing sequences of
  positive integers and positive real cutoffs. The uniform block length
  depends only on the positive exponent. The other length may also depend on
  the sequence. Although the length has natural-number type, a block of length
  zero has least common multiple one and gives infinitely many qualifying
  starts at cutoff two. Neither target concerns Problems 886 or 887.
created: 2026-12-22T03:33:28Z
updated: 2026-12-22T03:33:28Z
---

# Problem 873 statement fidelity grade

***

**PASS** for the focused review of both selected statements, with the
positive domains in the claim and result page.

An independent grader (GPT-6) examined the statement reviewer's (GPT-6)
`evidence/verify/statement_fidelity/report.md` of 2026-12-22 03:14–03:15 UTC
on 2026-12-22 at 03:17 UTC. Paths here are relative to
`library/integer_sequences/liu_2026_jsp_000737_lean/`. I checked
`evidence/assets/comparator/Challenge.lean` (25–48),
`evidence/assets/comparator/comparator.json`, `../../number_theory/liu_2026_number_theory_notes/erdos_873.md` (22–27)
and the problem and claim excerpts identified in the report, frozen
2026-12-22 at 03:12:16 UTC. I applied the focused contract in the
repository's `docs/verification.md`.

My grading context was fresh and separate from authorship, preparation of
the challenge and the review. Only the assigned material for this problem
informed the grade. The reviewer records a fresh context, the allowed and
actual reading, unchanged inputs and no excluded exposure. The record
supports independence. The arguments use only the given statements and
the stated standard Mathlib conventions.

## Findings

The report checks the index shift, the full range of consecutive offsets,
the natural least common multiple and both strict comparisons. Counting
starts preserves overlapping blocks with repeated least common multiples.
The example at $X=6$ and $6.5$ distinguishes these cases and tests a real
cutoff. For positive lengths, $i+1\le a(i)$ bounds every qualifying start
by $i+1<X$, so the extended cardinal gives a finite count. The comparison
with the real power involves no integer rounding.

- **`Erdos873.uniform` passes.** The witness follows the positive real
  exponent and precedes both the sequence and the positive real cutoff.
  The reviewer closes the apparent gap in the positive-length requirement.
  For length zero the empty least common multiple is one, so $X=2$ gives
  infinitely many qualifying starts even for $a(i)=i+1$. This contradicts
  the strict finite bound. The statement matches the uniform result and
  gives a full affirmative answer on the specified domains.
- **`Erdos873.erdos_873` passes.** The same length-zero test works for
  each given admissible sequence. The witness may now depend on that
  sequence but still must work for every positive real cutoff. This
  matches the specialization in the claim and fully answers the
  fixed-sequence question on those domains. It does not assert the
  stronger uniformity.

## Limits and permitted use

The problem excerpt does not specify whether zero is natural or the range
of $X$. The report supplies a decisive counterexample to including an
initial zero at $X=1$ and explains the obstruction at $X=0$. Use the
verdicts only for strictly increasing positive integer sequences and
real $X>0$. I found no unresolved defect within that scope. This grade
covers statement fidelity alone. It does not verify elaboration, the
solution, upstream agreement or replay, confer a tier or authorize
proof acceptance.
