# Mathematical subject for Problem 1110

Frozen 2026-12-22 01:01 UTC.

# wiki/problems/diophantine_problems/E1110/_index.md

**Statement.** Let $p>q\geq 2$ be two coprime integers. We call $n$
representable if it is the sum of integers of the form $p^kq^l$, none of which
divide each other.

If $\{p,q\}\neq \{2,3\}$ then what can be said about the density of
non-representable numbers? Are there infinitely many coprime non-representable
numbers?

# wiki/problems/diophantine_problems/E1110/claims/2026_12_12_cresswell.md

**Claim.** For coprime integers $p,q>1$, let $R$ comprise the sums of
finite subsets of $\{p^iq^j:i,j\ge0\}$ in which no two distinct terms
divide one another. Ben Cresswell claims that the positive integers
outside $R$ have natural density $0$ for the unordered pairs
$\{2,3\},\{2,5\},\{3,5\}$, density $1/2,1/4,2/3$ for
$\{2,7\},\{2,9\},\{3,4\}$ respectively and density $1$ otherwise.

For each pair except $\{2,3\}$ and every positive integer $D$, he also
claims an infinite pairwise coprime set of integers $n>1$ outside $R$
with $\gcd(n,pqD)=1$. For each such $n$ and every fixed modulus $m>0$
there are arbitrarily large $t\in R$ congruent to $n$ modulo $m$.

# library/diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/densities.md

**Statement.** In
[[diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/_index|Cresswell's Lean project]],
[`Solution.lean`, lines 30–47](https://github.com/ben-cresswell4-crypto/erdos-1110/blob/25c1ef556d896db530e0aec65791ab985abbfff1/Solution.lean#L30),
let $p,q\ge2$ be coprime natural numbers. An integer is represented
if it is the sum of a finite subset of $\{p^iq^j:i,j\ge0\}$ that is an
antichain for divisibility. Among $1,\ldots,N$ the proportions of
represented and non-represented integers tend to $d$ and $1-d$,
respectively. The value of $d$ is $1$ for the unordered pairs
$\{2,3\},\{2,5\},\{3,5\}$, is $1/2,3/4,1/3$ for
$\{2,7\},\{2,9\},\{3,4\}$ respectively and is zero otherwise.

# library/diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/full_problem.md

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

## Comparison target

The corpus statement file `Challenge.lean` declares `ErdosLewin.full_problem`. Its SHA-256 digest is `ef7b22fc81f65f9a81459024b9efa81551f8d5e05eaa216bb2fa38f76bf1244a`.
