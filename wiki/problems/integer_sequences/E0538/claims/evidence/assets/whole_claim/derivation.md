# The fixed-cap order in Erdős Problem 538

## Statement

For an integer $N\ge2$, write $[N]=\{1,\ldots,N\}$, and let
$S(A)=\sum_{a\in A}1/a$ for $A\subseteq[N]$. Call $A$ admissible
for $r$ if for every integer $m$ there are at most $r$ pairs $(p,a)$
with $p$ prime, $a\in A$ and $pa=m$. For $r\ge2$ only $\lfloor r\rfloor$
matters. Put

$$
H_n=\sum_{i=1}^n\frac1i,\qquad
L=\lfloor\log_2 N\rfloor,\qquad
D=1+\lfloor\log_2 L\rfloor.
$$

Unsubscripted logs are natural. We prove both of the following.

1. If $A$ is admissible for $r\ge2$, then
   $S(A)\log\log(N+1)\le2r(1+\log(N^2))$.
2. There is an $A\subseteq[N]$ admissible for $2$ with
   $8192D\, S(A)\ge H_N$.

In particular the maximum for each fixed $r\ge2$ is
$\Theta_r(\log N/\log\log N)$ as $N\to\infty$. This is the
order question. We make no claim about the exact maximum or the
existence or value of a leading constant.

## Prime sums and the upper bound

Set $P_N=\sum_{p\le N}1/p$, summed over primes. Integration of $1/x$
gives $\log(n+1)\le H_n\le1+\log n$. By unique factorization,
expanding $\prod_{p\le N}\sum_{i=0}^N p^{-i}$ includes $1/n$ for
every $n\le N$ since no exponent can exceed $N$. Thus

$$
\log\log(N+1)\le\log H_N
\le\sum_{p\le N}\log\!\left(1+\frac1{p-1}\right)
\le\sum_{p\le N}\frac1{p-1}\le2P_N.
$$

Here each geometric sum was bounded by $p/(p-1)$ and
$\log(1+x)\le x$ for $x\ge0$. Grouping pairs by their product gives

$$
S(A)P_N
=\sum_{m=1}^{N^2}\frac{\#\{(p,a):p\le N\ \text{prime},
 a\in A,\ pa=m\}}{m}
\le rH_{N^2}.
$$

This proves the first bound. Restricting the primes to $p\le N$
here only decreases the count at any product.

For the construction we also need $P_N\le(5/2)D$. For $1\le j\le L$
write $u=2^j$. Each prime $u<p\le2u$ divides $\binom{2u}{u}$, since
it divides the numerator $(u+1)\cdots(2u)$ and not $u!$. The product
of all those primes is therefore at most $2^{2u}$. Each contributes
at least $j$ to the binary logarithm of the product, so there are
at most $2u/j$ such primes. Their reciprocal sum is at most $2/j$.
These blocks cover every odd prime up to $N$. Including 2 gives

$$
P_N\le\frac12+2H_L\le\frac12+2D\le\frac52D.
$$

Indeed, the integers from $1$ to $L$ lie in $D$ blocks of the form
$[2^i,2^{i+1})$, each contributing at most one to $H_L$.

## A family of color sets

Fix $k\ge2$ and put $d=k-1$, $M=2k^2$. We construct a family
$\mathcal F$ of $k$-subsets of $[M]$ with

$$
|\mathcal F|\ge\frac{1}{64k}\binom{M}{k},
\qquad
\#\{S\in\mathcal F:S\subseteq T\}\le2
\quad(T\subseteq[M],\ |T|=k+1).
$$

Take $q$ to be the least power of 3 at least $2k$. Then
$2k\le q<6k$ and $q\ge9$. There is a field $F$ of order $q$.
Indeed, split $X^q-X$ over an extension of the field of three
elements. To adjoin a root of an irreducible factor, take the
quotient of the polynomial ring by that factor. The Euclidean
algorithm gives an inverse for each nonzero class. Over the new
field, factor off the linear term and repeat on the remaining
polynomial until it splits. The derivative is $-1$, so there are
$q$ distinct roots. Raising to the power $q$ preserves addition by
iterated cubing and preserves multiplication. Its fixed elements
contain 0 and 1 and are closed under subtraction, multiplication
and nonzero inverses.
They form the required field.

Assign each $v\in[M]$ an independent uniform pair
$(x_v,c_v)\in F^d\times F$. For $U\subseteq[M]$ define its space of
relations and a symmetric bilinear form on $F^U$ by

$$
R_U=\left\{z\in F^U:\sum_{v\in U} z_v x_v=0\right\},\qquad
B_U(z,w)=\sum_{v\in U}c_v z_v w_v.
$$

Call a $k$-set $S$ favorable if its vectors span $F^d$, a nonzero
generator $z$ of the resulting relation line has all coordinates
nonzero and satisfies $B_S(z,z)=0$, and at least one $c_v$ on $S$
is nonzero. This definition is independent of the generator.
Select $S$ if it is favorable and for every $t\in[M]\setminus S$
the restriction of $B_{S\cup\{t\}}$ to the relation space is
nonzero as a bilinear form.

### At most two subsets

If a $(k+1)$-set $T$ contains a selected $S$, the vectors of $T$
span $F^d$, so $R_T$ has dimension two. Extending the relation
on $S$ by zero gives a line in $R_T$ whose nonzero vectors vanish
at exactly the omitted coordinate. Its vectors satisfy $B_T(z,z)=0$.
Different selected subsets omit different coordinates and hence
give distinct lines.

If three such lines existed, generators $z,w$ of the first two
would be a basis and a generator of the third would have form
$az+bw$ with $ab\ne0$. Evaluating $B_T$ on this vector twice gives
$2abB_T(z,w)=0$. In characteristic three this forces $B_T(z,w)=0$.
All entries of the restricted form in that basis are then zero,
contrary to the selection rule at $T$. This proves the bound for
every labeling.

### Probability of being favorable

Order a fixed $S$ arbitrarily, with last index $k$. If $S$ is
favorable, the first $d$ vectors are independent, since otherwise
there would be a nonzero relation vanishing at $k$. Conversely,
given an ordered basis $x_1,\ldots,x_d$, write

$$
x_k=\sum_{i=1}^d a_i x_i.
$$

The relation normalized to last coordinate 1 is $(-a_1,\ldots,-a_d,1)$.
It has full support precisely when each $a_i\ne0$. Its required
quadratic value is zero precisely when
$c_k=-\sum_{i=1}^d c_i a_i^2$. The nonzero condition on the $c$'s
now says that $(c_1,\ldots,c_d)$ is not the zero vector.

There are $\prod_{i=0}^{d-1}(q^d-q^i)$ ordered bases since the first
$i$ independent vectors span $q^i$ elements. For each basis there
are $(q-1)^d$ choices of the $a_i$ and $q^d-1$ choices of the first
$d$ coefficients $c_i$. These choices determine the labels, and the
labels recover them uniquely. Dividing their product by the number
$q^{(d+1)k}$ of assignments gives the probability

$$
\frac1q (1-1/q)^d
\left(\prod_{j=1}^d(1-q^{-j})\right)(1-q^{-d}).
$$

For numbers $b_i\in[0,1]$ the product of $1-b_i$ is at least
$1-\sum_i b_i$ by induction. Thus the three factors after $1/q$
are respectively at least $1-d/q\ge1/2$,
$1-1/(q-1)\ge3/4$ and $1-1/q\ge4/5$. In particular the probability
is at least $1/(4q)$.

### Extending one subset

Fix all the favorable labels on $S$. For a new index $t$, write
$x_t=\sum_{i=1}^d b_i x_i$. Its coordinate vector $b$ is uniform
on $F^d$ and independent of $c_t$. In the order $1,\ldots,d,k,t$,
a basis of the relation plane consists of

$$
z=(-a_1,\ldots,-a_d,1,0),\qquad
w=(-b_1,\ldots,-b_d,0,1).
$$

The form already vanishes on $(z,z)$. It vanishes on the whole plane
exactly when it also vanishes on $(z,w)$ and $(w,w)$, or equivalently

$$
\sum_{i=1}^d c_i a_i b_i=0,\qquad
c_t=-\sum_{i=1}^d c_i b_i^2.
$$

At least one $c_i a_i$ is nonzero. The first equation therefore
admits exactly $q^{d-1}$ vectors $b$, by solving for that coordinate.
For each, just one of the $q$ scalar choices works. This excludes a
fraction $q^{-2}$ of extensions, including when $d=1$. By a union
bound the chance of any exclusion is at most
$(M-k)/q^2\le1/2$ conditional on the fixed labels on $S$.

Consequently each $k$-set is selected with probability at least
$1/(8q)>1/(48k)$. The expected size of the selected family therefore
exceeds $\binom{M}{k}/(64k)$. Some labeling attains at least this
last bound, and the two-subset property holds for it. Fix such a
family $\mathcal F$.

## Transfer to weighted integers

Let $\Omega(n)$ count prime factors with multiplicity, with
$\Omega(1)=0$. For $k\ge0$ let $E_k$ consist of the squarefree
$n\in[N]$ with $\Omega(n)=k$. Each is identified by its set of $k$
distinct prime factors.

For a fixed $k\ge2$, color all primes up to $N$ independently and
uniformly in $[M]$. Keep $n\in E_k$ if its prime factors have distinct
colors and their set of colors belongs to $\mathcal F$. A collision
on this support has probability at most
$\binom{k}{2}/M=(k-1)/(4k)<1/2$. Given distinct colors, their unordered
set is uniform over all $k$-subsets, since each has $k!$ assignments
on this support. Thus each $n$ survives with probability at least
$1/(128k)$. By linearity of expectation some coloring yields a set
$A_k\subseteq E_k$ with

$$
S(A_k)\ge S(E_k)/(128k).
$$

This requires no independence between survival events for different
integers. If the layer is empty, take $A_k$ empty.

We check the cap for every coloring and every integer $m$. A
representation requires $m>0$. If $m$ is divisible by a prime
square $\ell^2$, then $m/p$ can be squarefree only for $p=\ell$.
There is at most one such pair. If $m$ has a prime factor above $N$,
it must likewise be the removed prime, so again there is at most one
pair.

It remains to consider squarefree $m$ with primes at most $N$.
A representation using $A_k$ forces $\Omega(m)=k+1$. It deletes
one of the $k+1$ prime factors and uniquely determines the quotient.
If their colors are all distinct, different deletions give different
$k$-subsets of this $(k+1)$-set of colors. At most two belong to
$\mathcal F$. Otherwise fix two primes of the same color. A deletion
leaving distinct colors must remove one of these two primes. Even if
both deletions give the same set of colors, there are at most two
pairs. Requiring the quotient to be at most $N$ can only reduce the
count.

Take $A_0=E_0=\{1\}$ and $A_1=E_1$, all primes up to $N$. The first
set allows at most one pair. For the second, a product of two primes
has at most two ordered factorizations into primes. The sets $A_k$
may be chosen separately in each layer. Their union over any finite
range of $k$ is admissible for 2 since every representation of a fixed
positive $m$ comes from the single layer $k=\Omega(m)-1$.

## Harmonic mass of the retained layers

Write $W=\sum_{k\ge0} S(E_k)$. Every positive integer $n$ decomposes
uniquely as $b^2 e$ with $e$ squarefree, by separating the parity of
each prime exponent. Thus

$$
H_N
=\sum_{b\le\sqrt N}\frac1{b^2}
  \sum_{\substack{e\le N/b^2\\ e\ \mathrm{squarefree}}}\frac1e
\le 2W,
$$

since for $b\ge2$ one has $b^{-2}\le1/(b-1)-1/b$.
Counting the distinct prime factors of each squarefree number gives

$$
\sum_{k\ge0} k S(E_k)
\le \sum_{p\le N}\sum_{\substack{n\le N\\p\mid n}}\frac1n
=\sum_{p\le N}\frac{H_{\lfloor N/p\rfloor}}p
\le H_N P_N.
$$

All these sums have only finitely many nonzero terms. With $K=16D$
the discarded layers have weight at most

$$
\sum_{k>K} S(E_k)\le\frac{H_N P_N}{K}
\le\frac{5}{32}H_N.
$$

Hence $\sum_{k=0}^K S(E_k)\ge(1/2-5/32)H_N\ge H_N/4$.
In every retained layer, including 0 and 1, we keep at least the
fraction $1/(128K)$. The disjoint union $A=\bigcup_{k=0}^K A_k$
is admissible for 2 and satisfies

$$
S(A)\ge\frac{H_N}{512K}=\frac{H_N}{8192D}.
$$

This proves the second bound. In particular it implies
$\log(N+1)\le4+8192D\, S(A)$.

There are finitely many admissible subsets and the empty set qualifies,
so a maximum exists. As $N\to\infty$, $L=\log N/\log 2+O(1)$ and
$D=\log\log N/\log 2+O(1)$. Since $H_N\ge\log(N+1)$, the construction
gives the asserted lower order for every fixed $r\ge2$. The first
bound gives the matching upper order since
$\log\log(N+1)\sim\log\log N$.

## Sources and scope

This is a written reconstruction by Plasma AI of the fixed-$r$
order claim of Colin Snyder, 15 July 2026. The construction with
isotropic relation lines, exclusion of extensions and transfer by
coloring is from the
[Star Fleet Math report](https://www.starfleetmath.com/solutions/c82e5d7a-dda9-411c-b02c-fc5b25e587c1)
on Problem 538, in the sections on safe isotropic kernels and the
return to integers. The upper bound is Erdős's weighted count in
*Problems and results on combinatorial number theory* (1973),
p. 124, (4.5).

The finite upper bound and the lower bound with additive 4 appear
in the
[Star Fleet Math source archive](https://www.starfleetmath.com/downloads/verify/erdos-538/erdos-538-solution.zip),
`verified_math/F-080_final-matching-order/Proof.lean`, dated
13 July 2026, in `erdos538_matching_order`. The archive paths are
relative to `erdos-538/`. Its supporting files under
`workspace/experiments/experiment_24_safe_kernel_arithmetic/lean/Research/`
include `Problem538.lean` for the representation convention,
`UpperAsymptotic.lean` for the Euler product estimate,
`PrimeHarmonicBound.lean` for dyadic grouping and
`LinearTruncation.lean` for the layer cutoff.

The report and archive links are unversioned, read on 22 December
2026 UTC. The source was consulted as text. This argument supplies
its own deductions, including the choice of field, the prime block
estimate via binomial coefficients and the retention of the two
smallest layers. It uses no formal verification result.
