# Mathematical subject for Problem 1110

Frozen 2026-12-22 00:48 UTC.

Registry PALOMAR-2026-12-15-000016-v1, ben-cresswell4-crypto/erdos-1110 at 25c1ef556d896db530e0aec65791ab985abbfff1, archive member Challenge.lean.
Target ErdosLewin.densities.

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
