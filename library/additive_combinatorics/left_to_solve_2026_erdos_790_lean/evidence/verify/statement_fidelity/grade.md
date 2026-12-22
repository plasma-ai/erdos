---
name: additive_combinatorics/left_to_solve_2026_erdos_790_lean/evidence/verify/statement_fidelity/grade
title: "Problem 790 statement fidelity grade"
desc: |
  Grade of statement fidelity for Problem 790.
created: 2026-12-22T04:48:26Z
updated: 2026-12-22T04:48:26Z
---

# Problem 790 statement fidelity grade

***

**PASS** for the shared definitions and all five statement comparisons in
`evidence/verify/statement_fidelity/report.md` under
`library/additive_combinatorics/left_to_solve_2026_erdos_790_lean/`.
I accept the report's **refutation-failed** verdict within that scope.

## Subject and independence

I graded the report on 2026-12-22T04:40:37Z as an independent grader
(GPT-6) in a fresh context. I had no role in writing the challenge, proposal,
proofs or report. I used only the supplied extraction. The reviewer (GPT-6)
records a separate fresh context, no authorship or collaboration, the allowed
and actual reading, and no excluded exposure. The supplied material contains
no prior verdict or advocacy in the reviewer's subject. I find no independence
defect.

I applied items 5 and 7 of “A separate Lean formalization” in
`docs/verification.md` to the review dated 2026-12-22T04:38:21Z.
I checked the card's `evidence/assets/comparator/Challenge.lean` and
`evidence/assets/comparator/comparator.json` against the proposed
`erdos_790.md` dated 2026-12-22T04:37:10Z. The extraction dates the corpus
to 2026-12-22T04:26:24Z. Under `wiki/problems/additive_combinatorics/E0790/`
it supplies the Statement and Formulation in `_index.md` lines 25–64 and
the Claim excerpts in `claims/2026_09_13_korsky.md` lines 38–52 and
`claims/1975_01_01_choi_komlos_szemeredi.md` lines 31–42.

## Grounds

The report supplies restatements, checklist findings, independent derivations,
a separating example, assumptions and limits. Its comparisons use the ordinary
Lean and Mathlib meanings of the supplied expressions. No claim excerpt is
needed as a theorem premise. The challenge imports only Mathlib. Its five
theorem names match the complete selection for `Challenge` and `Solution`.

**Definitions — PASS.** A violation requires a member of the set to equal
the sum of at least two distinct other members. Deleting the target before
choosing the summands enforces distinctness across the whole tuple. Ordering
the summands or forgetting their order gives the two directions. The review
tests repetition, reuse of the target, zero, negative entries and sums
requiring three terms.
For every size there is an integer set of that size. The maximum admissible
subset size of each set exists and lies in the finite range from zero to
$n$. Thus the minimum over sets is attained. It is the inclusive maximum
returned by `Nat.findGreatest`, since zero is guaranteed. This justifies
both the universal lower guarantee and the existential upper obstruction.
Ordering distinct entries preserves the size and admissibility of every subset.

- **`Erdos790Short.lower` — PASS.** Real division gives
  $n/(1024(\log n)^2)$ for every $n\ge2$. This implies the claimed
  asymptotic lower bound. Its constant and cutoff are additional information.
- **`OMA.E790.main` — PASS.** On $n\ge2$ the real norm inequality reduces
  to the proposed upper estimate with a fixed positive constant, enlarging
  it if needed. The estimate conversely implies the norm bound.
- **`OMA.ratio` — PASS.** The two filters give eventual exceedance of each
  real threshold along the naturals. For positive $n$ the quotient equals
  the product in the first question.
- **`OMA.disproof` — PASS.** For each fixed $c>0$ there are arbitrarily
  large failures of the strict upper inequality. This negates the exact
  eventual assertion in the second question.
- **`OMA.near_linear` — PASS.** For each fixed $c>0$, the reverse inequality
  $l(n)\ge n^{1-c}$ holds for all sufficiently large $n$. The cutoff may depend
  on $c$. The even and odd example correctly separates this conclusion
  from the negation alone, even with the ratio limit and upper estimate.

Both subsidiary questions are fully answered, yes and no respectively.
For fixed $d>0$, the explicit lower bound divided by $n^{1-d}$ tends to
infinity since $n^d/(\log n)^2$ does. This verifies the stronger eventual
consequence and the ratio limit independently of the negation. Together
with $1\le l(n)\le n$ for positive $n$, the exponent estimates give
$l(n)=n^{1-o(1)}$. The ratio of the two bounding expressions is
$1024C\log n$. This covers the supplied Korsky claim and leaves the precise
order undetermined. Only the upper half of the 1975 claim is a direct
target. The report correctly distinguishes that coverage from implication
of its lower estimate, since the lower expressions have ratio
$\sqrt{n\log\log n}/(1024(\log n)^{5/2})\to\infty$.

## Limits

The grade concerns the supplied statements and their implications only.
Source locators and renamings agree with the extraction. I did not inspect
the original sources, assembly, project files or solution module, and did
not check elaboration, definition identity across modules, proofs, axioms
or replay. The configuration alone cannot establish those facts. This grade
makes no proof acceptance or tier assertion.
