---
name: ramsey_theory/snyder_2026_erdos_problem_1183
title: "Star Fleet Math, Erdős Problem #1183"
desc: |
  Star Fleet Math claims quantitative bounds implying both growth
  conjectures for monochromatic union-closed families and a quadratic
  upper bound for monochromatic sublattices.
license: unstated
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# Star Fleet Math, Erdős Problem #1183

[[ramsey_theory/_index|..]]

[[ramsey_theory/snyder_2026_erdos_problem_1183/lattice_ramsey_estimate|lattice_ramsey_estimate]]: Star Fleet Math claims a linear lower bound and a quadratic upper
bound on the guaranteed size of a monochromatic sublattice.

[[ramsey_theory/snyder_2026_erdos_problem_1183/union_ramsey_number_le_sqrt_power|union_ramsey_number_le_sqrt_power]]: Star Fleet Math claims $F(n)\le n^{\lfloor\sqrt n\rfloor+1}$ for
$n\ge121$.

[[ramsey_theory/snyder_2026_erdos_problem_1183/union_ramsey_quantitative_lower|union_ramsey_quantitative_lower]]: Star Fleet Math claims $F(n)\ge n^k$ for every nonnegative integer $k$
once $n\ge2^{2^{2^{k+16}}}$.

***

Star Fleet Math,
[Erdős Problem #1183](https://www.starfleetmath.com/solutions/af1bc62b-9d7a-408e-9519-af3e7e13d08f),
[verification bundle](https://www.starfleetmath.com/downloads/verify/erdos-1183/erdos-1183-solution.zip).
The [home page](https://www.starfleetmath.com/) names Colin Snyder as the
builder and describes the use of GPT-5.6. The bundle gives no individual
byline. No license was found in the bundle or README (read 2026-12-20).
No file is held.

**Digest.** In `check_answer/Canonical.lean`, the parameters of
[[../wiki/problems/ramsey_theory/E1183/_index|Problem 1183]]
are the greatest guaranteed sizes up to $2^n$. Both refer to two-colorings
of all subsets of an $n$-set. The
[[ramsey_theory/snyder_2026_erdos_problem_1183/union_ramsey_quantitative_lower|lower bound]]
comes from combining cubes, the
[[ramsey_theory/snyder_2026_erdos_problem_1183/union_ramsey_number_le_sqrt_power|upper bound]]
from excluding large systems of independent generators. The
[[ramsey_theory/snyder_2026_erdos_problem_1183/lattice_ramsey_estimate|lattice estimates]]
address families closed under both operations.

**Read status.** Claims checked. The definitions, final theorems and
selected proof steps were read. No build or replay was performed here.
