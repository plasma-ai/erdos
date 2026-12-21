---
name: discrepancy/aitobit_2026_erdos_problem_176_two_cubic_finite_forcing_bounds/ap_prop_sqrt
title: "Erdos176.apProp_sqrt"
desc: |
  AItoBit claims a cubic forcing bound for each fixed fraction of the
  square-root threshold, with explicit dependence on the fraction.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** Let $0\le c<1$ be real and $k\ge1$ an integer. Put
$m=\lceil2/(1-c^2)\rceil$ and $N=4m^2k^3$. For each
$f:\mathbb N\to\mathbb Z$ taking values in $\{-1,1\}$ on $[1,N]$, the
theorem claims that some integers $a,d\ge1$ satisfy $a+(k-1)d\le N$ and

$$
\left|\sum_{i=0}^{k-1}f(a+id)\right|\ge c\sqrt k.
$$

**Source.**
[[discrepancy/aitobit_2026_erdos_problem_176_two_cubic_finite_forcing_bounds/_index|AItoBit]],
Palomar v1, `Solution.lean`, `APProp` (line 44) and `apProp_sqrt` (line
457) in namespace `Erdos176`.

**Proof.** In `apProp_of_ineq` the step parameter is $km$ and the upper
bound for a squared sum below the threshold is $\lfloor c^2k\rfloor$.
The lemma `sqrt_ineq_aux` checks the numerical condition needed to contradict
the second-moment bound.

**Read status.** Claims checked. The definition, statement and application of
the inequality were read on 2026-12-20. No Lean replay was made here.

**Bears on.** For [[../wiki/problems/discrepancy/E0176/_index|Problem 176]],
[[../wiki/problems/discrepancy/E0176/claims/2026_12_12_cowgill|Cowgill's deduction]]
chooses $c$ separately for each $k$ to reach $\sqrt k$ by integrality.
