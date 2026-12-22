---
name: primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/theorem_1
title: "Theorem 1 on sparse shift avoidance"
desc: |
  For every fixed $K(X)=o(\log X)$ and all sufficiently large $X$,
  each list of at most $K(X)$ distinct integers in $[1,X]$ admits
  a prime in $(2X,3X]$ giving only composite differences.
created: 2026-12-22T05:33:55Z
updated: 2026-12-22T05:33:55Z
---

***

**Source.** [[primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/_index|Johan Land]],
[manuscript of 5 September 2026](https://github.com/beetree/math_erdos_1059/blob/fc55de6105bbfc6108e8e40aa784950d54c7c079/erdos_1059_full_proof.pdf),
Theorem 1 on p. 1, proved in §§2–5 on pp. 2–7.

## Statement

Fix a function $K$ with $K(X)/\log X\to0$. There exists $X_0(K)$
such that for every real $X\ge X_0(K)$ and every set
$H\subseteq[1,X]\cap\mathbb Z$ of size $k\le K(X)$, there is a
prime $p$ with $2X<p\le3X$ for which $p-h$ is composite for every
$h\in H$. The prime may depend on $H$.

## Proof sketch

The prime number theorem handles $k=0$. Otherwise put
$x=\log X$, $z=x^{100}$, $y=\exp(x/(\log x)^5)$ and $D=X^{1/100}$.
Let $P$ be the product of the primes $z<q\le y$ modulo which the
shifts have distinct nonzero residues. Every prime in $(2X,3X]$
is a unit modulo $P$. Call a shift $h$ uncovered at $p$ if
$\gcd(p-h,P)=1$.

Lemmas 1 and 2 construct a truncated divisor sum $R$ and a sum
$R_h$ on the other $k-1$ coordinates for each $h$. At any unit
where $h$ is uncovered, $R=R_h$. With uniform expectation over the
units, $A$ the second moment factor in (3) and $u=(\log x)^5/100$,

$$
\mathbb E R^2\sim A^k,\qquad
\mathbb E R_h^2\ll A^k(e^{-u}+(\log D/z)^2),\qquad A\ge1.
$$

The cutoff in the product of divisors costs a negligible fraction
of the main term because $k/\log D\to0$.

To pass to primes, let $F$ be $R$ or $R_h$, with $j=k$ or $k-1$
coordinates respectively. In the character expansion of $F^2$,
Lemma 3 bounds each nonconstant coefficient by $2A^j r^{-9/10}$,
where the conductor $r$ divides $P$ and $z<r\le D^2$. For each
prime $q\mid r$, deleting $q$ from a pair of tuples leaves at most
$j^2+2j$ ways to restore it. These count the choices of a coordinate
in either or both tuples. Each local factor costs at most $2/q$.
The remaining pairings are bounded by the absolute row sums in (10).

Lemma 4 uses (22) to sum over primitive characters. Removing prime
powers of exponent at least two gives (23) for $Q\le D^2=X^{1/50}$.
Summing over dyadic ranges of conductors costs
$O(A^j Xx^4z^{-9/10})=O(A^j Xx^{-86})$ in (21).

The weights $(\log p)R(p)^2$ on the primes in $(2X,3X]$ therefore
sum to $(1+o(1))XA^k$. The weighted mean number of uncovered shifts
is $O(k(e^{-u}+(\log D/z)^2+x^{-86}))=o(1)$. At some prime no
shift is uncovered. Each $p-h$ has a prime divisor at most $y$,
and $y<X<p-h$, so this divisor is proper.

**Dependencies.** The argument uses the prime number theorem,
Mertens estimates and the primitive-character inequality of
Akbary and Hambrook, [arXiv:1309.2730v2](https://arxiv.org/abs/1309.2730v2),
Theorem 1.2, (1.1) on p. 2. The weight $r/\varphi(r)$ there is at
least one. The maximum up to $3X$ covers both endpoints. Claims
checked for these inputs. Their proofs were outside scope.

**Read status.** Proof verified for the full statement in the
[[primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/evidence/verify/whole_claim/review|review]]
and [[primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026, including uniformity over the lists of shifts.

**Bears on.**

- [[../wiki/problems/primes/E1059/_index|Problem 1059]].
  The positive factorials through $m!$ form an admissible list in
  [[primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/corollary_1|Corollary 1]].
