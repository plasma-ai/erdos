---
name: problems/polynomials/E0114/claims/evidence/verify/whole_claim
title: Whole review of Zhang’s Theorem 1.3
desc: |
  Independent review of all degrees, both directions of equality and the numerical proof, with two wording corrections.
created: 2026-12-22T06:04:13Z
updated: 2026-12-22T06:38:29Z
---

# Whole review of Zhang’s Theorem 1.3

[[problems/polynomials/E0114/claims/evidence/verify/_index|..]]

[[problems/polynomials/E0114/claims/evidence/verify/whole_claim/grade|grade]]: Independent PASS grade for the whole claim with two corrections to explanatory text.

[[problems/polynomials/E0114/claims/evidence/verify/whole_claim/report|report]]: Independent examination of the inequality and both directions of equality for all positive degrees.

***

## Verdict and scope

The [subject](../../assets/whole_claim/subject.md) was fixed at
05:38:29 UTC on 22 December 2026. A fresh independent mathematical
reviewer (GPT-6) began at 05:40 UTC. The [report](report.md)
found **refutation-failed** for the full
[[problems/polynomials/E0114/claims/2026_11_09_zhang|claim]],
including the equality cases and the application. A separate
independent grader (GPT-6) gave [PASS](grade.md) at 06:00:56 UTC.
The review covers Zhang's written argument with the supplied
mathematical replacements. It consumes no native claim.

## Two wording corrections

1. In “Other numerical interfaces” in
   [estimates.md](../../assets/whole_claim/estimates.md), the
   numerator of $d/A$ must include $1$. Since $S=1000A/433$ and
   $d=(S+A)/(m-1)$, the correct ratio is
   $d/A=(1000/433+1)/(m-1)\le1433/1732<1$ for $m\ge5$.
   Thus $aA/r<1$ gives $1-ad/r>0$. The paper and calculation
   use this $d$.
2. In “Cubic transfer and arithmetic” in the [report](report.md),
   the angular frequency bound in (3.51) is $2n-1$ for the
   linear term and $2n-3$ for the cubic term. The cubic
   frequencies are $n$ and $n-3$ and the prefactor is $4$.
   The resulting second derivative allowance is
   $4(2n-3)^2gr^3=(4n-6)^2gr^3$. This is the bound in (3.52),
   the two counters and the independent calculation.

The [grade](grade.md) records both corrections. They change
neither the theorem nor the arithmetic. The reviewed files
retain the wording as examined.

## Reading and replacements

The principal source is [Zhang v1](https://arxiv.org/pdf/2611.12830v1),
§§1–16 and Appendix A. The mathematical reading copy omitted
acknowledgment and process passages on pp. 7–8. The review checks
[Dahlke's cubic argument](https://doi.org/10.5281/zenodo.20318611),
including strictness. The [report](report.md) records the precise
uses of Eremenko–Hayman, Fryntov–Nazarov, Saff and the gamma
duplication formula. It derives the boundary constant directly.
The [auxiliary arguments](../../assets/whole_claim/bridges.md)
supply proofs in place of the absent primary pages behind
Lemmas 2.7, 2.8, 2.13 and 9.4.

The [numerical arguments](../../assets/whole_claim/estimates.md)
replace the reliance on Appendix A's external computations.
The checks use a locally encoded list of subdivision choices
from the terminal triples and trial values from
`conditional_contours.json` of the
[pinned supplement](https://github.com/zhangteng2000/ehp-lemniscate-verification-20261108/tree/ca8c451bfbc7312b9c57acc5e672c0b69cd601ae).
Each trial must pass the inequalities. The partition is checked
for coverage. No stored area is taken as an estimate. The original
software, stronger unused margins and the Lean development are
outside the verdict.

## Reproduction

The [report](report.md) gives the full commands and failure tests.
Set `D` to the absolute directory containing
[interfaces.py](../../assets/whole_claim/interfaces.py) and `R`
to an empty writable scratch directory. The runs used Python
3.13.12 with assertions and Apple Clang with C++20 and signed
128-bit integers. No optional comparison directory is needed.
The grader rebuilt both counters, reran the complete set of
commands and repeated the two Python blocks in the report.

- Scalar witnesses cover [bounds](../../assets/whole_claim/scalar/bounds.py),
  [energy](../../assets/whole_claim/scalar/energy.py),
  [quartics](../../assets/whole_claim/scalar/quartic.py) and
  [quintic shapes](../../assets/whole_claim/scalar/shapes.py).
- The [quintic driver](../../assets/whole_claim/quintic/check.py)
  compiles [area.cpp](../../assets/whole_claim/quintic/area.cpp)
  beside the scratch copy.
- The [terminal driver](../../assets/whole_claim/terminal/check.py)
  uses [count.cpp](../../assets/whole_claim/terminal/count.cpp),
  [lattice.h](../../assets/whole_claim/terminal/lattice.h) and
  [cover.txt](../../assets/whole_claim/terminal/cover.txt).
- The [descent](../../assets/whole_claim/descent/check.py)
  recalculates the coefficient bounds, variance and strip sums.

## Filed text

The [original report](../../assets/whole_claim/report.md) and
[original grade](../../assets/whole_claim/grade.md) are unchanged.
The reading pages add metadata and a separator below the title.
The subject preserves the mathematical excerpts and source
locations with a declarative account of scope. Filing removed a
trailing blank line from each of the scalar witnesses `energy.py`,
`quartic.py` and `shapes.py`. Their Python syntax trees, including
source locations, are identical to the reviewed versions.
