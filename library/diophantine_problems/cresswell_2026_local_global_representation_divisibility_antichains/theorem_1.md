---
name: diophantine_problems/cresswell_2026_local_global_representation_divisibility_antichains/theorem_1
title: Theorem 1 (Local representation)
desc: |
  Cresswell states a finite congruence test for integers prime to the bases
  and a positive rational density for the locally represented integers.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Statement.** In
[[diophantine_problems/cresswell_2026_local_global_representation_divisibility_antichains/_index|Cresswell's local and global preprint]],
Theorem 1 (p. 1), take coprime integers $p,q>1$. Let $R$ consist of the
sums of finite subsets of $\{p^iq^j:i,j\ge0\}$ whose elements are pairwise
nondividing, including the empty sum. Let $L$ consist of the positive
integers $n$ such that each modulus $m\ge1$ admits a $t\in R$ with
$t\equiv n\pmod m$. Write $d$ for the natural density of $R$.

There exists an integer $A\ge1$ depending only on the bases such that,
for $M=(pq)^A$ and $n\ge1$ coprime to $pq$, membership in $L$ is
equivalent to representation modulo $M$. Only finitely many exponent
pairs are needed for this test. With
$U=|\{n\in L:n\le M,\ \gcd(n,pq)=1\}|$, the natural densities satisfy

$$
\operatorname{dens}(L)=e=\frac{Upq}{M(p-1)(q-1)}>0,\qquad
\operatorname{dens}(L\setminus R)=e-d.
$$

Moreover $e=d$ if and only if $d>0$.

**Proof.** The lifting argument on pp. 2–3 adjusts powers at each base
and separates copies of an antichain to keep the terms incomparable.
Counting periodic classes prime to $pq$ and then allowing powers of both
bases gives the claimed density. The comparison uses the
[[diophantine_problems/cresswell_2026_density_sums_divisibility_antichains/theorem|density theorem]].

**Read status.** Claims checked against p. 1. Selected steps of the
lifting and counting arguments were read, without proof verification.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E1110/_index|Problem 1110]]
  asks about exact representation. The discrepancy counts exceptions
  that no congruence excludes.
