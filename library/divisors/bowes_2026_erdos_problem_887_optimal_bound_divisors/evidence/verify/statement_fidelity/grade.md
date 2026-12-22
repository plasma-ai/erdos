---
name: divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/evidence/verify/statement_fidelity/grade
title: "Problem 887 — grade of the statement fidelity review"
desc: |
  Grade for Problem 887. The least-bound conclusion suffices for the question.
  The targets omit the full claim about nonsquare examples.
created: 2026-12-22T03:00:33Z
updated: 2026-12-22T03:00:33Z
---

# Problem 887 — grade of the statement fidelity review

***

**PASS** for the accompanying `report.md`. I accept **refutation-failed**
for the existence, upper-bound and least-bound comparisons. Each target
suffices for the full Problem 887 Statement. I accept **refuted-as-stated**
for identifying the three statements with the entire Claim or
`theorem_1`. That finding concerns coverage. The extra assertion about
nonsquares remains untested as a mathematical theorem.

## Subject and independence

I graded the report on 2026-12-22 at 02:31 UTC. The subject frozen at
02:23 UTC that day is registry PALOMAR-2026-12-18-000167-v1, archive
member `Challenge.lean`, lines 11–25, including
`Erdos887.erdos_887.parts.i.answer`. I compared all three targets with
the supplied Statement, Claim and result statement.

The independent reviewer (GPT-6) records a fresh context, no authorship
and no excluded exposure. I was the independent mathematical grader
(GPT-6), in a separate fresh context, with no role in writing the subject
or the report. The allowed and actual read set was `verification.md`,
`subject.md`, `Challenge.lean` and `report.md` for each of Problems 373,
881 and 887. The other two comparisons supply no premises. I received
no prior grading, private argument or outside material. I find no
independence defect.

## Count and target checks

The natural floor and ceiling delimit a finite set of naturals. Reading
$d\mid n$ as natural divisibility, the square root and the power with real
exponent $1/4$ use the real value of $n$. For $x=\sqrt n$ and
$y=x+Cn^{1/4}$ the first possible integer is $\lfloor x\rfloor+1$ and
the last is $\lceil y\rceil-1$. These are exactly the strict real
inequalities, even when an endpoint is integral. The filter counts each
positive divisor once. For $n=36$, taking $C=3/\sqrt6$ excludes both
divisors 6 and 9, while a small increase in $C$ admits 9 alone. Raising
any threshold to one disposes of $n=0$.

Write $P(K)$ for the assertion that for each real $C>0$ there exists
$N(C)$ such that every integer $n\ge\max(1,N(C))$ has $D_C(n)\le K$.

- **`Erdos887.erdos_887.parts.ii`** puts one natural $K$ before $C$
  and the eventual threshold after $C$. This is precisely the existence
  question. A real bound would be nonnegative on a nonempty tail and
  its floor would bound the same integer counts.
- **`Erdos887.erdos_887.parts.i`** gives $P(5)$ on unfolding the answer.
  This supplies the upper bound and hence existence.
- **`Erdos887.sharp`** includes $P(5)$ and excludes every smaller
  natural bound. By monotonicity in $K$, the exclusion is equivalent
  to failure of $P(4)$. The same least value holds for real bounds by
  the floor argument.

## Testing the equality clause

Negating $P(4)$ fixes some $C_0>0$ before quantifying over cutoffs.
For arbitrarily large $n$ the count then exceeds four. Taking the cutoff
past the threshold for $P(5)$ at $C_0$ gives exactly five. The same
reasoning works for any larger fixed $C$ by inclusion of the intervals
and use of that parameter's own threshold. It supplies neither an upper
bound on $C_0$ nor a restriction on the square status of those $n$.

The report's auxiliary count correctly tests this inference. At
$C=7/2>2\sqrt3$ it counts at most three, at $C=6$ it reaches five on
arbitrarily large squares, and on nonsquares it always vanishes. It
separates the logical conditions even under monotonicity. It does not
disprove a fact about divisors. In the other direction, the written
equality assertion at $C=4$ already excludes $P(4)$, so the written
upper bound and equality clause imply universal leastness.

## Limits

The report's checklist and attacks cover the interval, quantifiers,
extremum and consequence separately. No computational or external theorem
premise enters the comparison. This grade uses the ordinary meanings
of the imported notation at source level. It assesses statement fidelity
only and certifies no elaboration, proof, build, replay or tier.
