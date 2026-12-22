# Mathematical subject for Problem 1201

Frozen 2026-12-22 00:54:37 UTC.

## Problem 1201, statement

**Statement (modified).** Is it true that for every $\epsilon,\eta>0$ there
exists a $k$ such that the lower density of $n$ for which

$$
P(n(n+1)\cdots(n+k))>n^{1-\epsilon}
$$

is at least $1-\eta$ (where $P(m)$ is the greatest prime divisor of $m$)?

## Claim and scope

For each $\epsilon>0$ let $B_L$ consist of positive integers $n$ with
$P^+(\prod_{j=0}^{L-1}(n+j))\le n^{1-\epsilon}$, taking $P^+(1)=1$.
The claim is $\lim_{L\to\infty}\overline d(B_L)=0$ for upper
asymptotic density, giving the requested lower density by complementation.
No existence of natural density for fixed $k$ is asserted.

Source: Chojecki, *A note on Erdős Problem #1201*, 30 April 2026,
§1 Theorem 1, §§2–3. The reconstruction uses inclusive sums throughout
and a prime reciprocal sum for the long average.

## Premises

Use Mertens' theorem $\sum_{p\le x}1/p=\log\log x+B+o(1)$ over primes
and the following result of Matomäki and Radziwiłł, *Multiplicative
functions in short intervals*, Annals of Mathematics 183 (2016).

**Theorem 1** (pp. 1015--1016). Let $f:\mathbb N\to[-1,1]$ be
multiplicative. There are absolute constants $C,C'>1$ such that for every
$2\le h\le X$ and every $\delta>0$ the inequality

$$
\Bigl|\frac1h\sum_{x\le n\le x+h}f(n)-\frac1X\sum_{X\le n\le 2X}f(n)\Bigr|
\le\delta+C'\,\frac{\log\log h}{\log h}
$$

holds for all integers $x\in[X,2X]$ except at most

$$
CX\Bigl(\frac{(\log h)^{1/3}}{\delta^2h^{\delta/25}}
+\frac{1}{\delta^2(\log X)^{1/50}}\Bigr)
$$

of them. The statement adds that one can take $C'=20000$ (p. 1016).

The constants do not depend on $f$, $h$, $\delta$ or $X$, so $h$,
$\delta$ and $f$ may vary with $X$; the paper stresses this uniformity
(p. 1016). The theorem concerns real-valued $f$ only; the paper notes that it
fails for complex-valued multiplicative functions such as $f(p)=p^{it}$
(p. 1019).

## Reconstructed proof

Decrease $\epsilon$ if necessary to have $0<\epsilon<1/2$. Take
$\beta=1-\epsilon/2$, $b=(1+\beta)/2$ and $d=\log(b/\beta)>0$.
On $[X,2X]$ use the completely multiplicative indicator $f_X$ of integers
whose prime factors are all at most $X^\beta$. Multiples in this interval
of primes $X^\beta<p\le X^b$ are disjoint since $X^{2\beta}>2X$ for
large $X$. Their number divided by $X$ is
$\sum 1/p+O(X^{b-1})=d+o(1)$ by Mertens' theorem on reciprocal primes.
Thus the long mean is at most $1-d+o(1)$.

Fix $\delta=d/4$ and then $h$ large enough that the theorem's
$C'\log\log h/\log h\le\delta$. Every bad $n\in[X,2X]$ for $k=h$
has $f_X=1$ throughout $[n,n+h]$ since
$(2X)^{1-\epsilon}<X^\beta$ eventually. Its short mean with the
printed divisor $h$ is at least one, so it is exceptional. The number
of such starts divided by $X$ is at most
$C(\log h)^{1/3}/(\delta^2h^{\delta/25})+o_X(1)$. Sum over the first
$J$ dyadic blocks below $N$, bounding the remainder by $N2^{-J}$.
Let $N$, then $J$, tend to infinity.
More precisely, apply the theorem for fixed integer $h$ and $X\ge h$.
Here bad means $n\in B_{h+1}$. A nonexceptional short mean is at most
$1-d+2\delta+o(1)<1$. Write $A_h=C(\log h)^{1/3}/(\delta^2h^{\delta/25})$.
Taking $X=N/2^j$ for $1\le j\le J$ gives
$\overline d(B_{h+1})\le A_h(1-2^{-J})+2^{-J}$ after the first limit.
Thus $\overline d(B_{h+1})\le A_h\to0$. The initial decrease of
$\epsilon$ only enlarges the bad set. Choose $k=h$ with $A_h\le\eta$.
The complement has lower density $1-\overline d(B_{k+1})\ge1-\eta$.
