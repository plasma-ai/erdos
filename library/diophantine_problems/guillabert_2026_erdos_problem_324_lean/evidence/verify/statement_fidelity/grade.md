---
name: diophantine_problems/guillabert_2026_erdos_problem_324_lean/evidence/verify/statement_fidelity/grade
title: "Problem 324 — Grade of the statement review"
desc: |
  Grade for Problem 324. This certifies the existence statement, without
  specifying the odd-power construction.
created: 2026-12-22T01:04:28Z
updated: 2026-12-22T01:04:28Z
---

# Problem 324 — Grade of the statement review

***

**PASS** — Both scoped findings in `report.md` are supported.
**Refutation-failed** applies to the full existence question and the result
statement. **Refuted-as-stated** applies solely to the assertion that the
type specifies the odd-power construction in the claim. The truth of that
construction remains unassessed.

## Subject and independence

Graded 2026-12-22 00:52:25 UTC. The statement was frozen on 2026-12-22 at
00:48 UTC and the report dates its examination to 00:49 UTC. The independent
mathematical reviewer (GPT-6) records a fresh context, no part in authorship,
the unchanged inputs and no excluded exposure. The independent mathematical
grader (GPT-6) worked in a separate fresh context and had no part in the
subject or the report.

The allowed and actual reading for grading comprised `verification.md`,
`subject.md`, `Challenge.lean` and `report.md` for each of Problems 212, 324
and 885. The reviewer records only the first three for each. This judgment
compares `Erdos324.erdos_324` in `Challenge.lean` with the problem, claim
and result extracts in `subject.md` and grades `report.md`. No other report
supplies a premise. No proof, replay result, prior grade, outside search or
author discussion entered the assessment.

## Independent checks

One polynomial in $\mathbb Z[X]$ must work for every pair of pairs. For
$a<b$ and $c<d$ in the naturals, equality of the two integer sums forces
$(a,b)=(c,d)$ by `InjOn`. Conversely, distinct sums for distinct increasing
pairs imply this injectivity. The casts include zero and preserve inputs.
There is no hypothesis, cutoff or restriction on the coefficient signs.

Both comparisons may use a common index. For $f=X(X-1)$, the pairs $(0,2)$
and $(1,2)$ give $2$ in each case. This collision counts. Reversing a pair
or comparing with a diagonal pair cannot cause failure. The reported
$X^2$ collision at $(0,5)$ and $(3,4)$ also checks out, with both sums $25$.

The report's wording about weakening the test by removing zero or demanding
disjoint pairs applies to the checks on a fixed polynomial. At the level of
existence, a witness on positive inputs gives one on nonnegative inputs by
substituting $X+1$ for $X$. Even a witness tested only on disjoint pairs
must be nonconstant, hence strictly monotone on a sufficiently late tail
by the leading term of $f(X+1)-f(X)$. On that tail, equality for overlapping
pairs forces equality of the remaining entries by cancellation. Translating
to the tail recovers the full domain. This qualification leaves the
verdict intact because the actual type directly tests all required pairs.

## Construction and limits

The type contains no condition on the form of the existential witness. In
particular, shifting a witness by $2-f(0)$ preserves every equality of pair
sums and changes its constant term to $2$. Every proposed $(X+1)^n$ has
constant term $1$. This checks the report's distinction between an arbitrary
witness and the proposed family. The argument gives no disproof of a suitable
odd power and establishes no eventual result over odd exponents. A single
suitable odd power would suffice for the stated problem.

The report meets the statement-review requirements of `verification.md`.
The comparison uses elementary algebra and the standard meanings of the
imported operations. No external theorem, computation or proof is relied
upon. This grade addresses neither the proof's choice of witness nor
agreement with a solution module. It confers no tier.
