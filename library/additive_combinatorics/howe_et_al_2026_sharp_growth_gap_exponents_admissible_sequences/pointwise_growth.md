---
name: additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/pointwise_growth
title: "Section 7 on pointwise growth"
desc: |
  Every infinite admissible sequence has $a_n/n^2$ and $\Delta_n$ tending
  to infinity, with sharp lower logarithmic orders $2$ and $0$.
created: 2026-12-22T04:48:48Z
updated: 2026-12-22T04:48:48Z
---

***

**Source.** Howe, Huffman, Kohlmeyer and Kruer,
[[additive_combinatorics/howe_et_al_2026_sharp_growth_gap_exponents_admissible_sequences/_index|Hexagon 2611.00581v1]],
§7, p. 7.

**Statement.** Let $A=\{a_1<a_2<\cdots\}$ consist of positive
integers such that any two finite subsets of equal sum have equal
size. Then $a_n/n^2\to\infty$ and $\Delta_n=a_{n+1}-a_n\to\infty$.
One such sequence attains both minima

$$
\min_A\liminf_{n\to\infty}\frac{\log a_n}{\log n}=2,\qquad
\min_A\liminf_{n\to\infty}\frac{\log\Delta_n}{\log n}=0.
$$

**Proof pointer.** Suppose some fixed integer $d>0$ has signed
representations with coefficients in $\{-1,0,1\}$ on arbitrarily
late tails. Among $d$ terms greater than $d^2$, comparing partial
sums modulo $d$ gives $r$ terms summing to $kd$ with $1\le r\le d<k$.
Take $k$ disjoint later representations of $d$. Subtracting any two
shows they have the same coefficient sum $h$. Subtracting all of
them from the $r$ terms gives $r=kh$, impossible.

Hence on a sufficiently late tail, distinct subset-sum values differ
by more than any given $H>0$. This gives gap divergence. On the
$m=n-O_H(1)$ remaining terms through $n$, subsets of size $j$ have
at least $1+j(m-j)$ different sums by moving one index at a time.
Since different sizes give disjoint sums, the total span is at least
$Hm^3/6$ and at most $ma_n$. Let $n$ tend to infinity and then
increase $H$.

For sharpness, start with a nonempty admissible prefix of length $N$,
let $M$ be one plus its sum and append $M(k^2+i)$ for $0\le i<k$.
In a signed zero sum the old contribution vanishes modulo $M$, hence
also as an integer. In the new block the offsets sum to at most
$k(k-1)/2<k^2$, forcing the coefficient sum to vanish. At stage $j$
choose $k\ge\max\{N^2,(2M)^j\}$. Then at $n=N+k-1\ge k$,
$a_n\le k^{2+1/j}$ and $\Delta_n=M\le k^{1/j}$. This gives both
lower orders on a common subsequence.

**Read status.** Proof verified for both divergences and the sharp
lower logarithmic orders in the
[[../wiki/problems/additive_combinatorics/E0875/claims/evidence/verify/whole_claim/report|independent review]]
and [[../wiki/problems/additive_combinatorics/E0875/claims/evidence/verify/whole_claim/grade|grade]].
The argument is self-contained. Wang and Yang [10, Corollary 5.2]
are cited for comparison only.

## Bears on

- [[../wiki/problems/additive_combinatorics/E0875/_index|Problem 875]]
  for individual terms and gaps.
