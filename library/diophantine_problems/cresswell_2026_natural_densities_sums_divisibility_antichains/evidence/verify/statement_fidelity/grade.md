---
name: diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/evidence/verify/statement_fidelity/grade
title: "Problem 1110 — Grade of the statement review"
desc: |
  Grade for Problem 1110. The review covers the density classification alone.
  It leaves the coprimality question separate.
created: 2026-12-22T01:01:36Z
updated: 2026-12-22T01:01:36Z
---

# Problem 1110 — Grade of the statement review

***

**PASS.** The **refutation-failed** verdict for the density theorem in
`1110/report.md` is supported. `ErdosLewin.densities` covers the full
result page and the density part of the claim and problem. The report
correctly rejects full coverage. The other assertions remain unassessed
by this theorem.

## Subject and independence

Graded 2026-12-22 UTC. The subject is the 2026-12-22 00:48 UTC extraction
in `1110/subject.md` (problem Statement, Claim and result Statement) and
`1110/Challenge.lean` (registry `PALOMAR-2026-12-15-000016-v1`, declaration
above, including its local definitions).

The independent statement reviewer (GPT-6) records a fresh context,
separation from authorship and no prior judgments or outside input. The
independent grader (GPT-6) worked in a separate fresh context and took
no part in authorship or review. The allowed and actual reading was
`verification.md`, `subject.md` and `Challenge.lean` in each of `145/`,
`1110/` and `1173/` for the reviewer and those same files plus each
corresponding `report.md` for the grader. No excluded material was
reported or encountered. The other problems supply no premises.

## Independent checks

For each coprime pair of naturals at least two, equality of the bases is
impossible. Swapping them exchanges the roles of the exponents, preserving
the product set. Minimum and maximum therefore account for the ordered
problem convention. The extra pair \(\{2,3\}\) is explicitly in the claim.
No primality restriction excludes 4 or 9.

The finite subset contains values with nonnegative integer exponents,
including 1. The antichain condition tests distinct members in both
orders, excluding, for example, a sum using both \(p\) and \(pq\).
One can occur only alone. An empty sum cannot enter \([1,N]\).
At bases 2 and 3, the two valid sums \(8+3=9+2=11\) still result in
one count because the predicate is existential. For positive \(N\)
the two filtered intervals partition exactly \(N\) numbers. Both
denominators are real after coercion and the zero index has no effect
on the limits.

The complement densities computed from the branches are zero for
\(\{2,3\},\{2,5\},\{3,5\}\), then \(1/2,1/4,2/3\) for
\(\{2,7\},\{2,9\},\{3,4\}\) respectively, and one otherwise. These
match the claim. Each limit is for a fixed pair over all positive
integers, with no restriction to integers coprime to the bases.

## Test of the missing conclusions

A complement of density one meets every fixed progression infinitely
often. At each finite stage one can choose a new member greater than
all previous ones and congruent to 1 modulo \(pqD\) times their product.
This gives the required coprimality for that row. Likewise a represented
set of density one gives the claimed progression property. But its
complement could be empty on density information alone, leaving even
infinitude unsettled for \(\{2,5\}\) and \(\{3,5\}\).

For the intermediate rows, the multiples of 2, the multiples of 4, and
the union of multiples of 2 and 3 have the respective complement densities.
In the last example at most two members greater than one can be pairwise
coprime. Even the congruence conclusion can fail for sets with the right
counts. A complement consisting of all numbers congruent to 1 modulo 4
has density \(1/4\), yet the represented side misses the entire class
of 5 modulo 4. These examples test only what the limits imply for sets
in general. They make no assertion about the actual product sums.

Thus the two limits alone fall short of an infinite pairwise coprime
family for every required pair. They also omit the claim's quantifiers
over positive \(D\), members \(n>1\) coprime to \(pqD\), positive moduli
and arbitrarily large congruent representatives.

## Scope of the grade

The report supplies the relevant attacks and distinguishes missing scope
from falsity. The comparison uses standard meanings of Lean and Mathlib
notation and elementary counting. No computation or external result is
required. The result page's attribution to a solution file was outside
the comparison. This grade certifies no proof, replay, build or tier.
