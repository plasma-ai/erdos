---
name: diophantine_problems/an_2026_powerful_sums_erdos_problem_939/theorem_2
title: Theorem 2 (Counting distinct sum values)
desc: |
  An claims a lower bound in every unit $r^2$-power class for the number
  of $r$-full sums of $k\ge\lceil r/2\rceil+1$ distinct summands.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Statement.** In
[[diophantine_problems/an_2026_powerful_sums_erdos_problem_939/_index|An's preprint of 15 December 2026]],
p. 3, take integers $r\ge4$, $k\ge\lceil r/2\rceil+1$, $M\ge1$ and $h$
with $\gcd(h,M)=1$. Let $S_{r,k}$ consist of $r$-full sums of $k$ distinct,
jointly coprime, positive $r$-full integers. For every $\varepsilon>0$,
as $H\to\infty$ the paper claims

$$
\#\{c\in S_{r,k}:c\le H,\ c\equiv h^{r^2}\pmod M\}
\gg_{r,k,M,h,\varepsilon} H^{2/r^2-\varepsilon}.
$$

**Proof.** An splits the cubic term in the
[[diophantine_problems/price_2026_infinite_r_powerful_sums/theorem|binomial construction]]
into $k-\lceil r/2\rceil$ rational multiples, and varies both parameters
$u,v$ in $X=u^r$, $Y=v^r$. For fixed $N=u^r+v^r$, counting roots of
$t^r\equiv-1\pmod N$ bounds the multiplicity of the sum $N^r$.

**Read status.** Claims checked. The argument on p. 3 was read without
independent verification.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0939/_index|Problem 939]]
  takes $k=r-2$, in range exactly for $r\ge6$ among the exponents $r\ge4$.
