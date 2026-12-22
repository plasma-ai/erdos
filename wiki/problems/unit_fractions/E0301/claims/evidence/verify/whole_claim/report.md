---
name: problems/unit_fractions/E0301/claims/evidence/verify/whole_claim/report
title: "Problem 301 — independent review of the positive-density lower bound"
desc: |
  Review for Problem 301. The result excludes the proposed half-density
  asymptotic.
created: 2026-12-22T04:50:11Z
updated: 2026-12-22T04:50:11Z
---

# Problem 301 — independent review of the positive-density lower bound

***

## Subject

- **Reviewer.** Independent mathematical reviewer (GPT-6), in a fresh context,
  with no role in constructing the claim or its proof. The charge was to
  refute the result or find an unsupported essential step.
- **Freeze.** 2026-12-22 04:33:26 UTC. The supplied `subject.md` extracts the
  Statement of `wiki/problems/unit_fractions/E0301/_index.md` and the Claim of
  `wiki/problems/unit_fractions/E0301/claims/2026_07_30_della_pietra.md`.
  Examination began on 2026-12-22 at 04:36 UTC.
- **Written proof.** *A positive-density improvement for all-length
  unit-fraction-free sets*, draft of 30 July 2026, Theorem 1.1 and §§1–7,
  `301.pdf` pp. 1–8 and references on original p. 10, from the
  [pinned manuscript](https://github.com/donalddellapietra/erdos-301-proof/blob/789c6f045dbc81da3811031247d186a7128dafce/erdos-301-positive-density-della-pietra.pdf).
  The same revision's `controls/verify-rough-third-excess.py` was supplied as
  `301.py.txt`. The other inputs were `breteche.pdf` and the analytic inputs
  in `subject.md`.
- **Scope.** All positive integer denominators, all finite lengths with
  mutually distinct entries, the eventual lower bound, and the two
  consequences for the half-interval question. The general estimation problem,
  any separate upper bound and finite sample experiments are excluded.
- **Independent evidence.** Mathematical derivations below and
  `check_window.py` beside this report. Run
  `nice -n 19 /usr/bin/python3 -I -B -S "$PWD/check_window.py"` from the
  directory containing the files. All seven rational parameters and all five
  comparison values are in the script. No other file is needed to rerun it.

## Independence and reading limits

I received an isolated assignment and the fixed extraction. I read the allowed
`verification.md`, `subject.md`, the specified pages of `301.pdf`,
`301.py.txt` as text, and all five supplied pages of `breteche.pdf`. I checked
the parameter code and its relation to the table. The other routines are
outside the mathematical verdict. I did not run any submitted code. The source
files remained unchanged. I saw no author work history, advocacy, prior
review, sibling verdict, excluded search result or other communication about
the mathematics. I did not follow links, consult other files or check the
changing repository. Attribution and historical priority beyond the supplied
sources are outside this reading.

## (a) Restatement and conventions

For every sufficiently large integer $N$, one can choose a subset of
$[1,N]\cap\mathbb N$ with at least $(1/2+\varepsilon)N$ members, for a single
absolute $\varepsilon>0$ independent of $N$. For every $k\ge2$ and every
choice of pairwise distinct members $a,b_1,\ldots,b_k$, the sum of the $1/b_i$
differs from $1/a$. A length-one equality already violates distinctness. An
empty sum cannot equal a positive reciprocal.

Take $L>2$, $\rho_L=\prod_{p<L}(1-1/p)$ and $P^-(1)=\infty$. Rough means
$P^-(n)\ge L$. With natural logarithms, regularity for $(L,A,K)$ with $A>1$,
$K\ge0$ means that for every real $x\ge L$ the total valuation $\Omega_L(n,x)$
over $L\le p\le x$ is at most $A\log(\log x/\log L)+K$. $\Omega$ counts all
factors with multiplicity. The low set $H_N$ consists of rough head-regular
integers in $(N/3,N/2)$. The top set $T_N$ consists of top-regular integers in
$[\lceil N/2\rceil,N]$. For suitable fixed parameters the asserted deletion
gives $\varepsilon=\rho_L/24$. The maximum $f(N)$ exists over finitely many
sets and inherits the lower bound. This excludes convergence of $f(N)/N$ to
$1/2$.

## First reduction — which relations must be counted?

For $k\ge2$, each summand is smaller than $1/a$. At most one $b_i$ can equal
$N$, so $1/a>k/N$. Thus $a>N/3$ eliminates even the boundary case $k=3$, and
$k=2$ needs $a<N/2$. Write $b<c$, $g=(b,c)$, $r=b/g$ and $s=c/g$. Then
$grs=a(r+s)$. Each of $r,s$ is coprime to $r+s$, giving
$t=g/(r+s)\in\mathbb N$ and uniquely

$$
a=trs,\qquad b=tr(r+s),\qquad c=ts(r+s).
$$

Substitution gives the equality back. The odd head forces all three factors
odd, so both endpoints are even and must be in $T_N$. Also $1+s/r=c/a<3$,
whence $r<s<2r$. This excludes $r=1$ by integrality. Roughness of $a$ passes
to each factor, allowing $t=1$ but forcing $r,s\ge L$. These deductions
include an endpoint equal to $N$ and both parities of $N$. Let $E_N$ count the
resulting triples with $a\in H_N$, $b,c\in T_N$, ordered by $b<c$.

## (c) Three weakest steps

### 1. Uniform one-variable estimates and the maximum over scales

The following elementary bounds suffice for all uses of Chebyshev and Mertens
here. For integer $m$, the primes in $(m,2m]$ divide $\binom{2m}m\le4^m$.
Summing over powers of two and rounding up gives $\sum_{p\le u}\log p\ll u$,
hence by dyadic grouping $\sum_{p\le u}(\log p)/p\ll\log u$ for $u\ge2$. The
product $P(u)=\prod_{p\le u}(1-1/p)^{-1}$ dominates the harmonic sum up to
$u$. Replacing $1/p$ by $p^{-1-1/\log u}$ changes $\log P$ by at most
$2\sum_{p\le u}(\log p)/(p\log u)=O(1)$ by the mean value bound and
$1-e^{-v}\le v$. The new product is bounded by
$\sum_{n\ge1}n^{-1-1/\log u}\le1+\log u$. Thus $P(u)\asymp\log u$, and
expansion of its logarithm gives $\sum_{p\le u}1/p=\log\log u+O(1)$. Including
or excluding a prime endpoint changes only bounded factors.

I verified the supplied replacement for Proposition 2.1. Let $g$ be
nonnegative multiplicative, with $\sum_{p\le v}g(p)\log p\le C_1v$ and
$\sum_{p,\nu\ge2}g(p^\nu)\log(p^\nu)/p^\nu\le C_2$, where the second sum runs
over all primes and exponents at least two. Put $H=\sum_{n\le Y}g(n)/n$. The
$\log(Y/n)$ contribution to $(\log Y)\sum_{n\le Y} g(n)$ is at most $YH$.
Expand $\log n$ by exact prime powers. Only after factoring $g(p^\nu m)$ for
$p\nmid m$ can we enlarge to all $m$. At $v=Y/m$ the prime term costs $C_1v$
and the higher powers cost at most $v C_2$ since $p^\nu\le v$. This proves the
bound $(1+C_1+C_2)YH$ for the combined sum. For $Y\ge2$ dominate $H$ by
$\prod_{p\le Y}(1+S_p)$ with $S_p=\sum_{\nu\ge1}g(p^\nu)/p^\nu$. Multiply by
$1/\log Y\ll P(Y)^{-1}$ and use $(1-1/p)(1+S_p)\le1-1/p+S_p$. For $1\le Y<2$
only the unit occurs. This establishes precisely the required product bound.

All the weights used here are multiplicative. Their prime values are bounded
by $2$. On primes with a possible weight $z^\nu>1$, $p\ge3$ and $z<2$. The
series of higher powers at such a prime is bounded by a constant times
$(\log p)/p^2$ by summing $\nu(z/p)^\nu$ from $\nu=2$, since $z/p\le2/3$. The
remaining weights are at most one and have the same bound. Both hypotheses are
uniform in the cutoffs.

For $Y\ge L$, put $D=\min(x,Y)$. In the $z^{\Omega_L(n,x)}$ sum the factor for
$L\le p\le D$ is $1-1/p+z/(p-z)=1+(z-1)/p+O_z(p^{-2})$. Other included primes
give $1+O(p^{-2})$ or exactly $1-1/p$ if excluded by roughness. This yields
the bound $O_z(Y(\log D/\log L)^{z-1})$, with an extra factor $\rho_L$ in the
rough case. **Range caveat.** Displays (4) and (5) require $Y\ge L$ as used.
Read without this restriction both fail at $Y=1$, where the unit contributes
one and the right sides vanish. For $Y<L$ every integer under consideration
has $\Omega_L=0$ at every scale. The proof separates this case before applying
those bounds to failures.

Take $1<z<2$. If $e^m\le\log x/\log L<e^{m+1}$ and regularity fails, at
$x'=L^{e^{m+1}}$ the count exceeds $Am+K$. The proportion of such integers
relative to $Y$ is at most a constant times
$z^{-K}e^{z-1}\exp(m(z-1-A\log z))$, multiplied by $\rho_L$ for the rough
version. This union bound sums for $A\log z>z-1$, uniformly even past $x'=Y$.

For the residual weight $0<\gamma<1$, the corresponding factor has linear term
$(\gamma-1)/p$. Thus for $Y\ge L$ the rough sum is

$$
\ll_\gamma Y(\log D)^{\gamma-1}(\log L)^{-\gamma}.
$$

For $Y\ge x$ this is the first term of (6). For $L\le Y<x$ it is bounded by a
constant times $Y(\log(3Y))^{\gamma-1}$. For $1\le Y<L$ only the unit is rough
and this latter bound still suffices. No estimate assumes that $Y$ always
exceeds the moving cutoff.

### 2. The actual three-form theorem and the prime densities

For fixed $q_h,q_t>1$ write $\alpha=1/q_h$, $\beta=1/q_t$,
$\gamma=\alpha\beta$ and $\sigma=\gamma+\alpha+\beta$. In de la Bretèche and
Tenenbaum, *Mean values of arithmetic functions and application to sums of
powers*, arXiv:2403.19320v6 (4 August 2025), pp. 3–4, §2 and Theorem 3.1, use
$k=3$, $t=2$ variables and $r=3$ irreducibles in the source's notation. The
forms $R,S,R+S$ are distinct primitive irreducibles. Their product is
$R^2S+RS^2$ of degree $g=3$ and coefficient norm one. The exponent matrix is
the identity, so $\widehat F=F$.

In (2·1) the two tuples must have coprime **products**. Under this condition
the gcd test between coordinates 1 and 2 factors because no cross-prime is
possible. The two roughness tests and all powers also factor. Hence

$$
 F(u,v,w)=1_{(u,v)=1}1_{P^-(u),P^-(v)\ge L}
             \gamma^{\Omega(u)}\alpha^{\Omega(v)}\beta^{\Omega_{\ge L}(w)}
$$

is multiplicative across these tuples and lies in $[0,1]$. It meets
$\mathcal M_3(1,1,\delta)$, extended by zero on a zero coordinate. No lower
bound on $F$ from the source's remark (iv) is required. In (3·1) take the
source's two exponents both $1/2$, $A=B=1$, $\delta=1/5000\le 1/4500$. Neither
these constants nor the source's threshold constant depends on $L$.

For $X\ge L$ let $m=\lceil X\rceil-1$. Both integer coordinates in (9) lie in
$(m,8m]$ since $m\ge X-1>X/2$. Cover by the nine Cartesian products of
$(2^im,2^{i+1}m]$ for $i=0,1,2$. In (3·3) use $x_j=2^{i+1}m$, $y_j=2^im$ per
coordinate. Then $x_j^{1/2}\le y_j\le x_j$ for large $X$, and
$x_*=\min x_j\ge c_0(\max x_j+1)^{1/2}$ eventually. The opening display of §3
uses forward intervals. The same boxes even fit that convention by taking
$x_j=y_j=2^im$. For bounded $X$ the trivial count works uniformly since
$2<L\le X$ and all logarithms in (9) stay bounded away from zero.

Precisely, (3·3)–(3·4) bound the box sum by a constant times

$$
 y_1y_2\prod_{3<p\le x_*}\left(1-\frac{\rho_Q^+(p)}{p^2}\right)
 \sum_{d_1d_2d_3\le x_1+x_2}
 F(\mathbf d)\frac{\rho^\#_{\mathbf R}(\mathbf d)}{K(\mathbf d)^2}.
$$

Here $s\mathbf x=x_1+x_2$ by §2. The uniform constant depends at most on $g$
and the fixed source exponents and class bounds. The root lines have $p$
points each and meet only at the origin, giving $3p-2$ roots and a product
$\ll(\log X)^{-3}$.

In (2·5)–(2·7), $K=\operatorname{lcm}_j(d_j\operatorname{rad}(d_j))$. For any
prime dividing the product of the $d_j$, **every** quotient of the
corresponding form by $d_j$ must be a unit at that prime. Thus at a prime
present in the tuple the valuations are prescribed even on the zero axes. Two
positive valuations force three and hence $F=0$. At $(e,0,0)$ with $e\ge1$,
the density modulo $p^{e+1}$ is $p^{-e}(1-1/p)$ for the exact first valuation
times $1-1/p$ for a unit $S$, which makes $R+S$ a unit. Swapping variables or
using $(R+S,S)$, a unimodular change, proves this for every axis including at
$2$. The all-zero tuple contributes one since this prime imposes no condition.

The Chinese remainder theorem gives multiplicativity. Positivity permits
removing the product constraint while keeping **only primes up to $x_1+x_2$**.
An unrestricted product over all primes would diverge. For $p<L$ only the
third axis survives and the factor is
$1+(1-1/p)^2/(p-1)=1+1/p-1/p^2$.
For $p\ge L$ the factor is

$$
 1+(1-1/p)^2\sum_{w\in(\gamma,\alpha,\beta)}\frac{w}{p-w}
 =1+\frac{\sigma}{p}+O(p^{-2}),
$$

where the sum counts three entries even if some coincide. The small primes 2
and 3 cost uniformly bounded factors, including when 3 changes sides. Since
$x_*,x_1+x_2\asymp X$, the sum is $\ll(\log L)(\log X/\log L)^\sigma$. This
proves the asserted block bound
$X^2(\log X)^{\sigma-3}(\log L)^{1-\sigma}$
up to a uniform factor. The coprimality condition stays in the weight through
the whole argument.

### 3. Composing the weights and summing the terminal range

Put $x=r+s$, $M=A_h\log q_h+A_t\log q_t$ and $B_K=q_h^{K_h}q_t^{K_t}$. At
scale $x$, rough $r,s$ have all factors counted. Additivity holds even if $t$
and the other factors overlap. The head uses $t,r,s$ and the smaller endpoint
uses $t,r,x$. Each regularity test is dominated by
$q^{K+A\log(\log x/\log L)-\Omega_L(n,x)}$ since it is at least one on success
and positive otherwise. Multiplying gives

$$
 B_K(\log x/\log L)^M\gamma^{\Omega_L(t,x)}F(r,s,x)
$$

on the rough coprime domain. Here $\Omega_{\ge L}(x)=\Omega_L(x,x)$. Dropping
regularity of the larger endpoint, lower interval conditions and the stronger
upper cutoff from $c$ can only increase the count. Retain $Y=N/(rx)\ge1$ from
$b\le N$.

Take $X=2^jL$, $j\ge0$, $X\le r<2X$. Then $2X<x<6X$ and $2X^2<rx<12X^2$.
Restrict to nonempty blocks, hence $X^2<N/2$. For the second term of (6), the
exponent $\gamma-1$ is negative. Nevertheless

$$
 \log(3Y)\le\log(3N/X^2)\le\log(3Y)+\log 12
 \le(1+\log12/\log3)\log(3Y).
$$

This comparison holds on the retained pairs before enlarging to the whole
block in (9). With $y=\log X$, $l=\log L$, $U=\log N$, the two bounds divided
by $B_K N$ are

$$
 y^E l^{-E-3},\qquad
 y^H l^{-H-2}(\log 3+U-2y)^{\gamma-1},
 \quad H=M+\sigma-3,\quad E=H+\gamma-1.
$$

Indeed multiplying $y^{M+\sigma-3}l^{1-\sigma-M}$ by $y^{\gamma-1}l^{-\gamma}$
gives the first expression. The factor $X^2$ is canceled by the scale of $Y$.

Since $y$ advances by $\log2$, the first sum is $O(l^{-2})$ by $E<-1$ and
$l\ge\log2$. For $y\le U/4$ the second sum at fixed $L$ is bounded by
$O_L(U^{\gamma-1})$ times $U^{H+1}$, $\log U$, or $1$ according as $H>-1$,
$H=-1$, or $H<-1$. For $y>U/4$, $y\asymp U$ and the terminal argument
decreases by $2\log2$ but stays above $\log 6$. Summing its power gives
$O(U^\gamma)$ by integration. Every case tends to zero since $\gamma<1$ and
$H+\gamma=E+1<0$. In particular no terminal block with bounded $Y$ was charged
a spurious negative power of $\log N$. We have

$$
 E_N\le B_K N\{C l^{-2}+o_{N\to\infty;L}(1)\},
$$

with $C$ independent of $L,K_h,K_t$ once the real weight and regularity
parameters are fixed.

## (d) Strongest attack — losing a power of the logarithm

The source's preliminary box convention and its theorem differ, and the
denominator in its later (4·4) reads $p^r$ where (3·3) reads $p^t$. Here $r=3$
and $t=2$. Using $p^3$ on $3p-2$ roots would give no logarithmic saving. I
checked the statement in (3·3) directly above. I also tried to break the
required exponent without relying on the source's sieve. The following
separate argument establishes it even without Theorem 3.1.

Enlarge the sum to $1\le R,S\le B=\lceil4X\rceil$. For $5\le p\le z$ prime
define $1-a_p$ as the indicator $p\nmid RS$ if $p<L$. Otherwise multiply the
weights $(\gamma,\alpha,\beta)$ once each for the lines among $R,S,R+S$
vanishing mod $p$. The product over $p$ bounds $F$ above since dropping
repeated penalties and the gcd restriction increases it. The mean $m_p$ of
$a_p$ modulo $p$ is $2/p-1/p^2$ below $L$, and $(3-\sigma)/p+O(p^{-2})$
otherwise by counting the $p-1$ nonzero points of each line and the common
origin. In particular $0<m_p\le3/p$.

Write $a_d,m_d$ for the products over prime divisors of squarefree $d$ built
from these primes. Let $D=\lfloor X^{1/20}\rfloor$. At each pair $(R,S)$
introduce independent Bernoulli variables with probabilities $a_p(R,S)$ and
let $I_d$ indicate that every prime of $d$ was selected. For real $\lambda_d$
on $d\le D$ with $\lambda_1=1$, the probability of selecting none is bounded
by the expectation of $(\sum\lambda_d I_d)^2$. On the empty selection this
square equals one. Thus the majorant is
$\sum_{d,e\le D}\lambda_d\lambda_e a_{[d,e]}$. This is an exact inequality at
each pair without any statistical hypothesis about divisibility.

Define $h(d)=\prod_{p\mid d}\frac{m_p}{1-m_p}$ and $G=\sum_{d\le D}h(d)$ on
that same support. Set

$$
 \sum_{\substack{d\le D\\b\mid d}}\lambda_d m_d=\mu(b)h(b)/G
 \qquad (b\le D \text{ on this support}).
$$

Inversion gives $\lambda_1=1$ and $|\lambda_d|\le h(d)/m_d\le d$ since the sum
of $h(j)$ over $j\le D/d$ coprime to $d$ is at most $G$ and $p\ge5$. The
quadratic form in the means is exactly $1/G$ by expanding
$m_{[d,e]}=m_dm_e\sum_{b\mid(d,e)}1/h(b)$.
In the box, residue counting gives
$\sum_{R,S\le B}a_q=B^2m_q+O(Bq+q^2)$
by the Chinese remainder theorem and an error $O(B/q+1)$ per residue pair.
Since $q=[d,e]\le D^2$, the total bound is
$B^2/G+O(BD^6+D^8)$.

Take $z=D^\eta$ for a sufficiently small fixed $\eta>0$. In the unrestricted
product $\prod(1+h(p))$ the normalized mass selects each prime with
probability $m_p$, so the mean of $\log d$ is at most
$3\sum_{p\le z}(\log p)/p\le(\log D)/2$ by the elementary estimate above.
Hence $G\ge\frac12\prod(1-m_p)^{-1}$. For $L\le z$ the resulting factor
$\prod(1-m_p)$ is
$\ll(\log L)^{-2}(\log z/\log L)^{\sigma-3}$.
For $z<L\le X$ it is $\ll(\log z)^{-2}$ and $\log L\asymp\log X\asymp\log z$.
Both give (9), since $\log z\asymp\log X$ and the polynomial error is smaller
than $X^2/(\log X)^3$ for large $X$. This defeats the attempted objection
independently of the external proof and of any truncation convention for prime
powers.

## Numerical window, parameter order and deletion

I used $(A_h,z_h,q_h)=(1.0001,1.0001,2.48909)$,
$(A_t,z_t,q_t)=(1.16312,1.34305,1.34288)$ and $c=3.3912$ as exact decimals.
The supplied code's rational inputs agree. Its logarithmic expansion bounds
the omitted positive series by replacing all remaining denominators by the
first omitted one and summing a geometric series. I used a different
computation. For $0\le u\le1$ the exponential sum through order 24 is a lower
bound and its tail is at most the order-25 term times $26/25$. Each input to
the logarithm is in $(1,8/3)$, and $e>8/3$. Integer bisection on the
$10^{-18}$ grid therefore brackets each logarithm strictly. An undecided
comparison raises an error. Lower endpoints suffice for $z_h,z_t$ and upper
endpoints for $q_h,q_t$.

The independent run proved these strict lower bounds, stronger than Table 1.

| Margin | Lower bound in units of $10^{-18}$ |
| --- | ---: |
| $A_h\log z_h-z_h+1$ | 4999833341 |
| $A_t\log z_t-z_t+1$ | 4273057203458 |
| $c\log z_t-1$ | 211199868963107 |
| $1-c\log q_t$ | 218077141807696 |
| $-1-E=3-M-(2+q_h+q_t)/(q_hq_t)$ | 317439143911264 |

The comparison is made before rounding. I tested each rejection separately by
changing, in order, $A_h$ to 1.00001, $A_t$ to 1.1631, $c$ to 3.39, $c$ to
3.392 and $q_h$ to 2. Each single change produced exit 1 on the corresponding
row. To repeat each test, change only the first occurrence of the indicated
parameter in a fresh copy of `check_window.py` and run that copy.

Choose $K_h$ once so the rough exceptional estimate is at most $N\rho_L/24$
uniformly in $L$. For fixed $L$ inclusion–exclusion on the primes below $L$
counts $(N/6)\rho_L+O(2^{\pi(L)})$ rough integers in the open interval.
Endpoint rounding is included. Thus $|H_N|\ge N\rho_L/12$ eventually and
$|H_N|\asymp N\rho_L$. For large $L$, $K_t=\lceil c\log\log L\rceil$ is
nonnegative and

$$
 z_t^{-K_t}\le(\log L)^{-c\log z_t},
 \qquad q_t^{K_t}\le q_t(\log L)^{c\log q_t}.
$$

Relative to $N\rho_L$ the top loss is $O((\log L)^{1-c\log z_t})$. The limsup
in $N$ of the conflict ratio is $O(q_h^{K_h}(\log L)^{-1+c\log q_t})$. Both
can be made arbitrarily small by choosing $L$ after $K_h$, then taking all
sufficiently large $N$ at that fixed $L$. This is the precise sense in which
the conflicts are negligible. The abstract's exponent can be taken as
$\theta=c\log q_t<1$ with $N$ sufficiently large depending on $L$.

Each counted triple removes at most one distinct low head. Deletion creates no
relation. The top half has $\lfloor N/2\rfloor+1$ integers, and the sets are
disjoint. Taking each loss at most $N\rho_L/48$ leaves at least

$$
 N/2+N\rho_L(1/12-1/48-1/48)=N/2+N\rho_L/24.
$$

The manuscript deletes only heads. If the claim summary's “deleting them”
refers to **all** incident elements, there are at most $3E_N$. One may take
each of the top loss and $E_N$ at most $N\rho_L/96$ by the same choices with
tighter tolerances. Then $1/12-1/96-3/96=1/24$ too. The pair of $1/48$
inequalities alone would not justify that variant. Since $(N/2,N]$ has
$\lceil N/2\rceil$ members, the gain over it is at least $N\rho_L/24-1/2$, a
positive proportion eventually.

### Limit check on “negligible”

The bounds do not say that the deleted set has size $o(N)$ for the eventual
**fixed** $L$. In fact sufficiently large admissible choices can have linearly
many deleted heads. To see this, take two primes $L\le r<s\le L^{3/2}$ with
$s/r\le5/4$. Such a pair exists for large $L$. Indeed
$\binom{2m}m\ge4^m/(2m+1)$ and each prime contributes a power at most $2m$ by
the factorial valuation formula, giving $\pi(v)\gg v/\log v$. Even after
discarding primes below $L$ there are more primes than multiplicative
intervals of ratio $5/4$ up to $L^{3/2}$. Also $r+s<L^2$, so it has at most
one factor counted above the cutoff.

Set $W=N/[s(r+s)]$. Every rough $t$ in $((r+s)W/(3r),W]$ yields the correct
strict head interval and two top endpoints since $b/a=1+r/s>3/2$ and $c\le N$.
The interval has length at least $W/4$. Require $t$ to satisfy both
regularities with thresholds lowered by two. This suffices for $a,b,c$ by
additivity. In the allowed order one can make each rough exceptional count up
to $W$ at most $W\rho_L/16$ by taking $K_h$ and then $L$ large.
Inclusion–exclusion now leaves $\gg_L N$ distinct $t$ and distinct incident
heads. Hence the two-stage limit matters. No fixed-$L$ vanishing claim is
needed for Theorem 1.1.

## (e) Premises and reading depth

- **Local dependencies.** None. The Statement defines a finite extremum
  without any prior theorem. The proof and both consequences consume no native
  claim, so no standing row, pending dependency, batch order or conditional
  antecedent is needed.
- **Manuscript.** Proof verified for Theorem 1.1 on the assigned pages with
  the range and limit qualifications above. I checked Lemmas 2.2–2.3, 3.1–3.2,
  Propositions 4.1 and 5.1, §6, §7 and the substitution for Proposition 2.1.
  The proof's references [1], [3] and [4] are context only. I did not verify
  their history or any parallel result.
- **External analytic theorem.** Claims checked against §2 and Theorem 3.1 of
  the supplied arXiv version [2] with the exact specialization in step 2. This
  rests on the printed statement (3·1)–(3·4). I did not verify the general
  proof or compare the journal version. The alternate sieve above
  independently proves the only estimate consumed from it.
- **One variable.** Reference [5], third edition (2015), Theorem III.3.5,
  unread. The supplied direct argument was checked in full in step 1,
  including both uniform hypotheses. The two supplied Mertens estimates and
  the Chebyshev bound were also derived there. The book's precise wording or
  attribution is unnecessary to the conclusion.
- **Computation.** Only the strict inequalities in the fixed window require a
  finite numerical check here. The analytic proof, the direct deduction and
  the constants displayed in (22) suffice with the independent checker. No
  experimental result, unverified source code output, formal proof or online
  status is assumed.

## (b) Checklist verdicts

### Problem-specific audit

| Item | Finding |
| --- | --- |
| Quantifiers and scope | Satisfied. One fixed positive gain holds for every sufficiently large integer and all lengths. Strict endpoints follow from distinctness. |
| Circularity | Absent. The construction, estimates and counted triples make no assumption on $f(N)$. |
| Model and convention changes | Satisfied. The exact coordinates cover every relevant solution. Every subsequent enlargement uses nonnegative weights. |
| Finite and statistical overreach | Absent. The only finite comparisons establish fixed parameter inequalities. No sample inference or independence assumption on integers occurs. |
| Uniformity | Satisfied. Steps 1–3 separate uniform constants from the fixed-$L$ remainder. The two readings of negligibility are distinguished above. |
| Extremal conclusions | Satisfied. The maximum exists, and dividing the constructed cardinality by $N$ gives $\liminf f(N)/N\ge1/2+\rho_L/24$. No sharpness or limit existence is inferred. |
| Consequences and composition | Satisfied. The triple count controls heads and, with the factor three, all incident elements. Both half-interval consequences follow with rounding included. |
| Computation | Satisfied. All input values, signs, tail bounds and five strict comparisons were checked exactly, with nonzero error exits. |
| Reproduction | Satisfied for the required inequalities. The independent exponential check recomputes from the seven literals. No submitted sample or execution claim enters the decision. |
| Source and verdict fidelity | Satisfied within the reading limits. The source states the eventual bound. Its proof's deletion and the broader wording on elements are distinguished above. No earlier ruling is used. |

### Canonical failure modes

- **Almost all upgraded to all — absent.** All exceptions are counted and
  subtracted before the final conclusion.
- **Induction presupposing termination — inapplicable.** No inductive
  construction. Integer bisection strictly shrinks the bracket or raises.
- **Probabilistic or averaging heuristics — absent.** The maximal tail uses an
  inequality and a convergent series. The auxiliary sieve uses finite
  expectations of a pointwise majorant.
- **Circular use of an equivalent assertion — absent.** Neither the analytic
  bounds nor the auxiliary sieve presuppose any relation-free set.
- **Exceptional sets dropped — absent.** Low irregularity, top irregularity,
  rounding and conflicts are each covered.
- **Finite verification beyond its coverage — absent.** The comparisons settle
  five constants only. Prime patterns are proved for all primes.
- **Relaxed convergence replacing the objects — absent.** A numerical upper
  bound controls actual triples, and explicit deletion eliminates each of
  them.

### Named patterns

- **Model-class transport instead of entailment — inapplicable to axiom
  extensions.** For the relevant transfer, the actual gcd and roughness tests
  meet the precise tuple condition (2·1).
- **Uniformity from finitely many instances — absent.** The box parameters and
  prime estimates are uniform by proof. $N$ may depend on the chosen $L$.
- **Extremal claims in their own units — satisfied.** The gain in $f(N)/N$ is
  a fixed positive product divided by 24, with no claim of optimality.
- **Consequence sentences — satisfied.** Both the negative asymptotic answer
  and the positive proportional improvement follow. Fixed-$L$ vanishing would
  be stronger and is excluded.
- **Carry hypotheses — satisfied.** Coprimality, exact valuations, regularity
  at all scales, positivity, and allowable cutoffs were all used in their
  proved ranges.
- **Composition inherits premises — satisfied.** Step 1 proves the replacement
  input and step 2 checks the external interface. The independent sieve
  supplies a second proof of that block estimate.
- **Reproducibility notes — satisfied for the check used.** Rerun instructions
  and exact outputs are given above. The excluded proxy computation carries no
  evidentiary weight.
- **Verifier quotations — inapplicable.** No verifier ruling in the extraction
  was used.
- **Verdict words — satisfied.** The mathematical verdict is written in full
  below.
- **Certified brackets — satisfied.** A comparison within the Taylor
  uncertainty raises an error. A final bracket requires adjacent integer grid
  points, never an exhausted iteration cap. Periodic windows are inapplicable.
- **A failing input for each numerical leg — satisfied.** The five
  single-parameter perturbations above failed at their intended comparisons.
- **Cached gate — absent.** Exact exponentials, bisections and comparisons
  were recomputed without reading any cached results.

## Verdict and grading

**Theorem 1.1 and the stated positive-density improvement —
refutation-failed.**

**Negative answer to the particular asymptotic question and positive answer to
beating the interval by a positive proportion — refutation-failed.**

The range caveat in (4)–(5), the distinction between the two limits, and the
source notation issues do not leave a needed inequality unsupported. This
review does not settle the general estimate or any separate upper bound. A
separate grader must assess this report and independence.
