---
name: theory/number_theory/L296_reciprocal_prime_distance_sum_half/_proof
title: Proof that the reciprocal prime-distance sum is at least 1/2 - o(1)
desc: |
  Schoenfeld's bound, with the Riemann hypothesis a theorem, counts the primes
  below n at distances from sqrt(n) (log n)^3 to n/2; partial summation turns
  the counts into f(n) > 1/2 - 4 log log n / log n for every n >= e^20.
tags: []
sources:
- theory/number_theory/L296_reciprocal_prime_distance_sum_half/_index
created: 2026-11-25T12:00:41Z
updated: 2026-11-25T12:00:41Z
---

# Proof that the reciprocal prime-distance sum is at least 1/2 - o(1)

***

This proves the statement of
[[theory/number_theory/L296_reciprocal_prime_distance_sum_half/_index|L296]],
in the explicit form that every integer $n\ge e^{20}$ has

$$
f(n)>\frac12-\frac{4\log\log n}{\log n},
$$

so that $C=4$ and $n_0=\lceil e^{20}\rceil$ serve.

Throughout, $n$ is an integer, $p$ runs over primes, logarithms are natural,
and $L=\log n$. For real $x$, $\pi(x)$ is the number of primes $p\le x$. For
$n\ge2$, $f(n)=\sum_{p<n}\frac1{n-p}$, and for real $h\ge0$

$$
N(h)=\#\{p:\ n-h\le p\le n-1\},
$$

the number of primes $p<n$ with $n-p\le h$. It is a nondecreasing step
function of $h$ with finitely many jumps. Put

$$
H_0=\sqrt n\,L^3,\qquad E_n=\frac{\sqrt n\,L}{4\pi}.
$$

## 1. The input and its hypothesis

**The theorem.** Corollary 1 of L. Schoenfeld, *Sharper bounds for the
Chebyshev functions $\theta(x)$ and $\psi(x)$. II*, Math. Comp. 30 (1976),
337--360
([[../library/primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/corollary_1|its result page]]),
states that under the Riemann hypothesis

$$
|\pi(x)-\operatorname{li}(x)|<\frac1{8\pi}\sqrt x\log x
\qquad\text{for every real }x\ge2657.
\tag{1.1}
$$

The paper was not read here, and the corollary's page in it is not known.
The statement is read in two restatements that cite it, both with $<$ and
$x\ge2657$, $x$ a real variable: Axler, *Integers* 18 (2018), Paper A52,
display (3.4) in §3.1, citing "[33, Corollary 1]", where $\pi(x)$ is the
number of primes not exceeding $x$; and Chahal et al., display (1.8).
Büthe (arXiv:1410.7015v4, introduction) states the bound with $\le$ for
$x>2657$; the count $\pi(x)$ of his Section 7 gives a prime at $x$ itself
the weight $1/2$. Below, (1.1) is applied only at half-integers, where no
prime sits and the two counts agree. Only differences
$\operatorname{li}(y)-\operatorname{li}(x)=\int_x^y dt/\log t$ with
$2657\le x<y$ enter, so the lower limit chosen in the definition of
$\operatorname{li}$ does not matter.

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

## 2. Prime counts in backward intervals

*Let $n\ge5315$ and let $h$ be real with $1\le h\le n/2$. Then*

$$
\frac{h-1}{L}-E_n<N(h)<\frac{h}{L-2\log2}+E_n.
\tag{2.1}
$$

Let $m=\lfloor h\rfloor$, so $1\le m\le h<m+1$. Since $n-p$ is an integer, a
prime $p\le n-1$ has $n-p\le h$ exactly when $n-p\le m$, that is, when
$p\ge n-m$. So $N(h)$ counts the primes in $[n-m,n-1]$, which are the primes
in $(x_1,x_2]$ for

$$
x_1=n-m-\tfrac12,\qquad x_2=n-\tfrac12,
$$

and $N(h)=\pi(x_2)-\pi(x_1)$. Since $m\le n/2$, both points are at least
$n/2-1/2\ge2657$, and (1.1) applies at both:

$$
\Bigl|N(h)-\int_{x_1}^{x_2}\frac{dt}{\log t}\Bigr|
<\frac1{8\pi}\bigl(\sqrt{x_1}\log x_1+\sqrt{x_2}\log x_2\bigr)
<\frac{2\sqrt n\log n}{8\pi}=E_n ,
$$

because $t\mapsto\sqrt t\log t$ is increasing on $[1,\infty)$, its derivative
being $(\log t+2)/(2\sqrt t)>0$, and $x_1<x_2<n$. The interval $[x_1,x_2]$
has length $m$ and lies in $[n/4,n)$, since $n/2-1/2\ge n/4$; so
$L-2\log2\le\log t<L$ on it, and

$$
\frac mL\le\int_{x_1}^{x_2}\frac{dt}{\log t}\le\frac{m}{L-2\log2}.
$$

With $h-1<m\le h$, the two displays give (2.1).

## 3. Partial summation

*For real $0<a<b$,*

$$
\sum_{a<n-p\le b}\frac1{n-p}
=\frac{N(b)}b-\frac{N(a)}a+\int_a^b\frac{N(h)}{h^2}\,dh,
\tag{3.1}
$$

*the sum taken over the primes $p$ with $a<n-p\le b$.*

Each such $p$ has $d=n-p\in(a,b]$ and
$\frac1d=\frac1b+\int_a^b\mathbf 1[d\le h]\,\frac{dh}{h^2}$. Sum over these
finitely many primes. There are $N(b)-N(a)$ of them, and for
$a\le h\le b$ the number of them with $n-p\le h$ is $N(h)-N(a)$, so

$$
\sum_{a<n-p\le b}\frac1{n-p}
=\frac{N(b)-N(a)}b+\int_a^b\frac{N(h)-N(a)}{h^2}\,dh .
$$

Since $\int_a^bN(a)h^{-2}\,dh=N(a)\bigl(\frac1a-\frac1b\bigr)$, this is
(3.1).

## 4. The bound

Let $n\ge e^{20}$, so that $L\ge20$ and $n\ge5315$.

**The range.** $H_0<n/2$ says $2L^3<\sqrt n$, that is $g(L)>0$ for
$g(x)=\frac x2-3\log x-\log2$. The function $g$ is increasing for $x\ge6$,
since $g'(x)=\frac12-\frac3x$, and $g(20)=10-3\log20-\log2>10-9-0.7>0$,
because $\log20<3$ (as $e^3>20$) and $\log2<0.7$ (as $e^{0.7}>2$). Also
$H_0\ge1$. So (2.1) holds for every $h$ with $H_0\le h\le n/2$.

**Positivity.** Every term of $f(n)$ is positive, so $f(n)$ is at least the
sum of its terms over the primes with $H_0<n-p\le n/2$, which (3.1) with
$a=H_0$ and $b=n/2$ writes as

$$
S=\frac{N(n/2)}{n/2}-\frac{N(H_0)}{H_0}+\int_{H_0}^{n/2}\frac{N(h)}{h^2}\,dh .
$$

**The three terms.** The first is nonnegative. By (2.1) at $h=H_0$,

$$
\frac{N(H_0)}{H_0}<\frac1{L-2\log2}+\frac{E_n}{H_0}.
$$

By (2.1) on $[H_0,n/2]$, with
$\int_{H_0}^{n/2}h^{-2}\,dh=\frac1{H_0}-\frac2n\le\frac1{H_0}$ and
$\int_{H_0}^{n/2}\frac{h-1}{h^2}\,dh
=\log\frac n{2H_0}-\int_{H_0}^{n/2}h^{-2}\,dh$,

$$
\int_{H_0}^{n/2}\frac{N(h)}{h^2}\,dh
\ge\frac1L\int_{H_0}^{n/2}\frac{h-1}{h^2}\,dh-E_n\int_{H_0}^{n/2}\frac{dh}{h^2}
\ge\frac1L\Bigl(\log\frac n{2H_0}-\frac1{H_0}\Bigr)-\frac{E_n}{H_0}.
$$

**Assembling.** Here $\log\frac n{2H_0}=\frac L2-3\log L-\log2$,
$\frac{2E_n}{H_0}=\frac1{2\pi L^2}$ and $\frac1{LH_0}=\frac1{\sqrt n\,L^4}$.
So

$$
f(n)\ge S>\frac12-\frac{3\log L+\log2}{L}-\frac1{L-2\log2}
-\frac1{2\pi L^2}-\frac1{\sqrt n\,L^4}.
\tag{4.1}
$$

**The constant.** The subtracted terms of (4.1) other than
$\frac{3\log L}{L}$ add up to $B/L$, with

$$
B=\log2+\frac L{L-2\log2}+\frac1{2\pi L}+\frac1{\sqrt n\,L^3}
<0.7+1.08+0.01+0.01=1.8 .
$$

Indeed $\log2<0.7$; $\frac L{L-2\log2}=1+\frac{2\log2}{L-2\log2}
<1+\frac{1.4}{18.6}<1.08$, since $2\log2<1.4$ and $L-2\log2>18.6$;
$\frac1{2\pi L}\le\frac1{40\pi}<0.01$; and $\sqrt n\,L^3>e^{10}>2^{10}$, so
$\frac1{\sqrt n\,L^3}<2^{-10}<0.01$.
Since $\log L\ge\log20>2>1.8$, because $e^2<7.4<20$, we have
$3\log L+B<4\log L$, and (4.1) gives

$$
f(n)>\frac12-\frac{4\log\log n}{\log n}\qquad(n\ge e^{20}).
$$

This is the statement with $C=4$ and $n_0=\lceil e^{20}\rceil$. Since
$\log\log n/\log n\to0$ as $n\to\infty$, it follows that
$\liminf_{n\to\infty}f(n)\ge\frac12$. $\square$

The condition $n\ge e^{20}$ is used three times: for $n\ge5315$ in (2.1),
for $H_0<n/2$, and for the numerical bounds on $B$ and $\log L$.
