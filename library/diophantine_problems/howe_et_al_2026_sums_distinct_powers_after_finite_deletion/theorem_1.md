---
name: diophantine_problems/howe_et_al_2026_sums_distinct_powers_after_finite_deletion/theorem_1
title: Theorem 1 on sums of powers with a positive cutoff
desc: |
  For any finite set of bases $d\ge3$ with gcd one and
  $\sum_d1/(d-1)\ge1$, deleting finitely many labeled powers
  preserves eventual completeness.
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T05:43:51Z
---

***

**Theorem 1.** Let $D$ be a finite set of integers at least three
with $\gcd D=1$ and $\sum_{d\in D}1/(d-1)\ge1$. For each fixed
integer $k\ge1$ every sufficiently large integer is a sum of
powers $d^j$ with $d\in D$ and $j\ge k$, each pair $(d,j)$ used
at most once. Equal values with distinct labels may both be used.
The threshold may depend on $D$ and $k$.

This is equivalent to eventual completeness after deleting any
finite set of labels. Take a cutoff above all deleted exponents
in one direction and delete all pairs with $j<k$ in the other.

**Proof outline.** The
[[diophantine_problems/howe_et_al_2026_sums_distinct_powers_after_finite_deletion/_index|manuscript]]
uses Fourier inversion to find a large scale $Y$ at which the
retained powers below $Y$, of total weight $S(Y)$, have subset
sums covering every integer in $[E,S(Y)-E]$. Here
$E=\lceil2\delta Y\rceil$ for a fixed small $\delta>0$.

The authors control the Fourier tail by an absolute estimate
outside the cases singled out by the finite comparison in
Sections 2–3 and Appendix A. This comparison leaves six possible
lists. These are $\{3,4,6\}$ with any subset of $\{216,256\}$
and $\{3,4,7\}$ with or without $256$. Each triple already has
gcd one and sufficient reciprocal sum. The authors restrict the
deletion to that triple and use a signed estimate with sixteen
copies.

Sections 16–21 establish positivity of the limiting densities
using Wu's projection theorem. Positivity for almost every phase
alone could miss the actual orbit. Section 27 obtains positive
frequency for finite open conditions by equidistribution.
Lower bounds for linear forms in logarithms separate powers
well enough that the frequencies of later failures have a
summable bound. This gives a scale with both the required
interval and room to extend it.

Before each later label of weight $m$, the preceding total $S$
satisfies $S-m\ge8\delta Y-O(1)>2E$ for sufficiently large $Y$,
even at the first of several ties. Hence $[E,S-E]$ and its
translate by $m$ overlap. Iterating covers every integer at least
$E$. The proof gives no effective bound on the threshold.

**Read status.** Proof verified for Theorem 1, including both forms
and the exceptional triples, by the
[[../wiki/problems/diophantine_problems/E0124/claims/evidence/verify/whole_claim/report|independent review]]
with [[../wiki/problems/diophantine_problems/E0124/claims/evidence/verify/whole_claim/grade|passing grade]]
of 22 December 2026. The
[[../wiki/problems/diophantine_problems/E0124/claims/evidence/verify/whole_claim/_index|review inputs]]
identify the external statements and their editions. The reviewer
and grader checked the finite comparisons independently of the
authors' programs. The external proofs were outside the review.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0124/_index|#124]]
  asks for this conclusion at every positive cutoff.
