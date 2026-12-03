---
name: theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/_proof
title: Proof of the count of large prime factors in (x, x + k]
desc: |
  For each cofactor a <= x/k, Schoenfeld's bound, with the Riemann hypothesis
  a theorem, counts the primes q > k with aq in (x, x + k]; once
  k >= x^(2/3+delta) the errors sum to o(k / log x), and the sum over the
  cofactors gives k log(log x / log k) + O(k / log x).
tags: []
sources:
- theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/_index
created: 2026-11-25T12:34:55Z
updated: 2026-11-25T14:35:41Z
---

***

This proves the statement of
[[theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/_index|L298]],
with $C(\delta)=2$ and $x_0(\delta)=(8/\delta)^{8/\delta}$ for every
$\delta\in(0,1/6)$.

Throughout, logarithms are natural and $p$ and $q$ denote primes. For an
integer $m\ge1$, $P(m)$ is its largest prime factor, with $P(1)=1$, and for an
integer $m\ge2$, $\omega(m)$ is the number of distinct primes dividing $m$. For
real $t$, $\pi(t)$ is the number of primes $p\le t$. For real $x>0$ and an
integer $k\ge1$ put

$$
N(x,k)=\#\{m\in\mathbb Z:\ x<m\le x+k,\ P(m)>k\},
$$

the count of the statement. Sections 2 to 7 prove the displayed estimate,
Section 8 proves (a) and Section 9 proves (b).

## 1. The input and its hypothesis

**The theorem.** Corollary 1 of L. Schoenfeld, *Sharper bounds for the
Chebyshev functions $\theta(x)$ and $\psi(x)$. II*, Math. Comp. 30 (1976),
337--360
([[../library/primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/corollary_1|its result page]]),
states that under the Riemann hypothesis

$$
|\pi(t)-\operatorname{li}(t)|<\frac1{8\pi}\sqrt t\log t
\qquad\text{for every real }t\ge2657.
\tag{1.1}
$$

The paper was not read here, and the corollary's page in it is not known.
The statement is read in two restatements that cite it, both with $<$ and
$t\ge2657$: Axler, *Integers* 18 (2018), Paper A52, display (3.4) in §3.1,
citing "[33, Corollary 1]", where $\pi(x)$ is "the number of primes not
exceeding $x$" and the inequality "holds for every $x\geq2{,}657$"; and
Chahal et al., display (1.8). Below, (1.1) is applied at real points that need
not be integers, in Axler's form. Only differences
$\operatorname{li}(v)-\operatorname{li}(u)=\int_u^v dt/\log t$ with
$2657\le u<v$ enter, so the lower limit chosen in the definition of
$\operatorname{li}$, which the two restatements choose differently, does not
matter.

**The hypothesis and its discharge.** The corollary assumes the Riemann
hypothesis, in Axler's words "Under the assumption that the Riemann
hypothesis is true" and in Chahal et al.'s "if the Riemann Hypothesis
holds"; Schoenfeld's own wording was not read. The Riemann hypothesis says
that every zero of $\zeta$ other than the trivial zeros $-2,-4,-6,\ldots$
has real part $1/2$. This is the Lean theorem `riemannHypothesis`
([[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]]), whose type is Mathlib's
`RiemannHypothesis`: every complex $s$ with $\zeta(s)=0$ that is not one of
$-2,-4,-6,\ldots$ and is not $1$ has $\operatorname{Re}s=1/2$. The exclusion
of $s=1$ only removes the pole, where Mathlib gives $\zeta$ a finite value.
The library accepts this theorem on the public verification records named
on its source card, and no other declaration of that development is used.
Hence (1.1) holds without hypothesis, and it is used in that form below.

**The form used.** For real $u,v$ with $2657\le u<v$, (1.1) at $u$ and at $v$
gives

$$
\Bigl|\pi(v)-\pi(u)-\int_u^v\frac{dt}{\log t}\Bigr|
<\frac1{8\pi}\bigl(\sqrt u\log u+\sqrt v\log v\bigr)
\le\frac1{4\pi}\sqrt v\log v ,
\tag{1.2}
$$

since $t\mapsto\sqrt t\log t$ is increasing on $[1,\infty)$, its derivative
being $(\log t+2)/(2\sqrt t)>0$. Here $\pi(v)-\pi(u)$ is the number of primes
in $(u,v]$.

Büthe (arXiv:1410.7015v4) states the bound in his introduction with $\le$ for
$x>2657$, and the $\pi(x)$ of his Section 7 gives a prime at $x$ itself the
weight $1/2$. If (1.1) is read in that form instead, then
$|\pi(t)-\operatorname{li}(t)|$ is at most the bound plus $\frac12$ for
$t>2657$, so (1.2) holds with $\le$ and with $1$ added to its right side for
$2657<u<v$. Below, $u>2657$ throughout, and Section 7 shows that the
conclusion survives this reading.

**Classical inputs.** Euclid's lemma; Mertens' theorem in the form
$\sum_{p\le t}1/p=\log\log t+M+r(t)$ with $|r(t)|\le c_M/\log t$ for
$t\ge2$, for absolute constants $M$ and $c_M$; Chebyshev's bound
$\pi(t)\le c_{\mathrm{Ch}}\,t/\log t$ for $t\ge2$, for an absolute constant
$c_{\mathrm{Ch}}$; and Dickman's function $\rho$, continuous on $[0,\infty)$,
with $\rho=1$ on $[0,1]$ and $u\rho'(u)=-\rho(u-1)$ for $u>1$, so that
$\rho'(u)=-1/u$ and $\rho(u)=1-\log u$ for $1\le u\le2$.

## 2. The constants

Fix $\delta\in(0,1/6)$ and put $x_0(\delta)=(8/\delta)^{8/\delta}$. *For every
real $x\ge x_0(\delta)$, with $L=\log x$,*

$$
L\ge12\qquad\text{and}\qquad x^\delta\ge18L^2 .
\tag{2.1}
$$

Put $w=\log(8/\delta)$ and $u_1=(8/\delta)w=\log x_0(\delta)$, so $L\ge u_1$.
Since $8/\delta>48>e^3$, because $e^3<2.72^3<20.2$, we have $w>3$ and
$u_1>48\cdot3=144\ge12$, the first inequality. The second says
$\phi(L)\ge0$ for $\phi(u)=\delta u-2\log u-\log18$. Here
$\phi'(u)=\delta-2/u\ge0$ for $u\ge2/\delta$, and $u_1\ge2/\delta$ since
$w\ge1/4$, so $\phi$ is nondecreasing on $[u_1,\infty)$. Since
$\log u_1=\log(8/\delta)+\log w=w+\log w$ and $\log w\le w-1$,

$$
\phi(u_1)=6w-2\log w-\log18\ge4w+2-\log18>14-3>0,
$$

using $w>3$ and $\log18<3$, the latter because $e^3>2.7^3=19.683>18$. So
$\phi(L)\ge\phi(u_1)>0$ for every $L\ge u_1$, which proves (2.1).

Let $x\ge x_0(\delta)$ be real and $k$ an integer with
$x^{2/3+\delta}\le k\le x^{1-\delta}$, and put $A=\lfloor x/k\rfloor$. By
(2.1):

- (2.2) $\log k\ge(\frac23+\delta)L\ge\frac23L\ge8$, so $k\ge e^8>2657$,
  since $e^8>2.7^8>2824$;
- (2.3) $k/x\le x^{-\delta}\le1/(18L^2)\le\frac12$, so $k^2/x\le kx^{-\delta}$;
- (2.4) $k^2\ge x^{4/3}=x\cdot x^{1/3}\ge e^4x\ge2x\ge x+k$, as $k\le x$;
- (2.5) $x/k\ge x^\delta\ge18L^2>1$, so $1\le A\le x/k$ and $A\le x$;
- (2.6) $\log2<1\le L/12$, so $\log(2x)\le\frac{13}{12}L$ and
  $1+L\le\frac{13}{12}L$.

## 3. The representation

*Every $m$ counted by $N(x,k)$ has exactly one prime factor $q>k$, and
$q^2\nmid m$. Consequently*

$$
N(x,k)=\sum_{1\le a<(x+k)/k}\#\{q:\ q>k,\ x/a<q\le(x+k)/a\}.
\tag{3.1}
$$

Let $x<m\le x+k$ with $P(m)>k$. Then $m\ge1$, and $P(m)$ is a prime factor
of $m$ above $k$. If primes $q_1,q_2>k$, equal or not, had $q_1q_2\mid m$,
then $m\ge q_1q_2\ge(k+1)^2>k^2\ge x+k\ge m$ by (2.4), which is impossible.
So $m$ has exactly one prime factor above $k$, namely $q=P(m)$, and
$q^2\nmid m$. Write $m=aq$ with $a\ge1$ an integer.

So $m\mapsto(a,q)$ maps the set counted by $N(x,k)$ into the set of pairs
$(a,q)$ with $a\ge1$ an integer, $q$ a prime above $k$ and $x<aq\le x+k$.
Conversely, for such a pair, $m=aq$ lies in $(x,x+k]$ and has the prime
factor $q>k$, so $P(m)>k$, and by uniqueness $q$ is the prime factor of $m$
above $k$, so $m$ maps to $(a,q)$. The map is therefore a bijection, and
$N(x,k)$ is the number of such pairs. For a pair, $ak<aq\le x+k$, so
$a<(x+k)/k$; grouping the pairs by $a$ gives (3.1).

## 4. The boundary cofactor

*The terms of (3.1) with $a>A$ add up to some $B$ with $0\le B\le k^2/x$.*

An integer $a>A=\lfloor x/k\rfloor$ has $a\ge A+1>x/k$. An integer $a$ with
$a<(x+k)/k=x/k+1<A+2$ has $a\le A+1$. So the only possible term is
$a=A+1$. For it, every prime $q$ counted has
$k<q\le(x+k)/a<(x+k)k/x=k+k^2/x$. The integers strictly between $k$ and
$k+t$, for an integer $k$ and real $t>0$, number $\lceil t\rceil-1<t$; with
$t=k^2/x$ this gives $B\le k^2/x$.

## 5. The cofactors up to x/k

*For $1\le a\le A$ the term of (3.1) is $I_a-D_a+E_a$, where
$I_a=\frac k{a\log(x/a)}$ and*

$$
0\le D_a\le\frac ka\cdot\frac{k/x}{(\log k)^2},\qquad
|E_a|<\frac1{4\pi}\sqrt{\frac{x+k}a}\,\log(x+k).
\tag{5.1}
$$

Let $1\le a\le A$. Then $x/a\ge x/A\ge k$ by (2.5), so every prime
$q>x/a$ exceeds $k$, and the term of (3.1) is $\pi((x+k)/a)-\pi(x/a)$, the
number of primes in $(x/a,(x+k)/a]$. By (2.2), $x/a\ge k>2657$, so (1.2)
applies with $u=x/a$ and $v=(x+k)/a$: the term is
$\int_{x/a}^{(x+k)/a}dt/\log t+E_a$ with
$|E_a|<\frac1{4\pi}\sqrt v\log v$, and $\log v\le\log(x+k)$ since $a\ge1$.

On $[x/a,(x+k)/a]$, $\log(x/a)\le\log t\le\log((x+k)/a)$, and both ends are
at least $\log k>0$. The interval has length $k/a$, so the integral lies
between $\frac ka/\log((x+k)/a)$ and $\frac ka/\log(x/a)=I_a$. Put
$D_a=I_a-\int_{x/a}^{(x+k)/a}dt/\log t\ge0$. Then

$$
D_a\le\frac ka\Bigl(\frac1{\log(x/a)}-\frac1{\log((x+k)/a)}\Bigr)
=\frac ka\cdot\frac{\log(1+k/x)}{\log(x/a)\,\log((x+k)/a)}
\le\frac ka\cdot\frac{k/x}{(\log k)^2},
$$

using $\log(1+s)\le s$ for $s\ge0$. This proves (5.1).

## 6. The sum over the cofactors

*With $S=\sum_{a=1}^{A}\frac1{a\log(x/a)}$, there are $\theta\in[0,1]$ and
$\eta$ with $0\le\eta<\frac{2k}{x\log k}$ such that*

$$
S=\log\frac{\log x}{\log k}-\eta+\frac\theta{\log x}.
\tag{6.1}
$$

Put $g(t)=1/(t\log(x/t))$ for $1\le t\le A$. The derivative of
$t\log(x/t)$ is $\log(x/t)-1\ge\log(x/A)-1\ge\log k-1>0$ there, by (2.5) and
(2.2), so $g$ is positive and decreasing on $[1,A]$. Hence
$g(a)\ge\int_a^{a+1}g$ for $1\le a\le A-1$ and $g(a)\le\int_{a-1}^ag$ for
$2\le a\le A$, and with $g(A)\ge0$,

$$
\int_1^Ag(t)\,dt\le S\le g(1)+\int_1^Ag(t)\,dt,\qquad g(1)=\frac1{\log x}.
$$

The substitution $s=\log(x/t)$, $ds=-dt/t$, gives
$\int_1^Ag=\int_{\log(x/A)}^{\log x}ds/s=\log\frac{\log x}{\log(x/A)}$.

From $x/k-1<A\le x/k$ and $x/k>1$,
$k\le x/A<\frac{x}{x/k-1}=\frac k{1-k/x}$. By (2.3), $0<k/x\le\frac12$, and
$-\log(1-s)=\sum_{j\ge1}s^j/j\le s/(1-s)\le2s$ for $0\le s\le\frac12$, so
$0\le\log(x/A)-\log k<2k/x$. Then

$$
\eta=\log\frac{\log(x/A)}{\log k}
=\log\Bigl(1+\frac{\log(x/A)-\log k}{\log k}\Bigr)
\in\Bigl[0,\frac{2k}{x\log k}\Bigr),
$$

and $\log\frac{\log x}{\log(x/A)}=\log\frac{\log x}{\log k}-\eta$, which with
the bounds on $S$ gives (6.1).

## 7. The bound

By (3.1), Sections 4 and 5, and (6.1),

$$
N(x,k)=B+\sum_{a=1}^A(I_a-D_a+E_a)
=k\log\frac{\log x}{\log k}+B-\sum_{a=1}^AD_a+\sum_{a=1}^AE_a-k\eta
+\frac{k\theta}{\log x},
$$

since $\sum_{a\le A}I_a=kS$. So, with $L=\log x$,

$$
\Bigl|N(x,k)-k\log\frac{\log x}{\log k}\Bigr|
\le B+\sum_{a=1}^AD_a+\sum_{a=1}^A|E_a|+k\eta+\frac kL .
\tag{7.1}
$$

Each of the first four terms is less than $k/(4L)$:

- *The boundary.* By Section 4, (2.3) and (2.1),
  $B\le kx^{-\delta}\le k/(18L^2)\le k/(216L)$, as $L\ge12$.
- *The integrals.* By (5.1),
  $\sum_{a\le A}D_a\le\frac{k^2/x}{(\log k)^2}\sum_{a\le A}\frac1a$. Here
  $\sum_{a\le A}1/a\le1+\int_1^Adt/t=1+\log A\le1+L\le\frac{13}{12}L$ by
  (2.5) and (2.6), and $(\log k)^2\ge\frac49L^2$ by (2.2). With (2.3) and
  (2.1), the sum is at most
  $kx^{-\delta}\cdot\frac94\cdot\frac{13}{12}\cdot\frac1L
  =\frac{39}{16}\cdot\frac{kx^{-\delta}}L\le\frac{39}{16\cdot18}\cdot
  \frac k{L^3}<\frac k{4L}$.
- *The prime counts.* By (5.1),
  $\sum_{a\le A}|E_a|<\frac1{4\pi}\sqrt{x+k}\,\log(x+k)\sum_{a\le A}a^{-1/2}$.
  Here $\sum_{a\le A}a^{-1/2}\le1+\int_1^At^{-1/2}dt=2\sqrt A-1<2\sqrt{x/k}$,
  $\sqrt{x+k}\le\sqrt{2x}$ and $\log(x+k)\le\log(2x)\le\frac{13}{12}L$ by
  (2.6). So the sum is less than
  $\frac{13\sqrt2}{24\pi}\cdot\frac{xL}{\sqrt k}
  <\frac14\cdot\frac{xL}{\sqrt k}$, since $13\sqrt2<13\cdot1.415<18.4$ and
  $24\pi>75.3>4\cdot18.4$. Since $k\ge x^{2/3+\delta}$,
  $k^{3/2}\ge x^{1+3\delta/2}\ge x^{1+\delta}$, so
  $x/\sqrt k=kx/k^{3/2}\le kx^{-\delta}$, and by (2.1) the sum is less than
  $\frac14kLx^{-\delta}\le\frac14\cdot\frac k{18L}<\frac k{4L}$.
- *The cofactor range.* By Section 6, (2.3), (2.2) and (2.1),
  $k\eta<\frac{2k^2}{x\log k}\le\frac{2kx^{-\delta}}{\frac23L}
  =\frac{3kx^{-\delta}}L\le\frac{3k}{18L^3}<\frac k{4L}$.

So (7.1) gives

$$
\Bigl|N(x,k)-k\log\frac{\log x}{\log k}\Bigr|<\frac{2k}{\log x}
\qquad\bigl(x\ge x_0(\delta),\ x^{2/3+\delta}\le k\le x^{1-\delta}\bigr),
\tag{7.2}
$$

the displayed estimate of the statement with $C(\delta)=2$ and
$x_0(\delta)=(8/\delta)^{8/\delta}$.

*Büthe's form.* If (1.2) is read with Büthe's count, which gives a prime at
the point itself the weight $1/2$, each $|E_a|$ grows by at most $1$, and
the third bullet by at most $A\le x/k\le x^{1/3-\delta}<x^{1/3}$. Since
$\delta<1/3$, $x^{1/3}>x^\delta\ge18L^2\ge4L$ by (2.1), so
$x^{1/3}<x^{2/3}/(4L)\le k/(4L)$, and (7.2) holds with $\frac94$ in place
of $2$. The statement holds under either reading.

## 8. Part (a)

Fix $\alpha\in(1,3/2)$. The hypothesis $n=k^{\alpha+o(1)}$ with $k\to\infty$
is read for a sequence of pairs $(n,k)=(n_j,k_j)$ of positive integers with
$k_j\to\infty$ and $\log n_j/\log k_j\to\alpha$ as $j\to\infty$; the
conclusion is $f(n_j,k_j)/k_j\to1-\rho(\alpha)$. Below, $(n,k)$ stands for
$(n_j,k_j)$. Put
$\delta=\frac12\min\bigl(\frac1\alpha-\frac23,\,1-\frac1\alpha\bigr)$. Since
$\frac23<\frac1\alpha<1$, $\delta>0$; and since the two quantities in the
minimum add up to $\frac13$, $\delta\le\frac1{12}<\frac16$. Moreover
$\frac23+2\delta\le\frac1\alpha\le1-2\delta$.

Since $\log n/\log k\to\alpha>1$ and $\log k\to\infty$, for all large $j$
$\log n\ge\log k$, so $n\to\infty$; and $\log k/\log n\to1/\alpha$. So for
all large $j$, $n\ge x_0(\delta)$ and $|\log k/\log n-1/\alpha|\le\delta$,
which gives $\frac23+\delta\le\log k/\log n\le1-\delta$, that is
$n^{2/3+\delta}\le k\le n^{1-\delta}$. For these $j$, (7.2) with $x=n$
applies. Since $f(n,k)=\#\{1\le i\le k:P(n+i)>k\}$ is the number of
integers $m=n+i$ in $(n,n+k]$ with $P(m)>k$, $f(n,k)=N(n,k)$, and

$$
\Bigl|\frac{f(n,k)}k-\log\frac{\log n}{\log k}\Bigr|<\frac2{\log n}\to0 .
$$

As $\log n/\log k\to\alpha$, $\log(\log n/\log k)\to\log\alpha$, which is
$1-\rho(\alpha)$ since $1<\alpha<2$ (Section 1). So
$f(n,k)=(1-\rho(\alpha)+o(1))k$. $\square$

## 9. Part (b)

Fix $\epsilon\in(0,1/3)$ and put $\delta=\epsilon/2\in(0,1/6)$, so that
$x_0(\delta)=(16/\epsilon)^{16/\epsilon}$. With the absolute constants of
Section 1, put

$$
C_1=3+\tfrac32c_{\mathrm{Ch}},\qquad C_2=1+3c_M,\qquad
N_0(\epsilon)=\max\bigl(2(16/\epsilon)^{16/\epsilon},\,e^{2C_2/\epsilon}\bigr).
$$

*For every integer $n\ge N_0(\epsilon)$ and every integer $k$ with
$n^{2/3+\epsilon}\le k\le n^{1-\epsilon}$,*

$$
\Bigl|\omega\Bigl(\binom nk\Bigr)-k\sum_{k<p<n}\frac1p\Bigr|
\le\frac{2(C_1+C_2)}\epsilon\cdot\frac1{\log n}\cdot k\sum_{k<p<n}\frac1p .
\tag{9.1}
$$

This is (b): $\omega(\binom nk)=(1+O_\epsilon(1/\log n))\,k\sum_{k<p<n}1/p$
as $n\to\infty$, uniformly in $k$ in that range. Let $n,k$ be as in (9.1),
put $\Lambda=\log n$ and $x=n-k$, so that $(x,x+k]$ holds the integers
$n-k+1,\ldots,n$.

**The range.** Since $n\ge2(16/\epsilon)^{16/\epsilon}$,
$n^\epsilon\ge(16/\epsilon)^{16}\ge4$. So $k\le n^{1-\epsilon}\le n/4$ and
$x\ge\frac34n\ge\frac n2\ge x_0(\delta)$; by (2.1), $\log x\ge12$, so
$\Lambda\ge12$. Next, $k\ge n^{2/3+\epsilon}\ge x^{2/3+\delta}$, as
$n\ge x\ge1$ and $\epsilon\ge\delta$. And
$x^{1-\delta}\ge(n/2)^{1-\delta}\ge\frac12n^{1-\delta}
=\frac12n^{\epsilon/2}\cdot n^{1-\epsilon}\ge n^{1-\epsilon}\ge k$, as
$n^{\epsilon/2}\ge2$. So (7.2) applies at $(x,k)$:
$|N(x,k)-k\log(\log x/\log k)|<2k/\log x$. Since
$\log(4/3)<\log2<1\le\Lambda/12$,
$\log x\ge\Lambda-\log\frac43\ge\frac{11}{12}\Lambda$ and
$\log(n-1)\ge\Lambda-\log2\ge\frac{11}{12}\Lambda$; and
$\log k\ge\frac23\Lambda$.

**From $\log x$ to $\log n$.** $0\le\log n-\log x=-\log(1-k/n)\le2k/n
\le2n^{-\epsilon}\le\frac12$, using $k/n\le\frac14$ and the bound of
Section 6. Since the derivative of $\log$ is at most $1/\log x$ on
$[\log x,\log n]$,
$0\le\log\log n-\log\log x\le\frac{1/2}{\log x}\le\frac6{11\Lambda}$. With
$2k/\log x\le\frac{24}{11}\cdot\frac k\Lambda$,

$$
\Bigl|N(x,k)-k\log\frac{\Lambda}{\log k}\Bigr|
\le\frac{24}{11}\cdot\frac k\Lambda+\frac6{11}\cdot\frac k\Lambda
<\frac{3k}\Lambda .
\tag{9.2}
$$

**The prime factors above $k$.** *They number exactly $N(x,k)$.* Since
$0\le k\le n$, $k!\binom nk=n(n-1)\cdots(n-k+1)$, the product of the members
of the block. Let $p>k$. Each of $1,\ldots,k$ is positive and less than
$p$, so $p\nmid k!$ by Euclid's lemma. Hence $p$ divides $\binom nk$ exactly
when it divides the product, that is, exactly when it divides a member of
the block. Two members differ by at most $k-1<p$, so $p$ divides at most
one of them. By Section 3 at $(x,k)$, which rests on (2.4), here
$k^2\ge x+k=n$, each member $m$ with $P(m)>k$ has exactly one prime factor
above $k$. So sending such an $m$ to that prime is a bijection from the
members counted by $N(x,k)$ onto the primes above $k$ that divide
$\binom nk$: it is injective
since no prime above $k$ divides two members, and onto since a prime
$p>k$ dividing $\binom nk$ divides a member $m$, which has $P(m)\ge p>k$ and
$p$ as its prime factor above $k$.

**The prime factors up to $k$.** They number at most
$\pi(k)\le c_{\mathrm{Ch}}k/\log k\le\frac32c_{\mathrm{Ch}}k/\Lambda$. With
(9.2),

$$
\Bigl|\omega\Bigl(\binom nk\Bigr)-k\log\frac\Lambda{\log k}\Bigr|
\le\frac{C_1k}\Lambda .
\tag{9.3}
$$

**Mertens.** Since $p<n$ means $p\le n-1$, and $k\ge2$, $n-1\ge2$,

$$
\sum_{k<p<n}\frac1p=\log\log(n-1)-\log\log k+r(n-1)-r(k).
$$

Here $|r(n-1)|\le c_M/\log(n-1)\le\frac{12}{11}c_M/\Lambda$,
$|r(k)|\le c_M/\log k\le\frac32c_M/\Lambda$, and
$0\le\log\Lambda-\log\log(n-1)\le\frac{\log n-\log(n-1)}{\log(n-1)}
\le\frac1{(n-1)\log(n-1)}\le\frac1\Lambda$, using
$\log\frac n{n-1}\le\frac1{n-1}$ and
$(n-1)\log(n-1)\ge2\cdot\frac{11}{12}\Lambda\ge\Lambda$. As
$\frac{12}{11}+\frac32<3$,

$$
\Bigl|\sum_{k<p<n}\frac1p-\log\frac\Lambda{\log k}\Bigr|\le\frac{C_2}\Lambda .
\tag{9.4}
$$

**Conclusion.** Since $k\le n^{1-\epsilon}$, $\log k\le(1-\epsilon)\Lambda$,
and $\log(\Lambda/\log k)\ge-\log(1-\epsilon)\ge\epsilon$. By (9.4) and
$\Lambda\ge2C_2/\epsilon$,
$\sum_{k<p<n}1/p\ge\epsilon-C_2/\Lambda\ge\epsilon/2$.
By (9.3) and (9.4),

$$
\Bigl|\omega\Bigl(\binom nk\Bigr)-k\sum_{k<p<n}\frac1p\Bigr|
\le\frac{(C_1+C_2)k}\Lambda
\le\frac{C_1+C_2}\Lambda\cdot\frac2\epsilon\cdot k\sum_{k<p<n}\frac1p ,
$$

which is (9.1). $\square$

"For all large" enters only through $x\ge x_0(\delta)$ in (7.2), through
"for all large $j$" in Section 8, where it needs $n\ge x_0(\delta)$ and
$n^{2/3+\delta}\le k\le n^{1-\delta}$, and through $n\ge N_0(\epsilon)$ in
Section 9.
