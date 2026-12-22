---
name: diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/full_problem
title: ErdosLewin.full_problem
desc: |
  Cresswell's combined Lean statement adds a finite congruence test and
  an infinite pairwise coprime family of locally represented exceptions
  to the density classification.
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T02:30:42Z
---

***

**Statement.** In
[[diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/_index|Cresswell's Lean project]],
[`Companion.lean`, line 1983 onward](https://github.com/ben-cresswell4-crypto/erdos-1110/blob/25c1ef556d896db530e0aec65791ab985abbfff1/Companion.lean#L1983),
take coprime natural numbers $p,q\ge2$. Let $R$ consist of all sums
of finite divisibility antichains in $\{p^iq^j:i,j\ge0\}$. Let $L$
consist of numbers congruent to some member of $R$ modulo every
positive integer, allowing a different witness for each modulus.

The natural densities of $R$ and its complement are $d$ and $1-d$
as in
[[diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/densities|ErdosLewin.densities]].
There is a
positive integer $A$ for which, setting $M=(pq)^A$, a natural number
$n$ prime to $pq$ belongs to $L$ exactly when it is congruent modulo
$M$ to a sum as above with all exponents bounded by

$$
i<A+(2A+1)\varphi(q^A),\qquad j<A+(2A+1)\varphi(p^A),
$$

where $\varphi$ is Euler's totient. For
$U=|\{n\in L:1\le n\le M,\ \gcd(n,pq)=1\}|$, the densities of $L$
and $L\setminus R$ among positive integers are
$e=Upq/(M(p-1)(q-1))>0$ and $e-d$, with $e=d$ exactly when $d>0$.

For $\{2,3\}$ every natural number lies in $R$. For each other pair
and every positive integer $D$, some infinite pairwise coprime set
$S\subseteq L\setminus R$ consists of integers $n>1$ coprime to $pqD$.
For every $n\in S$ and every positive modulus there are arbitrarily
large numbers in $R$ congruent to $n$ modulo that modulus.

**Proof.** The declaration combines `ErdosLewin.densities` with
`local_density`, `discrepancy`, `rebox` for the exponent bounds,
`Erdos1110.complete_23` and `families`.

**Read status.** Claims checked against the combined statement in
`Companion.lean`. Its final proof steps were read. The Palomar record
for the density theorem does not cover this declaration.

**Formalization.** On 22 December 2026 Plasma AI rebuilt `Companion.lean`
on Lean 4.36.0. Comparator accepted `ErdosLewin.full_problem` against the
[corpus statement](evidence/assets/comparator/Challenge.lean), which
imports only Mathlib. The
[[diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/evidence/verify/replay_receipt_2|kernel replay]]
checked all 42,188 constants in the proof's dependency closure and
compared 1,523 constants in the statement. The
[[diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/evidence/verify/statement_fidelity_2/grade|graded statement review]]
covers the whole Statement above, including the finite test, the two
local density formulas and the family for every $D>0$.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E1110/_index|Problem 1110]]
  asks for both the complementary density and the coprime family.
