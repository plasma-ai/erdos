---
name: arithmetic_functions/zhou_2026_finiteness_unitary_perfect_numbers/theorem_1
title: Zhou's Theorem 1
desc: |
  Zhou's five examples satisfy $\sigma^*(n)=2n$. The valuation
  bound in Remark 6.2 fails, leaving the classification unresolved.
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T05:22:13Z
---

***

**Source.**
[[arithmetic_functions/zhou_2026_finiteness_unitary_perfect_numbers/_index|Zhou]],
27 January English text, Section 1.2, Theorem 1.

**Statement.** Write $\sigma^*(n)=\prod_{p^e\parallel n}(1+p^e)$ for the
sum of unitary divisors. Zhou claims that the positive integers with
$\sigma^*(n)=2n$ are precisely $6,60,90,87360$ and

$$
2^{18}\cdot3\cdot5^4\cdot7\cdot11\cdot13\cdot19\cdot37
\cdot79\cdot109\cdot157\cdot313.
$$

**Read status.** Claims checked. The
[[../wiki/problems/arithmetic_functions/E1052/claims/evidence/verify/whole_claim/report|independent written review]]
of 22 December 2026 verifies all five memberships by exact arithmetic.
Its verdict on the classification and its application to finiteness
is **proof defective; statement unresolved**. The separate
[[../wiki/problems/arithmetic_functions/E1052/claims/evidence/verify/whole_claim/grade|grade]]
of **PASS** upholds that verdict.

## The test in Section 3

For $n=2^b m$ with $m$ odd put $N=2^b+1$. Since $(N,2^{b+1})=1$,
the exact test is

$$
m=Nk,\qquad \sigma^*(m)=2^{b+1}k.
$$

Theorem 3.5(A)–(C) gives necessary conditions. It requires $N\mid m$,
$v_2(\sigma^*(m))=b+1$ and, for each prime $r\mid m$ with $r\nmid N$,
some $q^a\parallel m$ with $r\mid q^a+1$. The full equation also
requires $v_r(\sigma^*(m))=v_r(k)$ at every odd prime $r$.

## Remark 6.2 at $b=19$

Here $N=524289=3\cdot174763$. Lemma 3.6.4 starts with the prime
factors of $N$ and repeatedly adjoins every odd prime factor of
$p+1$ for primes $p$ already present. Remark 6.2 stops at $43691$
and assigns a maximum valuation of 6 to this set. In fact,

$$
\begin{aligned}
174763+1&=4\cdot43691,\\
43691+1&=4\cdot3\cdot11\cdot331,\\
331+1&=4\cdot83,\\
83+1&=4\cdot3\cdot7.
\end{aligned}
$$

The resulting set is $\{3,174763,43691,11,331,83,7\}$. With all
exponents one, six successors contribute valuation 2 and $7+1$
contributes 3. The sum is $15>6$.

The review also tests the claimed obstruction to reaching 20.
Take

$$
k=43691\cdot11^2\cdot331\cdot83\cdot7\cdot61\cdot31,\qquad m=Nk.
$$

Replacing $11$ by $11^2$ changes the successor from $12$ to
$122=2\cdot61$. The additional successors are $62=2\cdot31$
and $32=2^5$. Thus the valuation becomes $15-2+1+1+5=20$.
Every prime in $k$ divides a successor, so (A)–(C) all hold. But

$$
\frac{\sigma^*(m)}{2^{20}}
=43691(3\cdot11\cdot331)\cdot83(3\cdot7)\cdot61\cdot31
=\frac{9k}{11}\ne k.
$$

The example defeats the valuation argument. It fails the exact
test and supplies no sixth unitary perfect number.

## Why the general exclusion remains unproved

Step G invokes the assertion for all $b\ge19$ to infer the range
$b\ge31$. Theorem 6.1 refers back to Corollary 3.6. Step H supplies
a congruence at shared primes but gives no contradiction for general
$b$. At a prime shared by $N$ and $k$ with exponents $u,v>0$,
the actual factor is $p^{u+v}+1$. Multiplying separate successor
factors gives $(p^u+1)(p^v+1)$, larger by $p^u+p^v$. Therefore
a proof for coprime $N,k$ needs a separate argument for shared
primes. The [[../wiki/problems/arithmetic_functions/E1052/claims/2026_01_27_zhou|layer 18 example]]
refutes the unrestricted implication in Lemma 3.6.6.

The review also finds errors in Sections 4 and 5. For instance,
the product of $1+1/p$ over the first $j$ odd primes gives the
maximum ratio for $j$ distinct odd prime factors. Several arguments
use it as a lower bound. The deduction of divisibility by $19$
from $37\mid m$ in Section 5.3 requires control of the exponent,
since $37^2+1\equiv2\pmod{19}$.

**Bears on.**
[[../wiki/problems/arithmetic_functions/E1052/_index|Problem 1052]] asks whether
only finitely many such integers exist. The proposed list would
imply that conclusion. The reviewed proof establishes neither
exhaustion nor an upper bound on $b$ across all solutions.
