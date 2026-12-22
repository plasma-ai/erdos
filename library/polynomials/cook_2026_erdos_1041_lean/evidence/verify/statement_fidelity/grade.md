---
name: polynomials/cook_2026_erdos_1041_lean/evidence/verify/statement_fidelity/grade
title: "Problem 1041 — grade of the statement review"
desc: |
  Grade of statement fidelity for Problem 1041.
created: 2026-12-22T05:42:17Z
updated: 2026-12-22T05:42:17Z
---

# Problem 1041 — grade of the statement review

***

**PASS for each of the three targets.** The proposed result page states
their mathematical content faithfully. Together they give a full negative
answer to Problem 1041 for both length conventions.

**Grader.** Independent statement grader (GPT-6), 2026-12-22 at 05:10 UTC.
I had no role in constructing the comparison, the proposed result, the
proof or the review. I worked in a fresh context confined to the frozen
extract, comparison files, review contract and report. The independent
statement reviewer (GPT-6) records separate authorship, a fresh context,
unchanged inputs, the allowed and actual reading and no excluded exposure.
The supplied assignment contains the relevant mathematical texts and
locators without advocacy or other verdicts. I found no independence or
subject defect.

## Record and scope

I graded `evidence/verify/statement_fidelity/report.md` (examined by the
reviewer at 05:07 UTC) under “A separate Lean formalization”, item 5 of
`docs/verification.md`. The freeze was 2026-12-22T05:04:32Z. Card-relative
paths here start at `library/polynomials/cook_2026_erdos_1041_lean/`.
I compared the proposed `erdos_1041.md` with the module `Challenge` in
`evidence/assets/comparator/Challenge.lean` and the target selection in
`evidence/assets/comparator/comparator.json`. I used the supplied extracts
of `wiki/problems/polynomials/E1041/_index.md` lines 25–34 and 77–79,
`library/polynomials/erdos_1958_metric_properties_polynomials/problem_5.md`
lines 16–20 and `wiki/problems/polynomials/E1041/claims/2026_09_07_ani.md`
lines 37–40. The three names below share the prefix
`Erdos1041.Counterexample.` and exhaust the configuration's theorem list.

The review identifies its inputs and exclusions, restates the three
targets, covers each audit item, rederives the vulnerable transfers,
tests a concrete multiplicity error and states its assumptions and
verdict. Its algebra and logic are reproducible from the comparison.
There is no computational leg or local claim used as an established
premise. The degree-seven claim is an object of comparison. The report
keeps the two length bounds distinct and limits the third target to
negating the universal assertion.

## Independent findings

**Definitions.** Lines 18–27 give exact rational parameters
$s=10^{-6}$, $\varepsilon=s^2$, $\rho=1-s^{16}$ and $t=417/40$.
The real auxiliaries are $A=-5+12t-3t^2$, $B=-4+4t+6t^2$ and
$C=t(-8+15t-2t^2)$. Their complex combinations are $A-is$,
$iB+9s/5$ and $-C-162is/25$, as printed. Since $\rho>0$, substituting
$z/\rho$ in the page's $F$ and multiplying by $\rho^7$ gives the
coefficients in ascending order

$$
-\rho^7,\quad \rho^6\varepsilon^6 c,\quad
\rho^5\varepsilon^5 b,\quad \rho^4\varepsilon^4 a,\quad
-\rho^3\varepsilon^4\bar a,\quad -\rho^2\varepsilon^5\bar b,\quad
-\rho\varepsilon^6\bar c,\quad 1.
$$

This checks every term of `f` in lines 29–37, including the negative
coefficient with the even power of $\rho$. Line 39 tests the strict
sublevel set of the specified polynomial. Lines 41 and 61 use extended
nonnegative values for variation on $[0,1]$ and one-dimensional Hausdorff
measure of a set, respectively.

- **PASS — `erdos1041_counterexample`, lines 43–50.** Monicity and
  degree seven ensure a nonzero polynomial. Complex factorization gives
  the product in the question, the root condition puts every factor's
  zero in the open disk, and `roots.Nodup` excludes repeated roots. For
  every ordered pair of unequal zeros, every continuous path with those
  endpoints staying in the strict sublevel set has variation $>2$.
  Extension by constant endpoint values covers paths given only on the
  closed interval. Adding endpoints to ordered samples cannot decrease
  the distance sum, so the variation is ordinary path length, possibly
  infinite.
- **PASS — `erdos1041_counterexample_hausdorff`, lines 55–58.** The two
  required members make each preconnected set nonempty, hence connected.
  Every such subset of the strict sublevel set has measure $>2$. A path
  range is eligible by continuity and endpoint membership. Retracing
  can increase variation without increasing image measure. This target
  supplies the image bound directly.
- **PASS — `erdos1041_hausdorff_answer_false`, lines 64–68.** The right
  side of the equivalence with false quantifies over all natural degrees
  at least two and all monic complex polynomials of that degree whose
  root values lie in the open unit ball. It requires a path between two
  root occurrences, with the entire range in the strict sublevel set and
  range measure $<2$. The multiset inclusion requires two copies at a
  coincident endpoint. The existential proof binder retains that condition
  even though its name is unused. Specializing the universal assertion
  to the first target's polynomial forces distinct endpoints. The second
  target then contradicts the range bound. This checks the negation's
  scope independently of the equivalence syntax.

The witness has degree seven and simple roots. It therefore defeats the
original question even if the degree is unrestricted or the two roots
must have distinct values. No assertion of an attained minimum, a
uniform gap above two or other parameter values is needed. The proposed
description, Statement and application require no correction.

## Limits

This grade concerns statement fidelity. It uses the ordinary meanings of
the imported Mathlib operations. I did not inspect the library internals,
the external archive, its line references or the historical attribution.
The comparison's proof placeholders and empty definition list supply no
evidence that `Solution` proves these types with identical definitions.
Builds, axiom checks, closure equality and kernel replay require their
own evidence. This grade makes no finding about those checks.
