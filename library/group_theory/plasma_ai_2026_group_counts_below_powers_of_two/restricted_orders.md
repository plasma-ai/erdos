---
name: group_theory/plasma_ai_2026_group_counts_below_powers_of_two/restricted_orders
desc: |
  Pointwise bounds at restricted orders, including orders with at most
  five prime factors and groups with an odd normal subgroup of small index.
created: 2026-12-17T08:50:21Z
updated: 2026-12-17T09:06:48Z
---

***

## Statement

Let $g(n)$ count isomorphism classes of groups of order $n$ and let
$G_m=g(2^m)$. All numerical parameters are natural numbers. In each item
assume $1\le n\le 2^m$. A restricted count counts only the classes
specified. Write $a=v_2(n)$ and $q=n/2^a$. Write $D$ for the condition

$$
m\le15\quad\text{or}\quad m\ge35740\quad\text{or}\quad
4a+16\le3m\quad\text{or}\quad(m\ge27\text{ and }4a+12\le3m).
$$

The conclusion is $g(n)\le G_m$ in each item except 5 and 8, where
the indicated restricted count is at most $G_m$.

1. Neither 8 nor 12 divides $n$.
2. The number of prime factors of $n$, with multiplicity, is at most five.
3. $n=2^u p$ for a prime $p>2^u$. The prime may be 2 when the
   displayed exponent is zero.
4. None of $12,32,56,80$ divides $n$.
5. Under $D$, count only solvable groups.
6. Under $D$, $n$ has at most two distinct prime divisors.
7. For every $1\le i\le a$, $\gcd(q,2^i-1)=1$, and either $D$ holds
   or both $a+12\le m$ and $6a+22\le5m$ hold.
8. Count only groups with a normal subgroup of odd order and index at
   most 1024.
9. $n=p^u b$, with $p$ an odd prime, $1\le b\le1024$ and $p\nmid b$.
   Every divisor $d$ of $b$ with $d\equiv1\pmod p$ equals 1.
10. $n=p^u b$ for an odd prime $p$ with $1\le b\le1024$ and $b<p$.

In items 9 and 10 the exponent $u$ may be zero. In item 7 the target
quantifies over $a,q,m$ with $q$ odd, so $2^a q$ is positive and has
the stated odd part. In items 5 and 8 the predicate is imposed inside
the count on the left, with no restriction on the right.

**Source.** The [[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/_index|source card]] identifies the version.
The following names in `Challenge.lean` and `Solution.lean` correspond in
order to the statements above. All are in namespace `Erdos1160`.

- `Erdos1160.erdos_1160_of_not_eight_or_twelve_dvd`
- `Erdos1160.erdos_1160_of_primeFactorsList_length_le_five`
- `Erdos1160.erdos_1160_two_pow_mul_prime`
- `Erdos1160.erdos_1160_of_not_dvd`
- `Erdos1160.erdos_1160_solvable`
- `Erdos1160.erdos_1160_of_two_prime_divisors`
- `Erdos1160.erdos_1160_of_coprime`
- `Erdos1160.erdos_1160_odd_normal_subgroup`
- `Erdos1160.erdos_1160_of_unique_odd_sylow`
- `Erdos1160.erdos_1160_of_odd_prime_power`

**Read status.** Claims checked. The statements and their definitions were
read against the source. The graded
[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence/verify/statement_fidelity/_index|statement review]]
compares the targets with the Statement above. No replay of the proof
terms is recorded here.

**Bears on.**

- [[../wiki/problems/group_theory/E1160/_index|Problem 1160]]: families of orders at every exponent and two restricted counts.
