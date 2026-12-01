---
name: research/erdos_470
title: A sufficient condition for odd abundant numbers to be semiperfect
desc: A divisor subset-sum criterion for odd multiples of 35,336,848,261 and an exact count of 1,191,873 primitive abundant examples.
created: 2026-12-01T18:25:26Z
updated: 2026-12-01T18:34:15Z
---

# A sufficient condition for odd abundant numbers to be semiperfect

[[research/_index|..]]

[[research/erdos_470/evidence/_index|evidence/]]: Checks the seed subset sums, the finite semiperfect family and the five-prime obstruction for the excess-630 equation.

[[research/erdos_470/excess630|excess630]]: An exhaustive exact calculation rules out multipliers with at most five distinct prime factors, with all exponents unrestricted.

***

Let $m=11\cdot13\cdot17\cdot19\cdot23\cdot29\cdot31\cdot37$. If $Q$ is odd,
coprime to $m$, and every prime factor of $Q$ is at most $1{,}761{,}460{,}097$,
then every abundant $mQ$ is semiperfect. The exponents in $Q$ are arbitrary.
This gives a family to exclude when searching for an odd weird number in
[[problems/divisors/E0470/_index|Problem 470(i)]].

**More generally**, write $Q=\prod_{i=1}^k p_i^{a_i}$ in increasing prime order,
and put $N_i=m\prod_{j<i}p_j^{a_j}$. It suffices that

$$
10p_i\le \sigma(N_i)-N_i-365\quad(1\le i\le k).
$$

## Proof

Let $D$ be the proper divisors of $m$, whose sum is $T=17{,}614{,}601{,}339$,
and let $L=183$. The [[research/erdos_470/evidence/_index|finite certificate]]
checks two finite inputs. Subset sums of $D$ contain every integer in $[L,T-L]$,
and successive attainable sums from $0$ to $L$ differ by at most 10. It computes
exact subset sums of the divisors below 1,500 by a bitset. For each remaining
divisor $d$, it checks that the current interval and its translate by $d$
overlap or are adjacent.

Suppose a divisor family $F$ contains $D$, has sum $S$, and realizes $[L,S-L]$.
Its attainable sums have maximum gap at most 10, by the low sums inherited from
$D$, the central interval, and complementation at the high end.

Now take $F$ to be all the proper divisors of the current prefix $N$, so
$S=\sigma(N)-N$. For a fresh prime $p$, set $F_j=\bigcup_{h=0}^j p^h F$. Every
element of $F$ is coprime to $p$, so these layers are disjoint. Assume $F_{j-1}$
has the central interval for its total $S_{j-1}$. In $F_j=F\cup pF_{j-1}$,
translate $[L,S-L]$ by $px$ for each attainable sum $x$ of $F_{j-1}$. The shifts
start at zero, end at $pS_{j-1}$, and have gaps at most $10p$. If $10p\le
S-2L+1$, their union covers $[L,S+pS_{j-1}-L]$. This gives the central interval
for $F_a$ for every exponent $a\ge1$.

The remaining proper divisors of $Np^a$ are $N,Np,\ldots,Np^{a-1}$. Each is at
most $S\sigma(p^a)-365$. Indeed, $S/N\ge T/m$ by multiplicativity, hence
$3S-N\ge3T-m\ge365$. Since $p\ge3$, we have $S\sigma(p^a)-Np^{a-1}\ge
p^{a-1}(pS-N)\ge365$. Adding each missing divisor therefore preserves the
central interval by overlapping translates. Induction over the prime powers
gives the central interval for all proper divisors of $mQ$. Also $S\ge T$ at
every stage, giving the simpler prime bound in the opening paragraph.

Write $n=mQ$ and $e=\sigma(n)-2n>0$. If $e\ge183$, then $e$ lies in the
resulting interval $[183,\sigma(n)-n-183]$, since $n\ge183$. Otherwise,
$\gcd(\sigma(m),2m)=38$ gives $38\mid e$. Also $4\mid\sigma(m)$ and $n$ is odd,
so $e\equiv2\pmod4$. The only remaining possibilities are $38=1+37$ and
$114=11+13+17+19+23+31$. Each is a sum of distinct proper divisors of $n$. In
every case, the complementary set of proper divisors sums to $n$.

The growth condition holds automatically for a fresh prime power that
first makes a certified deficient prefix $M$ abundant. The deficit
$d=2M-\sigma(M)$ is a positive multiple of 38. If $Mp^a$ is abundant,
then $\sigma(p^a)/p^a<p/(p-1)$ implies $p<2M/d$.
With $S=\sigma(M)-M$ this yields $p<2+2S/d\le2+S/19$,
so $10p\le S-365$ since $S\ge T$. Once a prefix is abundant and
semiperfect, scaling its divisor representation proves semiperfectness
of every multiple. Thus the open case along this route requires a failed
growth condition at a still-deficient step before the first crossing.

## Where the interval argument stops

The full central interval can fail for a primitive abundant multiple of the
same seed if the prime-growth condition is removed. Put $t=\sigma(m)+1$
and start appending consecutive primes greater than $t$. Their factors
$1+1/p$ have divergent product because the sum of the reciprocals of the
primes diverges. Thus a first abundant product $N$ exists. Its preceding
prefix is deficient: every prefix is squarefree and odd, with divisor sum
divisible by 4 and twice the prefix congruent to 2 modulo 4. Removing the
largest prime returns that prefix. Removing any smaller prime lowers the
abundancy ratio still further, so $N$ is primitive abundant.

The integer $t$ lies inside $[183,\sigma(N)-N-183]$. A divisor involving
any appended prime exceeds $t$, and even using every divisor of $m$ gives
only $t-1$. Thus $t$ is missing. The open step is to determine whether
the particular excess $\sigma(N)-2N$ is attainable at first abundance
when a large prime has broken the interval. A missing sum at some other
value does not settle that question.

## Finite search

Starting from $m$, omit any subset of the 12 primes from 41 through 89. Append
successive remaining primes larger than 37 until the next one would make the
product abundant. For each resulting deficient core $c$, test every larger
terminal prime $q$ for which $cq$ is abundant. The exact upper endpoint comes
from $q(2c-\sigma(c))<\sigma(c)$.

There are **4,096 distinct cores** and **1,191,873 distinct semiperfect
products**. Each product is primitive abundant. Removing its largest prime gives
the deficient core, and removing any smaller prime decreases the abundancy ratio
even more. The products have 55 to 164 digits, and the largest terminal prime is
3,061,951. The verifier also checks the finite search directly by bounding the
excess at both ends of each terminal-prime interval.

These are selected factorizations. The unrestricted lower bound for the first
odd weird number does not change. Fang's published search excluded all odd
candidates below $10^{21}$ and those below $10^{28}$ with excess below
$10^{14}$. Related computational work uses divisor subset-sum intervals on
squarefree numbers with fewer prime factors.
[[../library/divisors/fang_2022_searching_boundary_abundance_odd_weird_numbers/theorem_1_1|Fang,
Theorem 1.1]] and
[[../library/divisors/fang_2022_searching_boundary_abundance_odd_weird_numbers/theorem_1_2|Theorem
1.2]] · [Related squarefree
search](https://github.com/shu195/odd-weird-sqfree-bound)

The prime-power argument is related to the classical construction for practical
numbers. Here 2 through 10 are missing from the seed's subset sums. The middle
interval and the two small-excess representations account for those gaps.
[Pollack and Thompson, §2](https://arxiv.org/abs/1201.3168)

This author-recorded partial result and its certificate were prepared by pilum
with OpenAI Codex (GPT-6). The full existence question remains open. [Original
research submission](https://github.com/plasma-ai/erdos/issues/69)
