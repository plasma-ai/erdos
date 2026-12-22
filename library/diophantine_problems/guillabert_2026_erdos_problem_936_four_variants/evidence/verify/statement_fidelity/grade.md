---
name: diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/evidence/verify/statement_fidelity/grade
title: "Problem 936 — Grade of the statement fidelity review"
desc: |
  Grade for Problem 936. The four statements have separate exceptional sets.
  Their finite union suffices.
created: 2026-12-22T02:39:24Z
updated: 2026-12-22T02:39:24Z
---

# Problem 936 — Grade of the statement fidelity review

***

**PASS** for [the report](report.md) and its **refutation-failed** verdict
on each of the four targets. Each declaration states the required eventual
failure of powerfulness for its own sequence. Together they give the full
affirmative answer, including the reading with a common threshold.

## Subject and independence

I examined the statements and report on 2026-12-22 at 02:29 UTC as an
independent mathematical grader (GPT-6). The subject was frozen on
2026-12-22 at 02:23 UTC, registry `PALOMAR-2026-12-15-000038-v1`,
archive member `Challenge.lean`. I compared the problem Statement, Claim
and `erdos_936` result section with the definitions and four target types.

I worked in a fresh, isolated context distinct from the authors and the
independent statement reviewer (GPT-6). I had no role in producing the
subject or report. The allowed and actual read set was `verification.md`,
`subject.md`, `Challenge.lean` and `report.md` for each of Problems 725,
935 and 936. Only the Problem 936 material supplies evidence for this grade.
The reviewer records a separate fresh context, the same three subjects
and review rules, and no reports, proofs, advocacy or outside material.
I found no indication of excluded input or reliance on another verdict.

## Checks

In `Erdos936.erdos_936.variants` the four suffixes have the following
arguments to `Erdos936.EventuallyNotPowerful`. Evaluating all four at one
index tests the placement of the factorial, exponent and signs.

| Declaration | Lines | Sequence | Value at $n=5$ |
| --- | --- | --- | --- |
| `two_pow_add_one` | 44–45 | $2^n+1$ | $33=3\cdot11$ |
| `two_pow_sub_one` | 49–50 | $2^n-1$ | $31$ |
| `factorial_add_one` | 54–55 | $n!+1$ | $121=11^2$ |
| `factorial_sub_one` | 59–60 | $n!-1$ | $119=7\cdot17$ |

Both bases of the subtractions are at least one for every natural index,
so natural subtraction is exact. All four terms exceed one for $n\ge3$.
This removes the zero and unit cases without any assumption about prime
factors of zero. At $n=5$ the third row is powerful. At $n=3$ the first
row is powerful. These examples rule out an all-indices conclusion and
illustrate why one good sign at each index would be insufficient.

For positive $m$, `Nat.Full` (line 23) ranges over the prime divisors of
$m$, and `Nat.Powerful` (line 30) fixes the exponent at two. Its negation
therefore means some prime divides $m$ exactly once. It allows other
primes to occur repeatedly, as in $18=2\cdot3^2$. The report correctly
places the witness inside the tail predicate at line 41. For each row
there exists $N$ such that every $n\ge N$ admits such a prime. A single
prime for a whole factorial tail would be impossible, since for $n\ge p$
both $n!+1$ and $n!-1$ are nonzero modulo $p$.

The quantified object is the index. The powerful indices lie below $N$,
and any finite set of such indices is avoided beyond its maximum, with
threshold zero available for the empty set. Repeated values cannot defeat
either direction. Taking the maximum of the four thresholds gives a tail
on which all rows have witnesses. Equivalently, the union of the four
exceptional sets is finite. No common witness or numerical cutoff follows.

## Basis and limits

The report meets the statement review requirements. Its prime-witness
attack detects a genuine quantifier change, and its finite-set argument
establishes the precise extent of the conclusion. Only elementary
divisibility and the standard meanings of prime factors and eventuality
are used. No computational certificate or external theorem is required.
I did not examine imported modules, build inputs, proof terms or replay
evidence. I did not check the attribution to version 2 of `Solution.lean`
or the provenance of the copied declarations. This grade concerns the
supplied statements only and confers no tier.
