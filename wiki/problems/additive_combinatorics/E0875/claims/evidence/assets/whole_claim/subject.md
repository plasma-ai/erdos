# Problem 875

Frozen 2026-12-22 at 04:35:35 UTC.
The line numbers below refer to the pages as read that day.
The review contract was `docs/verification.md`.
There are no native L-claim rows.

## wiki/problems/additive_combinatorics/E0875/_index.md (lines 24–45)

**Statement.** Let $A=\{a_1<a_2<\cdots\}\subset \mathbb{N}$ be an infinite set
such that the sets

$$
S_r = \{ a_1+\cdots +a_r : a_1<\cdots<a_r\in A\}
$$

are disjoint for distinct $r\geq 1$. How fast can such a sequence grow? How
small can $a_{n+1}-a_n$ be? In particular, for which $c$ is it possible that
$a_{n+1}-a_n\leq n^{c}$?

**Formulation.** The erdosproblems.com wording on 2026-09-18 (the page shows no
last-edited date). The condition is admissibility (the
sum of a finite subset determines its size), the infinite form of
[[problems/additive_combinatorics/E0874/_index|Problem 874]]. "How fast can such
a sequence grow" asks how slowly it can grow, that is how large its
counting function $A(x)=|A\cap[1,x]|$ can be; the gap questions ask for
the smallest possible consecutive differences, and the last one for the
exponents $c$ for which some admissible sequence has $a_{n+1}-a_n\le n^c$
for every $n\ge1$ or for all sufficiently large $n$. The wording leaves
this choice open. erdosproblems.com also quotes Erdős (1998) on the
related property $a_{n+1}/a_n\to1$.

## wiki/problems/additive_combinatorics/E0875/claims/2026_11_18_howe_huffman_kohlmeyer_kruer.md (lines 36–43)

**Claim.** For an infinite admissible sequence of positive integers let
$\Delta_n=a_{n+1}-a_n$. Howe, Huffman, Kohlmeyer and Kruer claim that
$\Delta_n\le n^c$ is attainable for all $n\ge1$ exactly when
$c\ge(5+\sqrt{17})/2$. They claim necessity even for $\Delta_n=O(n^c)$,
so this answers both readings of
[[problems/additive_combinatorics/E0875/_index|Problem 875]].
They also claim $2+2\sqrt2$ as the least $p$ permitting $a_n=O(n^p)$,
give the tradeoff for simultaneous bounds, and exclude $a_{n+1}/a_n\to1$.

## Written subject

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
[Sharp growth and gap exponents for admissible sequences](https://hexagonmath.org/pdf/2611.00581v1),
Hexagon 2611.00581v1, dated 17 November 2026. The supplied `howe.pdf`
included the definitions and constants on p. 1 and pp. 2–8. Historical
discussion and footnotes on p. 1 were omitted.

For $c_0=(5+\sqrt{17})/2$, $p_*=2+2\sqrt2$ and $P(c)=8c/(c-2)^2$,
Theorem 1.1 gives the pairs of real exponents attainable on a single
sequence. They satisfy either $c_0\le c\le p_*$ and $p\ge P(c)$ or
$c\ge p_*$ and $p\ge p_*$. The region is necessary for simultaneous
big-O bounds and attainable with both little-oh bounds and coefficient
one on every gap from the first. Both eventual and all-index inequalities
are in scope.

The other conclusions are the counting exponent and arbitrarily fast
growth on p. 2, the large gaps and ratio obstruction in Lemma 2.1,
and the divergence and lower logarithmic orders in §7. The comparison
with Wang and Yang [10] is historical. Section 7 proves its own tail bound.

## Restricted-sum premise

The supplied `sv.pdf` consisted of pp. 12–13, 16 and 31–32 of Endre
Szemerédi and Van Vu,
[Long arithmetic progressions in sumsets: Thresholds and Bounds](https://arxiv.org/pdf/math/0507539v2).
Theorem 7.1 on p. 31 gives positive constants $C,b$ for each fixed
integer $d\ge1$. For a positive integer $M$, a set of integers
$E\subseteq[1,M]$ and an integer $1\le\ell\le |E|/2$ with
$\ell^d |E|\ge CM$, the sums of exactly $\ell$ different elements of
$E$ contain a proper generalized arithmetic progression of some rank
$1\le r\le d$ and volume at least $b\ell^r|E|$. The review covers the
specialization at $d=5$ to opposite-pair differences in §4, the transfer
to sums of a fixed number of terms, and the distinction between volume
and cardinality.
