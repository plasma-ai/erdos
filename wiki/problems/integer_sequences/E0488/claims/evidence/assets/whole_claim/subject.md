# Mathematical subject for Problem 488

Frozen 2026-12-22 00:53 UTC.

## wiki/problems/integer_sequences/E0488/_index.md

**Statement.** Let $A$ be a finite set and

$$
B=\{ n \geq 1 : a\mid n\textrm{ for some }a\in A\}.
$$

Is it true that, for every $m>n\geq \max(A)$,

$$
\frac{\lvert B\cap [1,m]\rvert }{m}< 2\frac{\lvert B\cap [1,n]\rvert}{n}?
$$

## wiki/problems/integer_sequences/E0488/claims/2026_09_05_gessel.md

**Claim excerpt.** The set is the $257$-smooth integers in $(T,256T]$ for $T=256^k$ at
a suitable scale $k$; the endpoints are $n=256T=\max A$ and $m=2TQ$, with $Q$
the product of the $53$ odd primes below $257$. The note bounds $\lvert
B\cap[1,n]\rvert=\lvert A\rvert$ above by a counting argument that guarantees
some $k<4096$ at which the smooth numbers grow slowly, bounds $\lvert
B\cap[1,m]\rvert$ below by exhibiting many distinct multiples of members of
$A$, and compares the two bounds; the inequality $3Q<16\varphi(Q)$ it uses
holds, since $\varphi(Q)/Q=0.2007\ldots$.

## Reconstruction of the counting argument

**Proof.** Call a positive integer smooth if all its prime factors are
strictly below 257. Write $s_j$ for the number of smooth integers in
$(2^j,2^{j+1}]$. Doubling shows $s_{j+1}\ge s_j$. Some $0\le k<4096$
has $s_{8k+7}\le(3/2)s_{8k}$. Otherwise iteration from $s_0=1$
gives $s_{32768}>(3/2)^{4096}>2^{2048}$. Every smooth integer up to
$2^{32769}$ is determined by 54 exponents in $[0,32769]$, giving at
most $32770^{54}<2^{864}$ possibilities.

Fix such a $k$, put $T=256^k$, let $A$ be all smooth integers in
$(T,256T]$, and set $n=256T=\max A$. A multiple of an element of $A$
up to $n$ has multiplier below 256, hence is smooth and belongs to $A$.
Thus $|B\cap[1,n]|=|A|\le12s_{8k}$ by summing the eight dyadic blocks.

Let $Q$ be the product of the 53 odd primes below 257 and $m=2TQ>n$.
Use all $au$ with $a$ smooth in $(T,2T]$, $1\le u\le Q$ and $(u,Q)=1$.
Each lies in $B\cap[1,m]$. In an equality $au=bv$ the odd prime factors
below 257 recover the entire odd part of $a$ and $b$, so $a/b$ is a
power of two. Both are in $(T,2T]$, forcing $a=b$, then $u=v$.
Consequently
$$
\frac{|B\cap[1,m]|}{m}\ge\frac{s_{8k}\varphi(Q)}{2TQ}>\frac{3s_{8k}}{32T}
\ge2\frac{|B\cap[1,n]|}{n}.
$$
For an exact check of $\varphi(Q)/Q>3/16$, group the primes in order
by six, with five in the final group. The successive upper endpoints
are $17,41,67,97,127,157,191,227,251$. For each group the product
$\prod (p-1)/p$ is bounded below by the respective entry of
$(361,803,893,928,946,958,966,971,979)$ divided by 1000. Multiplying gives
$199920751623771849605324544/10^{27}>3/16$.
