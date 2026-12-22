# Counting minimal distinct covers up to a modulus cutoff

Colin Snyder submitted the [Star Fleet Math solution](https://www.starfleetmath.com/solutions/3ba934e6-6256-435e-bbd1-2a2ddc1ac5a7)
on 15 July 2026, crediting GPT-5.6 in a custom harness. The result
record dates from 12 July. The construction with pairs of earlier
primes and a separate closing prime is theirs. This written
reconstruction by Codex (GPT-6) gives its own choice of parameters,
elementary prime estimates and count. It uses no formal result.
The constant below is an existence bound, with no identification
with a particular constant in the [source bundle](https://www.starfleetmath.com/downloads/verify/erdos-1188/erdos-1188-solution.zip).

Let $F(x)$ count families covering all integers with distinct moduli
$2\le d\le x$, each class necessary, with residues taken modulo their
respective moduli. We show, for an absolute $D>0$ and all sufficiently
large real $x$, writing $b(x)=\lfloor\log_2(x+1)\rfloor+1$,

$$
2^{x/(2048D b(x)^4)}\le F(x)\le(x+2)^{x+1}.
$$

All unspecified logarithms are natural. Each modulus gives a choice
of absence or one of its residues, so the product of $d+1$ over
$2\le d\le x$ gives the upper bound even before imposing coverage
and minimality.

## A supply of small primes

Write $p_i$ for the $i$th prime, starting with $p_1=2$, and $\pi(y)$
for the number of primes up to $y$. For even integers $y\ge2$,

$$
\pi(y)\log y\ge y\log 2-\log(y+1).
$$

Indeed the largest binomial coefficient in row $y$ is the middle
one by the ratio of successive terms, so it is at least $2^y/(y+1)$.
Counting multiples of each power of $p$ in the factorials shows
that its exponent of $p$ is the sum over $k\ge1$ of
$\lfloor y/p^k\rfloor-2\lfloor (y/2)/p^k\rfloor$.
Each term is zero or one and vanishes for $p^k>y$. Thus the factor
from each prime is at most $y$.

Two consequences will be useful.

* $p_i-1\le 2^{i-1}$ for every $i$. For $i\le7$ use
  $2,3,5,7,11,13,17$. For $i\ge8$ apply the bound with
  $y=2^{i-1}$ to obtain $\pi(y)\ge(2^{i-1}-i)/(i-1)\ge i$,
  since $2^{i-1}\ge i^2$ at eight and doubling preserves this
  inequality thereafter.
* $p_{r+1}\le8r\log r$ for all sufficiently large integers $r$.
  Take $y=2\lfloor4r\log r\rfloor$. The lower bound for
  $\pi(y)/r$ tends to $8\log 2>1$ since $\log y/\log r\to1$.
  In particular, fixing a sufficiently large absolute $i_0$,
  $\binom{i-1}{2}\ge p_i-1$ whenever $i\ge i_0$, as
  $i\log i=o(i^2)$.

## The congruences

Let $m$ be a sufficiently large integer. Use base primes
$p_1,\ldots,p_m$ and closing prime $q=p_{m+1}$. Write
$h=\lceil6\sqrt{m\log m}\rceil$. Then $i_0<h<m/2$ and

$$
\binom h2\ge 16m\log m\ge 2q,
$$

since the left side divided by $m\log m$ tends to 18.

For each $i\le m$ and each nonzero residue $a$ modulo $p_i$,
choose a subset $J(i,a)$ of indices strictly below $i$.
For fixed $i$ these subsets must be distinct. Include one class
specified by

$$
u\equiv a\pmod{p_i},\qquad u\equiv0\pmod{p_j}\quad(j\in J(i,a)).
$$

For $i<i_0$ use any distinct subsets, available by the first
prime estimate. For $i_0\le i\le h$ use pairs of earlier indices,
available by the second. For $h<i\le m$ use pairs from
$\{1,\ldots,h\}$, with the choices to be counted below.

For every residue $c$ modulo $q$, including zero, choose a different
subset $K(c)$ of base indices. Use all $m$ singletons, assigning
$\{i\}$ to $c=i$ for $1\le i\le m$. These are distinct residues
since $q\ge m+2$. Assign the remaining residues distinct pairs from
$\{1,\ldots,h\}$, which has more than enough pairs. Include the class

$$
u\equiv c\pmod q,\qquad u\equiv0\pmod{p_j}\quad(j\in K(c)).
$$

Each specification gives one class modulo the product of the
indicated primes. Indeed, for product $M$ and each factor $p$,
$M/p$ is invertible modulo $p$ by coprimality. Multiplying it by
its inverse gives 1 at $p$ and 0 at the other factors, so linear
combinations realize all prescribed residues. Two realizations
differ by a multiple of every factor and hence of $M$. This also
realizes any full vector of base and closing residues.

The largest prime factor identifies $p_i$ or $q$ and the remaining
prime factors identify the subset. The injectivity within each
group therefore makes the moduli distinct. Every integer with a
nonzero base residue belongs to the class for its first such
index and that residue. When all base residues vanish the closing
class for its residue modulo $q$ applies.

For a class indexed by $(i,a)$ realize the vector with base residue
$a$ at $i$, zero at all other base indices and closing residue $i$.
Only this base class can apply, and it does apply. The only possible
closing class requires zero at $i$, so it fails. For a closing class
use all base residues zero and its own closing residue. This excludes
every other class. Thus removing even one class destroys coverage,
and the same holds for any proper subfamily.

## Moduli and number of choices

For $i<i_0$ the product of the first $i_0$ primes bounds the
modulus by an absolute constant. Every other class uses at most
two primes from the first $h$ in addition to its largest prime,
except for the closing classes using one singleton, which cost
at most $qp_m$. Thus the variable bounds are $qp_h^2$ and $q^2$.
For large $m$,

$$
p_h\le8h\log h\le56\sqrt{m\log m}\log m,\qquad q\le8m\log m.
$$

Consequently every modulus is at most $C m^2(\log m)^4$ with
$C=30000$, since $8\cdot56^2=25088$ and the constant bound for
the initial indices is eventually absorbed.

For each $i>h$ allocate two distinct candidate pairs to each of its
$p_i-1$ nonzero residues, with all candidates different within this
index. This is possible since $\binom h2\ge2q$. Fix the allocations
and all other choices. Each residue chooses independently between
its two candidates. Changing that choice removes a modulus no other
residue or index can use. Thus even the sets of moduli distinguish
all outcomes. The number of independent binary choices is

$$
\sum_{i=h+1}^m(p_i-1)\ge\sum_{i=h+1}^m i\ge m^2/4,
$$

using $p_i\ge i+1$ and $h<m/2$.

Finally, for any sufficiently large real $x$ take
$m=\lfloor\sqrt{x/C}/(\log x)^2\rfloor$. This tends to infinity
and $\log m\le\log x$, so the modulus bound is at most $x$.
The floor retains at least half the unrounded value. Hence

$$
\log_2 F(x)\ge m^2/4\ge\frac{x}{16C(\log x)^4}
\ge\frac{x}{2048C b(x)^4}
$$

because $b(x)>\log_2(x+1)>\log x$ for $x>1$. This proves the
bounds with $D=C$. Taking natural logs twice now puts
$\log\log F(x)$ between $\log x-4\log\log x+O(1)$ and
$\log x+\log\log x+O(1)$. Division by $\log x$ gives the limit 1,
equivalently $F(x)=\exp(x^{1+o(1)})$. These bounds leave open the
order of $\log F(x)$.
