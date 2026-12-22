---
name: unit_fractions/della_pietra_2026_positive_density_improvement_all_length_unit_fraction_free_sets/theorem_1_1
title: Theorem 1.1 on the density of all-length unit-fraction-free sets
desc: |
  For some fixed $\varepsilon>0$ and every sufficiently large $N$,
  at least $(1/2+\varepsilon)N$ integers in $[1,N]$ can be chosen
  with no reciprocal equal to a sum of other distinct reciprocals.
created: 2026-12-22T04:52:00Z
updated: 2026-12-22T04:52:00Z
---

***

**Source.** Donald Della Pietra,
[[unit_fractions/della_pietra_2026_positive_density_improvement_all_length_unit_fraction_free_sets/_index|A positive-density improvement for all-length unit-fraction-free sets]],
draft of 30 July 2026, Theorem 1.1 on p. 1, proof on pp. 2–8.

**Statement.** There are absolute constants $\varepsilon>0$ and $N_0$
such that for each integer $N\ge N_0$ there is a set
$A\subseteq\{1,\ldots,N\}$ of size at least $(1/2+\varepsilon)N$
satisfying

$$
\frac1a\ne\sum_{i=1}^k\frac1{b_i}
$$

for every $k\ge2$ and pairwise distinct $a,b_1,\ldots,b_k\in A$.

**Construction.** Fix $L>2$ and write $\rho_L=\prod_{p<L}(1-1/p)$.
Call $n$ rough if it has no prime divisor below $L$. For $x\ge L$,
let $\Omega_L(n,x)$ count the prime factors of $n$ between $L$ and
$x$ inclusive, with multiplicity. The regularity test (2) is

$$
\Omega_L(n,x)\le A_0\log(\log x/\log L)+K\qquad(x\ge L).
$$

Take the rough integers in $(N/3,N/2)$ passing the test with
$(A_h,K_h)$ and the integers in $[\lceil N/2\rceil,N]$ passing it
with $(A_t,K_t)$. In a relation we would have $ak<N$, because at
most one denominator equals $N$. Thus $k=2$ and $a$ is a rough,
odd integer in the lower interval. Ordering the other denominators
as $b<c$ gives the unique parametrization

$$
a=trs,\quad b=tr(r+s),\quad c=ts(r+s),\quad (r,s)=1,\quad r<s<2r.
$$

Indeed dividing $b,c$ by their gcd gives $r,s$, and the gcd is a
multiple of $r+s$. The last inequality follows from $c/a<3$.
Both endpoints are even and hence in the top set.

**Counting conflicts.** At $x=r+s$ apply the tests for $a$ and $b$
with weights $q_h,q_t>1$. Put $\alpha=1/q_h$, $\beta=1/q_t$,
$\gamma=\alpha\beta$ and $\sigma=\alpha+\beta+\gamma$. In a block
$X\le r<2X$, $X\ge L$, Proposition 4.1 bounds the sum over rough
coprime $r,s$ with $r<s<2r$ of
$\gamma^{\Omega(r)}\alpha^{\Omega(s)}\beta^{\Omega_L(x,x)}$
by a constant times $X^2(\log X)^{\sigma-3}(\log L)^{1-\sigma}$.
Here $\Omega$ counts all prime factors with multiplicity.

The draft uses [[unit_fractions/breteche_tenenbaum_2024_mean_values_arithmetic_functions_application_sums_powers/theorem_3_1|de la Bretèche and Tenenbaum, Theorem 3.1]].
The review checks the boxes, class and local factors in the preprint.
For the three forms in two variables, (3·3) divides $3p-2$ by $p^2$.
The expansion of the truncated sum retains the prime cutoff.
The review also proves this block estimate directly by a weighted
sieve. For the sum over $t\le Y=N/(rx)$ it verifies a direct
deduction of Proposition 2.1. Displays (4)–(5) require $Y\ge L$.
Below $L$ there are no regularity failures and the only rough
integer is one.

For $M=A_h\log q_h+A_t\log q_t$ and $E=M+\sigma+\gamma-4<-1$,
summing the block bounds gives the number of triples

$$
E_N\ll q_h^{K_h}q_t^{K_t}\bigl(N(\log L)^{-2}+o_L(N)\bigr).
$$

Here the remainder divided by $N$ tends to zero at fixed $L$.
The parameters in (22) are $(A_h,z_h,q_h)=(1.0001,1.0001,2.48909)$,
$(A_t,z_t,q_t)=(1.16312,1.34305,1.34288)$ and $c=3.3912$, where
$c$ now denotes a constant. The
[[../wiki/problems/unit_fractions/E0301/claims/evidence/verify/whole_claim/_index|two arithmetic checks]]
prove the five strict margins in Table 1. The inequalities
$A_i\log z_i>z_i-1$ for $i=h,t$ control regularity failures,
$c\log q_t<1<c\log z_t$ controls the cost of the top threshold
and $E<-1$ gives summability.

**Deletion.** Fix $K_h$ large, then $L$ large, then
$K_t=\lceil c\log\log L\rceil$. For every sufficiently large $N$
there are at least $N\rho_L/12$ low integers, at most $N\rho_L/48$
omissions from the upper interval and at most $N\rho_L/48$ triples.
Deleting each low $a$ that occurs in a triple removes every relation.
This gives $\varepsilon=\rho_L/24$. The ratio $E_N/(N\rho_L)$ can
be made small in this order of choices. It need not tend to zero at
a fixed $L$.

**Bears on.** The gain above the $\lceil N/2\rceil$ members of
$(N/2,N]\cap\mathbb N$ is at least $\varepsilon N-1/2$. Thus in
[[../wiki/problems/unit_fractions/E0301/_index|Problem 301]]
one has $\liminf f(N)/N>1/2$. No limiting value is asserted.

**Read status.** Proof verified with the range and limit qualifications
in the [[../wiki/problems/unit_fractions/E0301/claims/evidence/verify/whole_claim/report|report]]
and [[../wiki/problems/unit_fractions/E0301/claims/evidence/verify/whole_claim/grade|grade]].
The external theorem's general proof, journal text, Tenenbaum's book
and the formal argument are outside this verification.
