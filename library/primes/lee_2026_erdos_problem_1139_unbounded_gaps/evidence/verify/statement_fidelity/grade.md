---
name: primes/lee_2026_erdos_problem_1139_unbounded_gaps/evidence/verify/statement_fidelity/grade
title: "Problem 1139 — Grade of the statement fidelity review"
desc: |
  Grade for Problem 1139. The proof gives the unconditional infinite upper
  limit with prime factors counted with multiplicity.
created: 2026-12-22T02:48:27Z
updated: 2026-12-22T02:48:27Z
---

# Problem 1139 — Grade of the statement fidelity review

***

**PASS** for [report.md](report.md). I uphold **refutation-failed** for
the full affirmative answer to Problem 1139. The type states exactly the
selected claim and the result page's conclusion, without hypotheses.

## Scope and independence

I graded the report on 2026-12-22 at 02:45 UTC against the subject frozen
at 02:38:58 UTC that day. The statement reviewer (GPT-6) records a fresh
context separate from authorship or prior use of the result, with no
exposure to excluded material. I was the independent grader (GPT-6),
distinct from the authors and reviewer. I had a fresh, isolated context
and no role in preparing the subject or review. My complete allowed and
actual reading consisted of the supplied `verification.md`, `subject.md`,
`Challenge.lean` and `report.md` for each of Problems 654, 1033 and 1139.
Only the Problem 1139 material bears on this judgment. I saw no excluded
communications or outside material.

I checked `Erdos1139Proof.erdos_1139` in the archive member
`palomar/erdos1139/Challenge.lean` (`PALOMAR-2026-11-24-000011-v1`),
supplied as `Challenge.lean`, against the following extracts.

- `wiki/problems/primes/E1139/_index.md`, lines 24–29 and 31–33.
- `wiki/problems/primes/E1139/claims/2026_11_24_lee.md`, lines 33–38.
- `library/primes/lee_2026_erdos_problem_1139_unbounded_gaps/erdos_1139.md`,
  lines 14–25.

## Checks

The local definition fixes the enumeration. The positivity condition
excludes zero. Counting with multiplicity admits $1$ and $9$ but omits
$8$ and $12$. For example, the consecutive terms after $7$ begin with
$9$, so interpreting omega as a count of distinct prime divisors would
change the gaps. Every prime qualifies. A prime divisor of one plus the
product of any finite list of primes is outside that list. Thus the
predicate has infinitely many hits independently of the gap claim, and
`Nat.nth` has a genuine term at every index.

Let $v$ denote that zero-based enumeration and $u$ the one-based sequence
of the question. For $k\ge1$, the term of rank $j=k+1$ is $v(k)$, and
its successor is $v(k+1)$. The real subtraction therefore gives the
required consecutive gap, with denominator $\log j$ exactly. This
change of index takes tails to tails in both directions.

The report tests a real risk at $k=0$. A sequence with a single infinite
initial value and all later terms zero has supremum $+\infty$ but limit
superior zero. The target uses the limit superior along `atTop` in the
extended reals. The initial quotient cannot affect it. On $k\ge1$ the
denominator is finite and positive, so each quotient agrees with the
ordinary real ratio. The infimum of tail suprema equals $+\infty$ exactly
when every tail has supremum $+\infty$. This means that for every finite
$B$ and cutoff $K$ some $k\ge\max(K,1)$ has gap greater than
$B\log(k+1)$. There is no requirement that every later gap qualify.

The report supplies the relevant checklist, attacks and limits. This
comparison assumes the usual semantics of the imported enumeration,
arithmetic function, logarithm, extended reals and filters. It relies on
no gap theorem or computation. I did not inspect the proof file cited
by the result page, check elaboration or verify a replay. This grade
concerns statement fidelity only and confers no tier.
