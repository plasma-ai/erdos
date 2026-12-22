# A reconstruction of the uniqueness-prime argument

The method and the claimed lower bound are David Turturean's. His
September 23, 2026 public outline specifies totient identities for 54
linear forms, a multidimensional sieve with a rough auxiliary value
and a disjoint-fiber count. The details below reconstruct that route.
They do not purport to quote the unavailable September manuscript or
to check its individual steps. The maximal-divisor criterion is also
Lemma 2.3 of his May paper. We include its short proof.

For $d\ge1$ let $m_d$ be the least positive integer $u$ for which
$d\mid\varphi(u)$. Such a $u$ exists, for instance $d^2$.
For an odd prime $p$, put $M=p-1$. Then $m_M=p$ since $\varphi(p)=M$ and
$\varphi(u)<M$ for $1\le u\le M$ if $p>2$. We only use odd $p$.
Call $p$ a uniqueness prime if no other $d$ has $m_d=p$. Any such
other $d$ would divide $M$ properly, so would divide $M/r$ for some
prime $r\mid M$. Consequently $p$ is a uniqueness prime if and only if
$m_{M/r}<p$ for every prime $r\mid M$. Indeed $m_d\le m_{M/r}\le p$
when $d\mid M/r$, and each $M/r$ is itself a proper divisor.

## Totient identities

Set $a_i=36^i$ for $1\le i\le54$. For each $1\le h\le53$ and
$r\in\{2,3\}$ we construct $C=C(h,r)$ with
$$
\varphi(C)=36^h/r,\qquad C<36^h.
$$
Use the following triples $(e,f,q)$, with $q=1+2^e3^f$.

| $e$ | $f$ | $q$ |
| ---: | ---: | ---: |
| 1 | 1 | 7 |
| 2 | 2 | 37 |
| 4 | 3 | 433 |
| 8 | 0 | 257 |
| 16 | 0 | 65537 |
| 17 | 2 | 1179649 |
| 18 | 1 | 786433 |
| 19 | 3 | 14155777 |
| 20 | 3 | 28311553 |

The entries in the last column are distinct primes. For example the
following complete trial-division check uses Python integers.

```python
from math import isqrt

rows = [(1, 1, 7), (2, 2, 37), (4, 3, 433), (8, 0, 257), (16, 0, 65537),
        (17, 2, 1179649), (18, 1, 786433), (19, 3, 14155777), (20, 3, 28311553)]
for e, f, q in rows:
    assert q == 1 + 2**e * 3**f
    assert all(q % t for t in range(2, isqrt(q) + 1))
```

The first five $e$ values give all subset sums from 0 to 31.
Each next value is at most one more than the previous sum, so each
extends the interval without a gap. The final sum is 105.
Write $36^h/r=2^u3^v$. If $r=2$, $(u,v)=(2h-1,2h)$.
If $r=3$, $(u,v)=(2h,2h-1)$. In both cases $0\le u-1\le105$
and $u-1\le v$. Choose a subset of the rows with $e$ sum $u-1$.
Its $f$ sum $s$ is at most $u-1$ since each $f\le e$. Set
$$
C=3^{1+v-s}\prod_{\text{chosen rows}}q.
$$
The power of three is positive. Multiplicativity gives the required
totient. Moreover,
$$
\frac{C}{\varphi(C)}
\le \frac32\frac76\frac{37}{36}
       \left(\frac{257}{256}\right)^7 < 2.
$$
This uses the fact that all seven other primes are at least 257.
Thus $C<2\cdot36^h/r\le36^h$ even when $r=2$.

## From the sieve to uniqueness

Assume the following quantitative sieve conclusion. For all sufficiently
large $X$, at least $cX/(\log X)^{55}$ distinct integers $n\in[X,2X]$
have no prime factor at most $(\log X)^{60}$ and give two or more
primes among $a_i n+1$ for $1\le i\le54$. Here $c>0$ is fixed.
The 55 forms including $n$ are admissible. For 2 and 3 use the class
1. For every prime $\ell\ge5$ all $a_i$ are nonzero squares, so
the forbidden nonzero classes $-1/a_i$ occupy at most half the units.
The forms are pairwise nonproportional.

Choose one pair $i<j$ of prime values for each such $n$. Write
$q'=a_i n+1$ and $p=a_jn+1$. For $r=2,3$ use $h=j-i$ in the
construction. For large $X$, $q'$ is larger than every possible $C$,
so $\varphi(Cq')=\varphi(C)a_i n=M/r$. In addition
$$
p-Cq'=(36^h-C)a_i n+1-C>0
$$
for all sufficiently large $X$, uniformly in this finite set of choices.
Thus $m_{M/r}<p$ for both primes. Each $p$ arises from at most 54
different $n$, since $j$ determines $n$.

All remaining prime divisors $r$ of $M=a_jn$ divide $n$, so
$M/r\le2a_{54}X/(\log X)^{60}$. For any candidate $p$ failing
uniqueness there must be such a divisor with $m_{M/r}=p$. Assign one
of the corresponding positive integers $M/r$ to that prime. These
integers are distinct across different $p$ because $d\mapsto m_d$ is a
function. The number of failures is at most
$2a_{54}X/(\log X)^{60}=o(X/(\log X)^{55})$. We are left with
$\gg X/(\log X)^{55}$ distinct uniqueness primes at most
$2a_{54}X+1$. Substitution of $X=(Y-1)/(2a_{54})$ proves the
claimed lower bound $\gg Y/(\log Y)^{55}$ for every sufficiently large
$Y$. It also proves infinitude.
