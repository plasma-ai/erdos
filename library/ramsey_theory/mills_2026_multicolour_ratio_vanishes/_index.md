---
name: ramsey_theory/mills_2026_multicolour_ratio_vanishes
title: "Mills: The multicolour ratio vanishes"
desc: |
  Mills claims geometric decay of the odd-cycle to triangle Ramsey ratio.
  The upper bound used for the numerator conflicts with Day and Johnson's
  lower bound.
license: Unlicense
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# Mills: The multicolour ratio vanishes

[[ramsey_theory/_index|..]]

[[ramsey_theory/mills_2026_multicolour_ratio_vanishes/corollary_2_2|corollary_2_2]]: Mills claims a zero limit for every fixed $n\ge1$. The argument uses
the disputed numerator bound, and the ratio for $n=1$ is identically one.

[[ramsey_theory/mills_2026_multicolour_ratio_vanishes/theorem_2_1|theorem_2_1]]: Mills claims the Ramsey ratio is bounded by $(2n+1)(2/3.199)^k$ for
fixed $n\ge1$ and all sufficiently large $k$.

***

C. Lando Mills, *The Multicolour Ratio $R_k(C_{2n+1})/R_k(K_3)$ Vanishes*,
[Zenodo v1](https://doi.org/10.5281/zenodo.22849394), deposited
20 September 2026, also [v2](https://doi.org/10.5281/zenodo.22883486),
21 September. Both records list `unlicense` in the license field and
`LUNLICENSE (other-open on Zenodo)` in the notes, read 20 December 2026.
No file of this source is held.

[[ramsey_theory/mills_2026_multicolour_ratio_vanishes/theorem_2_1|Theorem 2.1]]
claims a geometric upper bound, from which
[[ramsey_theory/mills_2026_multicolour_ratio_vanishes/corollary_2_2|Corollary 2.2]]
would give the limit in
[[../wiki/problems/ramsey_theory/E0554/_index|Problem 554]].
The
[Lean comparison](https://github.com/umpolungfish/p4rakernel/blob/3f15427377a2e8a8e9bac34ef3e298c30fbf6fe3/Imscribing/Millennium/Erdos/RamseyAsymptotics.lean)
takes the required input bounds as hypotheses on functions.

**Read status.** Claims checked. The byline, §1 inputs and §2 statements
and argument of v1 were read on 20 December 2026, along with the relevant
Lean declarations. No Lean proof was rebuilt or replayed.
