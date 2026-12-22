---
name: factorials_binomials/land_2026_carry_counting_approach_erdos_problem_727/theorem_1_1
title: "Theorem 1.1 on factorial divisibility for $k=3$"
desc: |
  A fixed progression in a quadratic family supplies infinitely many integers
  $n$ for which $((n+3)!)^2$ divides $(2n)!$.
created: 2026-12-22T06:33:18Z
updated: 2026-12-22T06:33:18Z
---

# Theorem 1.1 on factorial divisibility for $k=3$

***

**Source.** Johan Land, Theorem 1.1, p. 1 of the
[[factorials_binomials/land_2026_carry_counting_approach_erdos_problem_727/_index|6 September 2026 draft]].
The proof runs through §7 on p. 7.

## Statement

Put $f(t)=210t^2+391t+179$. There are fixed integers $Q\ge1$,
$0\le t_0<Q$ and $X_0\ge1$ such that for every integer $X\ge X_0$
at least $X/100$ integers $v\in[X,2X)$ give $n=f(t_0+Qv)$ satisfying

$$
((n+3)!)^2\mid(2n)!.
$$

These $n$ form an infinite set. The theorem also states that for
some $c_*>0$ and every sufficiently large $Z$, the number of positive
solutions through $Z$ is at least $c_*\sqrt Z$.

## Proof sketch for infinitude

Cancelling $(n!)^2$ leaves $((n+1)(n+2)(n+3))^2\mid\binom{2n}{n}$.
For each prime $p$, the valuation on the right counts carries in
base $p$ when doubling $n$. The three shifts factor as

$$
\begin{aligned}
f(t)+1&=(35t+36)(6t+5),\\
f(t)+2&=(t+1)(210t+181),\\
f(t)+3&=(15t+14)(14t+13).
\end{aligned}
$$

Section 2 chooses the progression to supply enough carries at
$p\le1000$. No larger prime divides two of the six factors. Excluding
parameters where a larger prime divides a factor twice leaves only
primes needing two carries. Each already gives one, since it divides
$n+j$ for some $1\le j\le3$.

For $1000<p\le X^{1/20}$, lifting counts the possible successive digits
that avoid another carry. In the intermediate ranges §5 fixes a factor
divisible by $p$ and estimates the joint distribution of the fractional
parts of $n/p^r$ for $2\le r\le J$. At fixed precision only finitely
many Fourier frequencies enter the approximation. The estimates
are uniform over the primes in each range for these frequencies.
This argument needs no independence of digits. Narrow strips around
the endpoints are counted separately.

For $p>X^{1/2+\eta}$, $\eta=10^{-6}$, the proportions of possible
failing unit classes for the six factors in order are
$1/6,0,0,1/3,0,1/3$. In the third case write $t+1=pm$.
Then $n/p^2=210m^2-29m/p-2/p^2$ lies just below an integer for
large $X$, forcing the second carry. Section 6 and Table 2 handle
the other five factors by congruences.

Combining the exclusions for square factors, small primes, intermediate
ranges, boundary strips and large primes gives a limiting upper
failure fraction strictly below

$$
\frac3{500}+\frac1{100}+\frac38+\frac1{100}+\frac7{12}
=\frac{2953}{3000}<\frac{99}{100}.
$$

This supplies the claimed successes on every sufficiently large
interval $[X,2X)$. The polynomial is strictly increasing on the
progression for positive $v$, so disjoint dyadic intervals give
distinct witnesses.

## Dependencies

Land's §3 uses the prime number theorem in fixed reduced classes
and for all primes. The NIST Digital Library of Mathematical Functions,
version 1.2.9 of 15 December 2026, gives the estimates in
[(27.12.8)](https://dlmf.nist.gov/27.12#E8) and
[(27.12.5)](https://dlmf.nist.gov/27.12#E5).
The principal value in [(6.2.8)](https://dlmf.nist.gov/6.2#E8) differs
from Land's logarithmic integral starting at $2$ by a constant.
The [[../wiki/problems/factorials_binomials/E0727/claims/evidence/verify/whole_claim/report|written review]]
checks the hypotheses and derives the prime sums. The class counts
use the fixed moduli $35,6,210,15,14$. The estimates with varying
prime powers in §5 come from the quadratic and linear sums there.

**Read status.** Proof verified for the application to infinitude at
$k=3$ in the written review and
[[../wiki/problems/factorials_binomials/E0727/claims/evidence/verify/whole_claim/grade|independent grade]]
of 22 December 2026 UTC. The readers checked the prime number theorem
at statement depth from the supplied extract. They checked the
progression bound and its application, with no separate verdict on
the count through $Z$ or on any formal proof.

## Bears on

- [[../wiki/problems/factorials_binomials/E0727/_index|Problem 727]]
  for $k=3$, and hence for $k=2$ by
  [[factorials_binomials/land_2026_carry_counting_approach_erdos_problem_727/corollary_1_2|Corollary 1.2]].
