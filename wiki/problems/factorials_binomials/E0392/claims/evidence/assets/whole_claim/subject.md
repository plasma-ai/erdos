# Written subject for Problem 392

Frozen 2026-12-22 00:54:48 UTC.

## Statement

wiki/problems/factorials_binomials/E0392/_index.md (Statement)

Let $A(n)$ denote the least value of $t$ such that

$$
n!=a_1\cdots a_t
$$

with $a_1\leq \cdots \leq a_t\leq n^2$. Is it true that

$$
A(n)=\frac{n}{2}-\frac{n}{2\log n}+o\left(\frac{n}{\log n}\right)?
$$

## Claim and scope

wiki/problems/factorials_binomials/E0392/claims/2026_01_03_tao.md (opening asymptotic and Submission note)

Review the positive integer factor asymptotic, including the variant with bound $n$, the Stirling lower bound and Stijn Cambie’s pairing. The written argument under review is the reconstruction below. The original sketch supplies context. The greedy decomposition is outside scope.

## Sketch

The context on lines 27–79 of the supplied text is the sketch quoted
in the Submission note of the claim page identified above.

## Quantitative reconstruction of the argument

For the least$t$ with $n!=\prod_{i=1}^t a_i$ and positive integers
$a_1\le\cdots\le a_t\le n^2$, is
$t=n/2-n/(2\log n)+o(n/\log n)$? Yes. Stirling gives the lower bound
$\log(n!)/(2\log n)$. For the upper bound first use factors at most $n$
and minimize waste $\sum\log(n/a_i)$.

Fix an integer $M\ge2$ and $\epsilon=M^{-2}$. Begin with $M$ copies of
each integer in $(n-n/M,n]$. Initial waste is $O(n/M)+O(1)$, with
absolute constants. For each prime power $p^j\le n$ the multiple count
differs from $\lfloor n/p^j\rfloor$ by at most $M+1$, by rounding.
Thus for primes $p\le\epsilon n$ the total number of excess or missing
prime copies is at most
$(M+1)(\pi(\epsilon n)+O(\sqrt n\log n))$ before filtering.

Delete all entries divisible by a prime $>\epsilon n$. At most
$M\pi(n)/\epsilon=O_M(n/\log n)$ entries disappear. For large $n$ each
has a single large prime and a cofactor $\le1/\epsilon$. Restore those
cofactors exactly, discarding ones and greedily packing the rest into
products at most $n$. Each closed product exceeds $\epsilon n$, except
possibly the last. Thus their waste is $O_M(n/\log n)+O(\log n)$.
Now small-prime counts are as before filtering. Correct their discrepancies
one copy at a time by dividing an existing factor or appending a prime.
Each costs at most $\log n$. By Chebyshev's upper bound this costs
$O(M\epsilon n)+o_M(n)$ with absolute leading constant for fixed $M$.
Append the large primes of $n!$ with multiplicity, at most
$\pi(n)/\epsilon$ copies costing at most $\log(1/\epsilon)$ each.
All factors are positive integers at most $n$ and the product is exact.

The minimum waste divided by $n$ therefore has limsup $O(1/M)$ for every
fixed $M$, hence is $o(1)$. The factor count is
$(\log(n!)+o(n))/\log n$. Pair factors, leave one singleton if needed,
and sort. The rounding cost is at most one, giving the required upper
bound. The cofactor packing makes the dependence on the two parameters
explicit and avoids charging $\log n$ for each deleted tiny prime.
