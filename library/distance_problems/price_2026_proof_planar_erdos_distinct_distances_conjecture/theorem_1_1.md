---
name: distance_problems/price_2026_proof_planar_erdos_distinct_distances_conjecture/theorem_1_1
title: "Theorem 1.1 on planar distinct distances"
desc: |
  Price claims that every set of $n\ge2$ distinct points in the Euclidean
  plane determines at least $cn/\sqrt{\log n}$ distinct positive distances
  for an absolute $c>0$.
created: 2026-12-20T02:34:53Z
updated: 2026-12-22T15:17:49Z
---

***

**Source.**
[[distance_problems/price_2026_proof_planar_erdos_distinct_distances_conjecture/_index|Price]],
[Hexagon 2612.03581v1](https://hexagonmath.org/pdf/2612.03581v1), p. 2,
Theorem 1.1.

**Statement.** There is an absolute $c>0$ such that for every integer $n\ge2$
and every set $P$ of $n$ distinct points in the Euclidean plane,

$$
D(P)=|\{|x-y|:x,y\in P,\ x\ne y\}|\ge c\,n/\sqrt{\log n}.
$$

**Proof pointer.** Write $L=\log(2n)$ and $W=\log L$. Section 1.2,
pp. 2–3, argues by contradiction along a sequence for which
$\varepsilon=D(P)\sqrt L/n\to0$. Since $D(P)\ge1$, the sizes
must tend to infinity.

- **A.** For $D(P)\le n/\sqrt L$ and $n$ large enough, a direct
  similarity puts the coordinates in a conjugation-stable number
  field of degree at most $100W^2$. Sections 2–8 use the many pairs
  of segments of equal length and an entropy estimate to bound
  this degree.
- **B.** For fixed sufficiently small $\delta>0$ a subset of
  size $n_0\ge c_0 n$ lies in a box of parameter $L^\delta$ and
  degree at most $100W^2$. Here $L,W$ refer to the original set.
  The box bounds the discriminant, the denominators relative to a
  fractional ideal and the coordinates under every embedding. Its
  volume bound uses the size of the subset. Sections 9–25 pass
  from motions and congruences to the first such box.
- **C.** For a current set of size $m$, put $L_m=\log(2m)$.
  If it determines at most $m/(2\sqrt{L_m})$ distances and admits
  a box with parameter $T\le L_m^{\delta_0}$ and degree at most
  $(\log T)^3$, a subset of relative size at least
  $1-C_0/(\log T)^4$ admits a box with parameter $\sqrt T$ and
  degree at most $(\log\sqrt T)^3$. This holds for all sufficiently
  large $T$ with absolute constants $C_0,\delta_0>0$.
- **D.** Under the box hypotheses alone, the number of distances
  is at least $m e^{-T^{110}}/\sqrt{L_m}$. The sieve in Sections
  26–27 controls possible displacement ratios for selected segments
  of each length. This count also enters the proof of C, completed
  in Section 32.

Choose $\delta<\delta_0/3$ and enlarge the initial parameter to
$T_0=L_{n_0}^{\delta_0/2}$. Choose $B\to\infty$ with $B<T_0$ and
$\varepsilon e^{B^{110}}\to0$. Apply C until the first parameter
at most $B$. Since each step halves $\log T$, the total fractional
loss is at most $16C_0/(15(\log B)^4)$. The sizes therefore stay
above $c_0n/2$, and the normalized distance count stays at most
$2\varepsilon/c_0$, as needed to continue. The last parameter
exceeds $\sqrt B$. Assertion D now gives
$2\varepsilon/c_0\ge e^{-B^{110}}$, a contradiction. Since
$L\le2\log n$ for $n\ge2$, the four assertions imply the stated bound.

**Read status.** Proof partially verified. The
[[../wiki/problems/distance_problems/E0089/claims/evidence/verify/whole_claim/report|independent review]]
with [[../wiki/problems/distance_problems/E0089/claims/evidence/verify/whole_claim/grade|passing grade]]
of 22 December 2026 examines the reduction and Assertions A–D. In
both B and C the estimate (22.10) for nonzero projections still
needs a uniform check. The cutoff $p>R^J$ must give enough decay
over at most $R^{12}$ candidate primes as the degree $d$ grows,
while keeping the list for small primes within its size bound. The
[[../wiki/problems/distance_problems/E0089/claims/evidence/verify/whole_claim/_index|review inputs]]
identify the literature statements checked at their uses. The
external proofs, grid example and higher-dimensional variants
were outside the review.

**Bears on.**

- [[../wiki/problems/distance_problems/E0089/_index|#89]]
  asks whether this bound holds for all
  planar point sets.
