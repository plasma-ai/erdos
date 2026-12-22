---
name: number_theory/liu_2026_number_theory_notes/evidence/verify/statement_fidelity/grade
title: "Problem 323 — statement fidelity grade"
desc: |
  Grade for Problem 323. The grade covers both lower bounds for fixed integer
  parameters and the whole Lean result page. The constants and thresholds may
  depend on those parameters and, on the diagonal, on the positive real error
  parameter. The review accounts for real cutoffs by flooring. The separate
  claim has only partial coverage. The positive asymptotic coefficient for
  fewer summands than the exponent and the separate density-zero variant are
  outside the checked statement.
created: 2026-12-22T04:25:22Z
updated: 2026-12-22T04:25:22Z
---

# Problem 323 — statement fidelity grade

***

**PASS** for the whole-statement review in `report.md` (adjacent to this
grade), examined on 2026-12-22 at 03:56 UTC. The target covers both questions
for fixed parameters and the full result page. It covers only part of the
separate Claim.

## Subject and independence

The independent grader (GPT-6) worked in a fresh, isolated context, distinct
from the authors of the source and challenge and from the reviewer. The
reviewer (GPT-6) records a separate fresh context, no role in constructing the
subject, an unchanged extraction and no excluded exposure. The listed readings
match the mathematical extracts and comparison files. I found no evidence
of private advocacy, prior verdicts or proof material influencing the review.

I read only the report, the verification guide and the materials frozen at
03:50:33 UTC on 2026-12-22 identified in the report's subject block. These
include the Statement and Claim for E0323, the result page
`library/number_theory/liu_2026_number_theory_notes/erdos_323_lean.md`
lines 22–30 and the same card's `evidence/assets/comparator/Challenge.lean`
and `evidence/assets/comparator/comparator.json`. The report specifies the
convention and quantifiers, addresses all ten Erdos checklist items, derives
the three translation steps, tests uniformity and states its premises and
limits. No local claim or external growth theorem is needed for this reading.

## Grounds

- In `Challenge.lean` lines 25–26 the counted set lies in $[0,x]\cap\mathbb N$.
  Its cardinality counts each value once even when distinct tuples give the
  same sum. `Fin m` supplies exactly $m$ positions, with zeros and repetitions
  allowed. All sums are nonnegative. For $k=m=1$ every value from $0$ to $x$
  occurs.
- Lines 28–32 conjoin the diagonal case for every $k\ge1$ and real
  $\epsilon>0$ with the case $1\le m<k$. Both exponents are real. There is
  no additional premise. On a tail of positive natural $x$, the Big O
  inequality is $0<x^a\le C f(k,m,x)$, so $C>0$ and its reciprocal gives
  the required lower constant. For real $t\ge2$, flooring preserves the
  count and costs at most a factor $2^{\max(a,0)}$ in the bound, even when
  $\epsilon\ge1$.
- The constants and thresholds follow the parameter quantifiers. The
  report's uniformity objection is substantive. At $x=2^k-1$ the diagonal
  count is $k+1$, excluding a common threshold and constant for
  $\epsilon=1/2$. Off the diagonal the multiset count bounds the limiting
  upper ratio by $1/m!$ for each fixed pair. Choosing $k=m+1$ rules out an
  absolute positive constant even with separate thresholds. The fixed
  parameters in the Statement and result page support the report's reading.
- For $m<k$, a positive asymptotic coefficient gives an eventual lower
  bound by half that coefficient. The selected theorem asserts no limit
  for the ratio. The review correctly withholds that stronger conclusion.

## Limits

The grade concerns the meaning of `JSP269.erdos_323` and `JSP269.f` under
ordinary Mathlib conventions. The comparator selects one theorem and lists
no separate definitions. The placeholder at line 33 supplies no proof.
Equality of definitions with the solution, the axiom audit and kernel
replay require separate evidence. This grade confers no tier.
