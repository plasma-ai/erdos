---
name: discrepancy/aitobit_2026_erdos_problem_176_two_cubic_finite_forcing_bounds/ap_prop_two
title: "Erdos176.apProp_two"
desc: |
  AItoBit claims that discrepancy at least two on a progression of length
  $k$ is forced in an interval of length $50k^3$ for every $k\ge2$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** For every integer $k\ge2$, put $N=50k^3$. For each
$f:\mathbb N\to\mathbb Z$ with $f(n)\in\{-1,1\}$ on $[1,N]$, the theorem
claims that there are integers $a,d\ge1$ with $a+(k-1)d\le N$ and

$$
\left|\sum_{i=0}^{k-1}f(a+id)\right|\ge2.
$$

**Source.**
[[discrepancy/aitobit_2026_erdos_problem_176_two_cubic_finite_forcing_bounds/_index|AItoBit]],
Palomar v1, `Solution.lean`, `APProp` (line 44) and `apProp_two` (line 402)
in namespace `Erdos176`.

**Proof.** The proof invokes `apProp_of_ineq` with step parameter $2k+2$.
If all absolute sums were below two, all their squares would be at most
one. The second-moment bound `core_ineq` excludes that upper bound at the
given length.

**Read status.** Claims checked. The definition, theorem and its application
of the inequality were read on 2026-12-20. No Lean replay was made here.

**Bears on.** This would give $N(k,2)\le50k^3$ in
[[../wiki/problems/discrepancy/E0176/_index|Problem 176]].
