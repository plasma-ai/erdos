# Mathematical subject

Frozen 2026-12-20T04:41:32Z.

## wiki/problems/factorials_binomials/E0393/_index.md

**Statement.** Let $f(n)$ denote the minimal $m\geq 1$ such that

$$
n! = a_1\cdots a_t
$$

with $a_1<\cdots <a_t=a_1+m$. What is the behaviour of $f(n)$?

## wiki/problems/factorials_binomials/E0393/claims/2026_12_18_hartley.md

**Claim.** Jonathan S. Hartley, *Resolving Brocard–Ramanujan and Erdős 393:
factorials near squares and products of nearby integers* (preprint, dated 17
December 2026), claims to determine the behavior of the $f(n)$ of
[[problems/factorials_binomials/E0393/_index|Problem 393]] with no unproved
hypothesis. For $n\ge2$, take the factors to be distinct positive integers.
The following list gives the paper's claims. The Lean targets cover only part
of the list.

- Theorem D: $f(n)=1$ exactly for $n\in\{2,3\}$, and $f(n)=2$ exactly for
  $n\in\{4,5,6,7\}$. The first part would answer Erdős and Graham's question:
  $n!$ is a product of two consecutive integers only for $n=2,3$.
- Theorem G: $f(n)\ne3$ and $f(n)\ne5$ for every $n$, and $f(n)=4$ only for
  $n=8$.
- Theorem F: $f(n)\to\infty$, with $f(n)\ge(1/23-o(1))\log n$.
- Theorem H: $f(n)\ge(0.0892-o(1))\,n$, and $f(n)>n/100$ for $n\ge10^{13}$.
- Theorem I: $f(n)=n-O(n^{1-c_1}\log n)$ with $c_1=0.13067/1.464$, so
  $f(n)/n\to1$; and $f(n)\ge0.98\,n$ for $n\ge10^{100}$.
- Theorem J(a): if $k\ge3$ and $k!$ divides $n+1$ with quotient $1$ or at least
  $k+1$, then $f(n)\le n-k$; so $n-f(n)$ is unbounded, and it is at least
  $(1+o(1))\log n/\log\log n$ for infinitely many $n$.
- Theorem J(b): $n-f(n)\le2\log_2n+\log_2\log_2n+1$ for all sufficiently large
  $n$.

With the factorization $n!=2\cdot3\cdots n$ this reads
$n-2\log_2n-\log_2\log_2n-1\le f(n)\le n-2$ for large $n$. The statements are
recorded from the paper on the library pages
[[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_d|theorem_d]],
[[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_f|theorem_f]],
[[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_i|theorem_i]]
and
[[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_j|theorem_j]].

**Covers.** The question "What is the behaviour of $f(n)$?" is read here as
asking for the leading asymptotic of $f$. The claim asserts it, $f(n)\sim n$,
decides when $f(n)=1$, and bounds the gap $n-f(n)$ on both sides, so it is
filed as an answer to the whole question. It leaves the order of the largest
gaps open: the paper states that $n-f(n)$ is unbounded and $O(\log n)$, and
conjectures (Conjecture 8.8) that it is $O(\log n/\log\log n)$. The result
page reports no numerical threshold for the paper's bound in Theorem J(b). The
Lean target gives a weaker bound. For each real $\delta>0$ there is a
threshold $N_\delta\ge2$ such that $n-f(n)\le(2+\delta)\log_2 n$ for all
$n\ge N_\delta$. With $n!=2\cdot3\cdots n$, this gives
$n-(2+\delta)\log_2 n\le f(n)\le n-2$ for all sufficiently large $n$.

## library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_d.md

## Statement

**Definition** (p. 3). For $n\ge2$, $f(n)$ is the least $m\ge1$ such that $n!$
is a product of distinct positive integers whose least and greatest differ by
$m$. This is the function of
[[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]]. The paper
writes the definition with integers and for $n\ge1$; no such product exists
for $n=1$.

**Theorem D** (p. 3) lists the two lowest levels of $f$. The value $1$ is
taken exactly at $n=2$ and $n=3$, and the value $2$ exactly at $n=4,5,6,7$;
so $f(n)\ge3$ from $n=8$ on.

It rests on three classifications stated on the same page:

- **Theorem A**: $n!+1=m^2$ with $n,m\ge0$ only for $(n,m)=(4,5)$, $(5,11)$,
  $(7,71)$
  ([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_a|result page]]).
- **Theorem B**: $n!=x(x+1)$ with $n,x\ge1$ only for $2!=1\cdot2$ and
  $3!=2\cdot3$.
- **Theorem C**: $n!=x(x+1)(x+2)$ with $n,x\ge1$ only for $3!=1\cdot2\cdot3$,
  $4!=2\cdot3\cdot4$, $5!=4\cdot5\cdot6$ and $6!=8\cdot9\cdot10$.

The level $f(n)=1$ is the question of Erdős and Graham whether a factorial is
the product of two consecutive integers infinitely often; Theorem B's answer
is no. **Theorem G** (p. 3) continues the list to level $5$: the values $3$
and $5$ are never taken, and the value $4$ only at $n=8$, so $f(n)\ge6$ from
$n=9$ on.

## library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_f.md

## Statement

Here $f(n)$ is, for $n\ge2$, the least $m\ge1$ such that $n!$ is a product of
distinct positive integers whose least and greatest differ by $m$ (p. 3, where
the paper writes integers and $n\ge1$), the function of
[[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]].

**Theorem F** (p. 3). Every fixed width is eventually excluded: for each $K$,
once $n$ is large enough $n!$ is not the product of two or more distinct
integers that fit in an interval of length $K$. So $f(n)\to\infty$, and the
rate stated is $f(n)\ge(1/23-o(1))\log n$.

**Proposition 8.1** (p. 10), on which it rests, is a height bound for three
terms. The weights are $\gamma_\pm(0)=0$, $\gamma_\pm(1)=-\tfrac12$,
$\gamma_+(k)=0.309(k-2)$ and $\gamma_-(k)=0.155(k-2)$ for $k\ge2$, and
$\kappa(0)=0$, $\kappa(k)=\min(0,k/3-1)$ for $k\ge1$. For pairwise coprime
positive integers with $u+d=v$, each prime gets a cost $c(p)$: $-3$ at $p=2$
and $p=3$, and $\gamma_+(v_p(u))+\gamma_-(v_p(v))+\kappa(v_p(d))$ at $p\ge5$.
The proposition bounds the total,

$$\sum_pc(p)\log p\le\max\bigl(\tfrac13\log v,\,10\bigr)+2.333,$$

and gives the same bound with $u$ and $v$ exchanged in the weights.

## library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_i.md

## Statement

Here $f(n)$ is, for $n\ge2$, the least $m\ge1$ such that $n!$ is a product of
distinct positive integers whose least and greatest differ by $m$ (p. 3, where
the paper writes integers and $n\ge1$), the function of
[[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]]. The
factorization $n!=2\cdot3\cdots n$ gives $f(n)\le n-2$ for $n\ge3$.

**Theorem H** (p. 3) is linear growth: $\liminf f(n)/n\ge c_0$, where
$c_0=0.13067/1.464$, a number just above $0.0892$. Its explicit clause is
$f(n)>n/100$ for every $n\ge10^{13}$.

**Theorem I** (p. 3) is the asymptotic. With $c_1=c_0$, the gap satisfies
$n-f(n)=O(n^{1-c_1}\log n)$, so $f(n)/n\to1$. Its explicit clause is
$f(n)\ge0.98\,n$ for every $n\ge10^{100}$.

**Proposition 8.3** (p. 13) is the count of powers of $2$ behind Theorem I.
For comparison, take integer endpoints $1\le a\le b$. If a set of integers in
$[a,b]$ has product $n!$, the stated bound is $b-a\ge n-s_2(n)-\log_2 b$,
where $s_2(n)$ counts binary ones. The Lean target `two_adic_window` gives
$b-a\ge n-s_2(n)-\lfloor\log_2 b\rfloor-2$.

## library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_j.md

## Statement

Here $f(n)$ is, for $n\ge2$, the least $m\ge1$ such that $n!$ is a product of
distinct positive integers whose least and greatest differ by $m$ (p. 3, where
the paper writes integers and $n\ge1$), the function of
[[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]].

**Theorem J** (pp. 3--4) bounds the gap $n-f(n)$ from both sides.

(a) *Large gaps occur.* Fix $k\ge3$ and write $n=k!\,r-1$. Then $f(n)\le n-k$
when $r=1$ and when $r\ge k+1$. The paper draws three consequences: the gap is
unbounded; along $n=k!-1$ it is at least $(1+o(1))\log n/\log\log n$; and for
each $k$ the $n$ whose gap is at least $k$ have lower density at least $1/k!$.

(b) *The gap is logarithmic* (p. 4). For all sufficiently large $n$,

$$n-f(n)\le2\log_2n+\log_2\log_2n+1,$$

so $f(n)=n-O(\log n)$. Part (b) also claims $b<n^2/7$ for sufficiently large
$n$ when $n!$ is a product of distinct integers in $[a,b]$ with $b-a\le n-2$.
Read this for products of at least two factors. Without that restriction the
singleton $\{n!\}$ in $[n!,n!]$ contradicts the claim. No supplied Lean target
states the location bound. No threshold for "sufficiently large" is given.

**Proposition 8.4** (p. 15), on which (b) rests. Take integer endpoints
$1\le a\le b$ and suppose $n!$ is the product of a set of integers in $[a,b]$.
Write $d=n-1-(b-a)$ for the saving over the trivial window and $j=b-n$. Then
$j\ge0$, and when $d\ge1$ the product of the $d$ consecutive integers
$j+1,\ldots,j+d$ divides $\binom bn$. For $d\ge0$, let $s_p(d)$ denote its
digit sum in base $p$. The stated bounds are
$d-s_p(d)\le(p-1)\lfloor\log_p b\rfloor$ for every prime $p$ and, at $p=2$,
$n-(b-a)\le\log_2 b+s_2(d)+1$.

The paper states no lower bound for $n-f(n)$ beyond $2$ that holds for all
large $n$, and conjectures (Conjecture 8.8, p. 17) that
$n-f(n)=O(\log n/\log\log n)$, which (a) would make sharp. It reports the
computed values $f(2^r)=2^r-2$ for $r=4$ and $6\le r\le14$ (Proposition 8.10,
p. 17) and conjectures that this holds for every $r\ge6$, so that
$\liminf(n-f(n))=2$ (Conjecture 8.11, p. 17).
