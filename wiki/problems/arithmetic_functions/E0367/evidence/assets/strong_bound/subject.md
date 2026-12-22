# Problem 367 · The quadratic bound

Frozen 2026-12-22T02:48:05Z.

## Statement and formulation

`wiki/problems/arithmetic_functions/E0367/_index.md`
(T. F. Bloom, [Problem 367](https://www.erdosproblems.com/367),
accessed 2026-09-04).

**Statement.** Let $B_2(n)$ be the $2$-full part of $n$ (that is, $B_2(n)=n/n'$
where $n'$ is the product of all primes that divide $n$ exactly once). Is it
true that, for every fixed $k\geq 1$,

$$
\prod_{n\leq m<n+k}B_2(m) \ll n^{2+o(1)}?
$$

Or perhaps even $\ll_k n^2$?

Take $n,k$ to be positive integers. For a prime $p$ write $v_p(m)$ for
its exponent in $m$. Thus

$$
B_2(m)=\prod_{p:\,v_p(m)\ge2}p^{v_p(m)},\qquad
D_k(n)=\prod_{i=0}^{k-1}B_2(n+i).
$$

The empty product is one. A positive integer $m$ is powerful if every
prime dividing it occurs to exponent at least two, so $B_2(m)=m$.
Part `strong_bound` asks whether for every fixed $k$ there is a finite
constant $A_k$ with $D_k(n)\le A_kn^2$ for all sufficiently large $n$.
Allowing the finite initial segment changes only the constant.

## Claim

`wiki/problems/arithmetic_functions/E0367/claims/2025_11_20_van_doorn.md`

For $k=1,2$ the bound holds with constant $2$. There is an absolute
$c>0$ and an infinite set of positive integers $n$ such that

$$
D_k(n)\ge D_3(n)>c\,n^2\log n \qquad\text{for every } k\ge3,
$$

where $\log$ is natural. Thus the quadratic bound fails for each
$k\ge3$. The question with exponent $2+o(1)$ lies outside this claim.

## Written argument

The construction and recurrence are from Wouter van Doorn
([post 1766](https://www.erdosproblems.com/forum/thread/367#post-1766)).
The proof of the required congruence is from Terence Tao, with Gemini
Deepthink ([post 1767](https://www.erdosproblems.com/forum/thread/367#post-1767)).
Both posts are dated 20 November 2025. The argument uses only elementary
integer arithmetic, the binomial theorem and logarithms.

Since $1\le B_2(m)\le m$, one has $D_k(n)\le n(n+1)\le 2n^2$ for
$1\le k\le2$ and $D_k(n)\ge D_3(n)$ for $k\ge3$.

Set $(x_0,y_0)=(1,0)$ and, for integers $j\ge0$, define

$$
(x_{j+1},y_{j+1})=(3x_j+8y_j,x_j+3y_j).
$$

These are integers, $x_j\ge1$ and $y_j\ge0$, and $y_j$ strictly
increases. In $R=\mathbb Z[\sqrt8]$ the element $\alpha=3+\sqrt8$
has inverse $3-\sqrt8$. Multiplication by $\alpha$ gives the recurrence,
so $\alpha^j=x_j+y_j\sqrt8$. Conjugation gives
$\alpha^{-j}=x_j-y_j\sqrt8$, hence $x_j^2-8y_j^2=1$.
For $j\ge1$ let $n_j=8y_j^2=x_j^2-1$. The factor $8$ gives the prime
$2$ exponent at least three and all odd prime divisors occur at least
twice. Also $n_j+1=x_j^2$ is a square. Thus both are powerful. Since
$2x_j=\alpha^j+\alpha^{-j}$, we have

$$
4(n_j+2)=4(x_j^2+1)=\alpha^{2j}+6+\alpha^{-2j}.
$$

Take $j_1=1$ and $j_{t+1}=5j_t+2$ for integers $t\ge1$. Then
$2j_{t+1}+1=5(2j_t+1)$, so $2j_t+1=s_t:=3\cdot5^{t-1}$.
For both signs,

$$
\alpha^{\pm3}=99\pm35\sqrt8=-1+5(20\pm7\sqrt8).
$$

If $\beta=-1+5^t u$ with $u\in R$ and $t\ge1$, the constant term of
$\beta^5$ is $-1$, the linear term in $u$ is $5^{t+1}u$, and every
higher term belongs to $5^{2t}R\subseteq5^{t+1}R$. Induction and
conjugation therefore give integers $a_t,b_t$ with

$$
\alpha^{\pm s_t}=-1+5^t(a_t\pm b_t\sqrt8).
$$

Substituting these identities into the formula for $n_j+2$ gives

$$
\begin{aligned}
4(n_{j_t}+2)
 &=\alpha^{-1}\alpha^{s_t}+6+\alpha\alpha^{-s_t}\\
 &=6-(\alpha^{-1}+\alpha)
   +5^t\big((3-\sqrt8)(a_t+b_t\sqrt8)
            +(3+\sqrt8)(a_t-b_t\sqrt8)\big)\\
 &=5^t(6a_t-16b_t).
\end{aligned}
$$

As $4$ is coprime to $5$, this proves $5^t\mid n_{j_t}+2$ in the
integers. Equivalently $x_{j_t}^2\equiv-1\pmod{5^t}$. For $t\ge2$
the entire power of $5$ dividing $n_{j_t}+2$ occurs in its $2$-full
part. Hence, at $n=n_{j_t}$,

$$
D_3(n)\ge n(n+1)5^t.
$$

Since $\alpha>1$ and $j_t\ge1$, we have $n<x_{j_t}^2<\alpha^{2j_t}$,
so

$$
\log n < (3\cdot5^{t-1}-1)\log\alpha
        < \tfrac35\,5^t\log\alpha .
$$

This gives the asserted strict lower bound with $c=5/(3\log\alpha)$.
Both $j_t$ and $y_j$ increase strictly through integers, so the $n_{j_t}$
are distinct and tend to infinity. The ratios $D_k(n_{j_t})/n_{j_t}^2$
therefore exceed any fixed constant eventually along this sequence for
each $k\ge3$.
