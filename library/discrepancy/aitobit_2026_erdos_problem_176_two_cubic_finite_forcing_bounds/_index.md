---
name: discrepancy/aitobit_2026_erdos_problem_176_two_cubic_finite_forcing_bounds
title: "Erdős Problem 176: two cubic finite forcing bounds"
desc: |
  AItoBit claims Lean proofs of cubic bounds for forcing a progression of
  length $k$ with discrepancy at least two or at least $c\sqrt k$ for
  fixed $0\le c<1$.
license: Apache-2.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# Erdős Problem 176: two cubic finite forcing bounds

[[discrepancy/_index|..]]

[[discrepancy/aitobit_2026_erdos_problem_176_two_cubic_finite_forcing_bounds/ap_prop_sqrt|ap_prop_sqrt]]: AItoBit claims a cubic forcing bound for each fixed fraction of the
square-root threshold, with explicit dependence on the fraction.

[[discrepancy/aitobit_2026_erdos_problem_176_two_cubic_finite_forcing_bounds/ap_prop_two|ap_prop_two]]: AItoBit claims that discrepancy at least two on a progression of length
$k$ is forced in an interval of length $50k^3$ for every $k\ge2$.

***

AItoBit, *Erdős Problem 176: two cubic finite forcing bounds*,
[Lean source](https://github.com/AItoBit/erdos176-palomar/tree/7292196cfdd3822cc9005cd3ba4fe02b5ed07899),
[Palomar v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-12-000047&version=1),
12 December 2026. The header of `Solution.lean` gives the Apache License,
Version 2.0 (read on 2026-12-20). No file of this source is held.

## Digest

The package extracts the finite bounds from the
[30 September 2026 file](https://github.com/AItoBit/formal-conjectures/blob/2b1ef07d9933c5fb345194f1d5d9653481a740b9/FormalConjectures/ErdosProblems/176.lean).
It estimates the second moment of progression sums by expanding the
squares and exchanging the roles of indices and steps. For
[[../wiki/problems/discrepancy/E0176/_index|Problem 176]],
[[discrepancy/aitobit_2026_erdos_problem_176_two_cubic_finite_forcing_bounds/ap_prop_two|the bound for two]]
addresses the second definite question directly.
[[discrepancy/aitobit_2026_erdos_problem_176_two_cubic_finite_forcing_bounds/ap_prop_sqrt|The bound below the square-root threshold]]
allows a choice of $c$ depending on $k$, which Bo Cowgill uses to reach the
exact threshold by rounding.

**Read status.** Claims checked. The two Lean statements, their definitions
and the application of the second-moment inequality were read. No build
or replay was made here.
