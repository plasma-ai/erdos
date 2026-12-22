---
name: unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/evidence/verify/whole_claim/review
title: "Problem 327 — independent examination of both density bounds"
desc: |
  The independent review of 22 December 2026 returned refutation-failed
  for both finite density bounds in Problem 327.
created: 2026-12-22T05:02:36Z
updated: 2026-12-22T05:02:36Z
---

# Problem 327 — independent examination of both density bounds

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6), in a fresh context
charged to refute both results. I did not construct the argument, participate in
its development, or previously build on it. I received no private mathematical
advocacy, other verdicts, or material from an outside search. The review
concerns the supplied frozen text only. I made no changes to it.

**Subject.** Freeze of 2026-12-22 04:33:26 UTC. The problem statement is from
`wiki/problems/unit_fractions/E0327/_index.md` and the claim from
`wiki/problems/unit_fractions/E0327/claims/2026_07_29_della_pietra.md`. I
examined the following allowed material on 2026-12-22 UTC. Final examination
time was 2026-12-22 04:43:10 UTC.

- `../../assets/whole_claim/subject.md`, including both extracts and the
  proposed substitute for Proposition 2.1, and `docs/verification.md`.
- Della Pietra, *A positive-density improvement over the odd numbers in Erdős
  Problem 327*, 30 July 2026 revision,
  [fixed manuscript](https://github.com/donalddellapietra/erdos-327-proof/blob/a7201442f71af90a8e7b930f993c8eec69f685cf/erdos-327-positive-density-della-pietra.pdf),
  supplied as `327.pdf`. I read pp. 1–13 through the proof of Theorem 1.1,
  including Corollary 4.3, the mathematical errata on p. 14 and references
  on p. 15. I assessed both answers in the finite interval convention on p. 1,
  including the quantifiers on the endpoint.
- `paper/supplement/verify_certificate.py` and
  `controls/verify_two_endpoint_anatomy.py` at that revision, read in full as
  `327.py.txt` and `327-cert.py.txt`. I did not execute either.
- De la Bretèche and Tenenbaum, *Mean values of arithmetic functions and
  application to sums of powers*, arXiv:2403.19320v6, 4 August 2025,
  `breteche.pdf`, pp. 1–5 only. I checked the statement of Theorem 3.1 with §2
  and the actual substitutions. I did not verify its proof.

This is the full external read set. I did not consult a working tree, follow
links, read the earlier release or the variants paper, or review priority, the
other cited works or the published edition of the analytic source. No native
claim rows are consumed by either proof or its consequences. No ledger standing
or pending premise is required. The dependency order is the common estimates,
the rough construction, then separately Corollary 4.3 and the mixed estimate
with Theorems 1.2 and 1.1. Neither conclusion is assumed to prove the other.

**Independent evidence.** The derivations and attacks are below. The file
`util/check_parameters.py` is my independent exact calculation, with all inputs
in the file. From the directory containing this report, rerun
`nice -n 19 python3 -I -B -S util/check_parameters.py`. No external data,
packages or cached results are required. Execution of the supplied programs was
expressly excluded. I make no claim about their runtime behavior or any reported
execution.

## Common conventions and analytic premises

All variables counted are positive integers. Logs are natural. Write
$\ell=\log L$, $T=\log N$, $\rho=\prod_{p<L}(1-1/p)$ for real $L>2$. Rough means
that no prime below $L$ occurs, so 1 qualifies. $\Omega$ counts prime factors
with multiplicity, $\Omega_L(n,x)$ counts only primes in $[L,x]$, and
$\Omega_{\ge L}$ drops the upper cutoff. A regular integer has
$\Omega_L(n,x)\le A\log(\log x/\ell)+K$ at **every** $x\ge L$.

### Proposition 2.1 and the maximal bound

I checked the supplied direct argument in place of citation [5]. For clarity,
the elementary inputs can also be obtained as follows. The primes between $m$
and $2m$ divide $\binom{2m}{m}\le4^m$, so summing at powers of two gives
$\vartheta(y)=\sum_{p\le y}\log p\ll y$. Including powers changes this by
$O(\sqrt y\log y)$. Expanding $\log(\lfloor y\rfloor!)$ over prime powers and
replacing floors by their arguments thus has error $O(y)$. Integral comparison
for the factorial gives $\sum_{p\le y}\log p/p=\log y+O(1)$, since
$\sum_p\log p/[p(p-1)]$ converges. Partial summation gives
$\sum_{p\le y}1/p=\log\log y+O(1)$ and expanding the logarithm gives the product
estimate $\prod_{p\le y}(1-1/p)\asymp1/\log y$ for $y\ge2$. In particular
$\rho\asymp1/\ell$, including when $L$ is prime.

For nonnegative multiplicative $g$ assume $\sum_{p\le y}g(p)\log p\le C_1 y$ for
$y\ge1$ and $\sum_p\sum_{\nu\ge2} g(p^\nu)\log(p^\nu)/p^\nu\le C_2$. Put
$H=\sum_{m\le Y}g(m)/m$. For $Y\ge2$, in $(\log Y)\sum_{n\le Y}g(n)$ the part
from $\log(Y/n)\le Y/n$ costs at most $YH$. In the $\log n$ part take each exact
power $p^\nu\Vert n$ once with weight $\log(p^\nu)$. Factor $g(n)$ before
dropping $(p,m)=1$ for $m=n/p^\nu$. At $R=Y/m$ the primes cost $C_1R$ and the
higher powers at most $RC_2$ by $p^\nu\le R$. Thus this part costs at most
$(C_1+C_2)YH$. Expanding the unrestricted product over $p\le Y$ bounds $H$ from
above. Mertens and $(1-1/p)(1+h)\le1-1/p+h$ for $h\ge0$ give exactly the p. 3
product after division by $\log Y$. For $1\le Y<2$, only 1 occurs. This proves
the substitute, including the absolute implied constant.

For Lemma 3.1 the unrestricted and rough weights are $z^{\Omega_L(n,x)}$ with or
without the restriction $P^-(n)\ge L$. Here $1<z<2$. Each prime weight is at
most $z$, and the power tail for $p\ge3$ is $O_z(\log p/p^2)$ by summing
$\nu(z/p)^\nu$ for $\nu\ge2$, with $z/p\le z/3<1$. The prime 2 has weight
1 or 0. For $L\le Y$, primes from $L$ through $\min(x,Y)$ give factors
$1+(z-1)/p+O_z(p^{-2})$, untouched primes give $1+O(p^{-2})$, and the rough
version contributes $\rho$ below $L$. This gives (4) and (5) with constants
independent of $L,x,Y,K$. If $Y<L$, the regularity count has no exceptions. One
should not extrapolate (5) itself to $L\gg Y$.

To test the continuum of $x$, set $r=\log(\log x/\ell)$ and take the grid
$r_j=(1+\theta)^j$, choosing $\theta>0$ with $A\log z/(1+\theta)>z-1$. On
$0\le r\le1$ failure forces a count above $K$ at $r_0$. On $[r_{j-1},r_j]$ it
forces a count above $K+A r_j/(1+\theta)$ at the right end. The sum of the
resulting bounds is at most a constant times $Yz^{-K}$, or $Y\rho z^{-K}$ for
rough integers, since $\sum_{j\ge1}\exp[-(A\log z/(1+\theta)-z+1)r_j]$
converges. This covers equality of prime cutoffs and the range above $Y$. There
is no independence assumption on counts at different scales.

One further consequence used twice is the estimate for $D\ge1$, $x\ge L$,
$0<r<1$,

$$
 \sum_{d\le D} r^{\Omega_L(d,x)}
    {\bf1}_{p\nmid d\ (2<p<L)}
 \ll_r D\left((\log x)^{r-1}\ell^{-r}+(\log(3D))^{r-1}\right).
$$

It also holds if 2 is excluded. The weights are at most one, so the same prime
and prime-power hypotheses hold. The local factor is $1-1/p$ at excluded primes
and $1+(r-1)/p+O_r(p^{-2})$ on $[L,\min(D,x)]$. The prime 2 costs a bounded
factor. For $D\ge x$ the product gives the first term. For $L\le D<x$ replace
$x$ by $D$ there and bound $\ell^{-r}$ by a constant. For $2\le D<L$ the product
is $O(1/\log D)$, and $1\le D<2$ is immediate. In particular the short residual
range cannot be dropped.

### External theorem, actual boxes and both Euler products

I used **claims checked** coverage of de la Bretèche–Tenenbaum, pp. 3–4, (2·1),
(2·3)–(2·7), (3·1)–(3·4). Here is the exact interface. For $k$ primitive
integral polynomials in $t$ variables with primitive product $Q$ of degree $g$,
let $R_h$ be its distinct irreducibles and $\widehat F$ the pullback by their
exponent matrix. For $0<a\le1$, $0<b<1$, $A,B\ge1$ and
$0<\epsilon\le ab/[50g^2(bg+1)]$, the class requires

$$
 F(\mathbf m\mathbf n)\le\min(A^{\Omega(\prod m_i)},B(\prod m_i)^\epsilon)F(\mathbf n)
$$

when the two component products are coprime. The weight is nonnegative, extended
by zero at zero coordinates. For positive integer vectors $\mathbf x,\mathbf y$
with $x=\min x_j\ge c(\max x_j+\|Q\|)^b$ and $x_j^a\le y_j\le x_j$, (3·3) bounds
the sum of $F(|Q_1|,\ldots,|Q_k|)$ over $x_j-y_j<n_j\le x_j$ by a constant times

$$
 (\prod y_j)\ E_R(\textstyle\sum x_j)
 \prod_{g<p\le x}(1-\rho_Q^+(p)/p^t),\qquad
 E_R(v)=\sum_{\prod d_h\le v}\widehat F(\mathbf d)
              \rho_R^\#(\mathbf d)/\mathcal K(\mathbf d)^t.
$$

Both constants depend at most on $g,a,b,A,B$. The norm is the greatest absolute
coefficient of the product. Here $\rho_Q^+$ counts product zeros. The modulus is
$\mathcal K=\operatorname{lcm}_h(d_h\operatorname{rad}d_h)$, and $\rho_R^\#$
counts residue vectors modulo it with $d_h\Vert R_h$ and $(R_h/d_h,\prod d_j)=1$
for **each** $h$. This last test constrains coordinates with $d_h=1$ too.

Take $k=3,t=2$, $Q_1=U,Q_2=V,Q_3=mU+V$ with $m=1$ for (11), $m=2$ for (19).
These are distinct irreducible primitive factors, the product has degree 3 and
norm at most 2, and $\widehat F=F$. Multiply the coordinate weights by
$\mathbf1_{(n_1,n_2)=1}$.

- For (11) the weights are $2^{-\Omega},2^{-\Omega},4^{-\Omega}$ with
  coordinates 1 and 3 excluding divisibility by 4 or by an odd prime below $L$.
- For (19) use $\alpha^{\Omega},\beta^{\Omega_{\ge L}},s^{\Omega}$ on rough,
  odd, rough arguments respectively, with
  $\alpha=1/q_b,\beta=1/q_o,s=\alpha\beta$.

Under coprimality of the component products, no prime crosses between the
tuples. Thus both support and gcd restrictions factor exactly, including zeros,
and $F(\mathbf m\mathbf n)=F(\mathbf m)F(\mathbf n)\le F(\mathbf n)$. Use
$A=B=1$, $a=b=1/2$ and $\epsilon=1/5000<1/4500$, uniformly in $L$.

The box description on p. 3 of the manuscript is broader than the source
hypotheses. I checked the two boxes actually needed. Use $X=L2^j$, $j\ge0$, and
enlarge the block $X\le u<2X$, $0<v\le(2/\delta)u$ (also covering the narrower
source wedge) to $[1,P]^2$ with $P=\lceil4X/\delta\rceil$. This is an upper
bound by nonnegativity. Set both $x_j=y_j=P$. Then $P\ge c(P+2)^{1/2}$
eventually, and bounded smaller $X\ge L>2$ are absorbed by $F\le1$. I used the
left-open box **in (3·3)**, despite the opposite translation in the introductory
display for $S$. No arbitrary translated box estimate is needed. The sum cutoff
is $2P$ and the prime sieve cutoff $P$. Either has log comparable to $\log X$,
and extending the sieve product from $P$ to $2P$ costs a bounded ratio. I did
not use the differently printed denominator $p^r$ in (4·4) on p. 5.

By the Chinese remainder theorem the summand of $E_R$ factors over primes.
Nonnegativity allows all valuations at each $p\le2P$ once the product
restriction is removed. The constant term is 1 because $\mathbf d=\mathbf1$
imposes no condition. At an odd prime any two forms are independent modulo $p$
(determinants $\pm1$ or $\pm m$), so the zero union has $3(p-1)+1$ points. Two
positive valuations force all three positive and the gcd kills the latter. For
one specified valuation $e\ge1$, make that form one coordinate and a second form
the other modulo $p^{e+1}$. Exact valuation costs $(1-1/p)p^{-e}$ and the other
coordinate must be a unit, forcing the third to be a unit too. The density is
$(1-1/p)^2p^{-e}$. Thus if the three allowed prime weights are $r_i$ (zero means
excluded), the local sum is

$$
 1+(1-1/p)^2\sum_i\frac{r_i}{p-r_i}
 =1+\frac{\sum_i r_i}{p}+O(p^{-2}).
$$

Indeed the scaled error per term has magnitude $r_i((2-r_i)p-1)/(p-r_i)\le1$ for
$0\le r_i\le1$. This also checks the supplement's finite bound $<4$ for all odd
primes.

| Use | $2<p<L$ | Odd $p\ge L$ | Local sum at 2 |
| --- | --- | --- | --- |
| (11) | $(0,1/2,0)$ | $(1/2,1/2,1/4)$ | $1+1/16+1/12+1/32=113/96$ |
| (19) | $(0,1,0)$ | $(\alpha,\beta,s)$ | $1$ |

At 2 the first triple still has three distinct lines. The first and third only
admit $e=1$, while the second gives $\frac14\sum_{e\ge1}4^{-e}=1/12$. For the
second triple the last two lines coincide modulo 2, but every positive valuation
is forbidden. For instance $(u,w)=(1,2)$ makes both $w$ and $2u+w$ even and its
weight is zero. No distinct-line argument at 2 is valid there. At small odd
primes (19) has exact sum $1+1/p-1/p^2$.

Write $y=\log X$, $R=\alpha+\beta+s$. The factors $1-3/p+2/p^2$ for $3<p\le P$
give $O(y^{-3})$. The local sums give $O(y^{5/4}\ell^{-3/4})$ for (11) and
$O(y^R\ell^{1-R})$ for (19) by Mertens, since the sums of the $r_i$ change at
$L$ from $1/2$ to $5/4$ and from 1 to $R$. This proves the respective block
bounds

$$
 X^2y^{-7/4}\ell^{-3/4},\qquad X^2 y^{R-3}\ell^{1-R}
$$

up to constants depending only on the fixed parameters. Neither bound uses a
sample of cutoffs.

### Independent attack on the two block estimates

I also checked both bounds without invoking the external theorem, because a
wrong box convention or an extra coprimality loss could change the log powers.
Here is a direct upper sieve for these weights.

For $3<p\le z=P^{1/100}$ mark a point with probability $D_p$ equal to 0 off the
three lines, $1-r_i$ on the nonzero part of line $i$ and 1 at the origin modulo
$p$. Use independent marks for each fixed point. The probability of no mark
majorizes its weight since higher powers can only reduce it and the origin
violates the gcd restriction. The mean over residues is
$g(p)=[1+(p-1)(3-\sum r_i)]/p^2$, with $0<g(p)\le3/p$. Extend $g$ and
$h(p)=g(p)/(1-g(p))$ multiplicatively to squarefree products of these primes.
The sums over $d,e,r$ below use such products $\le D=P^{1/8}$ unless specified.
Write $\mu$ for the Möbius function and $[d,e]$ for the least common multiple.

Take $H=\sum_r h(r)$ and define real weights by

$$
 \lambda_d g(d)=H^{-1}\sum_{r:\,d\mid r}\mu(r/d)\mu(r)h(r).
$$

Then $\lambda_1=1$, $|\lambda_d|\le h(d)/g(d)\le d$ and
$\sum_{d:\,r\mid d}\lambda_d g(d)=\mu(r)h(r)/H$ by divisor inversion. The
indicator of no mark is bounded by the square of the sum of $\lambda_d$ over $d$
whose primes are all marked. For a pair $d,e$ in this square, the expected
contribution summed over the box before its coefficient is
$P^2g([d,e])+O(P[d,e])$. Indeed the probabilities factor pointwise, the period
is $[d,e]\le D^2\le P$, and complete residue boxes give the mean by the Chinese
remainder theorem. The total error is $O(PD^6)$ using $|\lambda_d|\le d$. The
main coefficient is

$$
 \sum_{d,e}\lambda_d\lambda_e g([d,e])
 =\sum_r\frac1{h(r)}
       \left(\sum_{d:\,r\mid d}\lambda_d g(d)\right)^2
 =1/H
$$

by $1/g((d,e))=\sum_{r\mid(d,e)}1/h(r)$.

Under the normalized unrestricted product weights $h(r)$ the mean of $\log r$ is
$\sum g(p)\log p\le3\log z+O(1)<\frac12\log D$ eventually. Therefore
$H\ge\frac12\prod(1+h(p))$. This bounds the main term by
$2P^2\prod_{3<p\le z}(1-g(p))$. The omitted primes through $P$ have bounded
reciprocal sum, even when the cutoff $L$ lies in that gap. The first-order terms
are $(\sum r_i-3)/p$ exactly as above. The error $O(P^{7/4})$ is absorbed even
by $P^2/(\log P)^3$. This independently yields both block estimates. The
randomization here is a finite weighted identity, with no assumption of
statistical independence among the integers.

## Second question — Corollary 4.3

### Restatement

There exist absolute $c_2>0$ and an integer $N_2$ such that for **each** integer
$N\ge N_2$ there is $B\subseteq[1,N]$ with $|B|\ge c_2 N$ and $b+d\nmid2bd$ for
every two distinct members. Equivalently $f_2(N)\ge c_2 N$. This disproves the
proposed universal $o(N)$ bound. It does not assert the existence of a single
infinite set with positive density.

### Weakest steps and rederivation

1. **Uniform retention of the rough source.** For $0<\delta<1$ and
   $1<A<3/(2\log4)$, a $z\in(1,2)$ with $A\log z>z-1$ exists by the derivative
   at 1. Inclusion-exclusion over primes below fixed $L$ counts rough integers
   in $[\delta N,N]$ as $(1-\delta)N\rho+O_L(1)$. Take $K$ before $L$ so that
   the rough maximal bound costs at most $(1-\delta)N\rho/4$. With the floor
   error at most another quarter for $N$ large depending on $L$, the regular
   rough set $S$ has at least $(1-\delta)N\rho/2$ members. The relative tail is
   essential because $Nz^{-K}$ alone would lack the factor $\rho$ in this order
   of choices.

2. **Deletion and exact weights.** If $b\in S$ has a witness $c\le N$ distinct
   from $b$ with $b+c\mid2bc$ and $\Omega(c)\le\Omega(b)$, put $b=gu,c=gv$ with
   $g=(b,c)$. Then $x=u+v$ is coprime to $uv$, hence $x\mid2g$ and $2b=uxd$.
   Also $v\le u/\delta$ and $\Omega(v)\le\Omega(u)$. The case $u=1$ forces
   $v=1$, excluded. Thus $u\ge L$ since $u\mid b$, and $x>u$. This proves the
   block lower bound in the first erratum **before** relaxing the restrictions
   to (11). Ordinary dyadic blocks not based at $L$ need only have $X>L/2$.

   Since $b$ is odd, $u$ is odd and $e=v_2(x)\le1$. There is no odd prime below
   $L$ in $uxd$. Complete additivity, including shared primes in $d$, gives
   $\Omega_L(b,x)=\Omega(u)+\Omega(x)-e+\Omega_L(d,x)$.
   With $M=A\log4$, regularity therefore allows weight
   $4^{K+1}(\log x/\ell)^M4^{-\Omega(u)-\Omega(x)-\Omega_L(d,x)}$
   of at least one for every witness. Now
   $4^{-\Omega(u)}\le2^{-\Omega(u)-\Omega(v)}$, so the outer weight in (11)
   dominates on this support. A tuple reconstructs $b=uxd/2$, and summing all
   admissible tuples can overcount witnesses but cannot miss a bad $b$. Summing
   $d\le D=2N/(ux)$ by the common bound with $r=1/4$ gives (10). Here dropping
   the exact constraint at 2 in the $d$ sum is harmless.

3. **Both ends of the dyadic sum.** Use the first block estimate above. For any
   term with $D\ge1$, $X^2\le ux\ll_\delta X^2$, $\log x\asymp_\delta y$, and
   $r_X=\log(3N/X^2)\ge\log(3/2)$. Also $\log(3D)\ge\log3$ differs from $r_X$ by
   a bounded amount, so the negative power is controlled even at the last block.
   Dividing by $N\rho$, the two contributions per block are bounded by constants
   times

   $$
   4^K\ell^{-M}y^{M-5/2},
   \qquad 4^K\ell^{1/4-M}y^{M-7/4}r_X^{-3/4}.
   $$

   In the first term the powers of $\ell$ apart from $-M$ add to $1-3/4-1/4=0$.
   Summing on the grid $\ell+j\log2$ gives $O_A(4^K\ell^{-3/2})$ since $M<3/2$.
   For the second term let $h=M-7/4>-1$. For $y\le T/4$ the sum without
   prefactors is $O(T^{-3/4}T^{h+1})$. Above it, $y\asymp T$ and $r_X$ runs with
   step $2\log2$ down to a positive lower bound. Thus that sum is
   $O(T^hT^{1/4})$. Both are $O(T^{M-3/2})$, giving (7) with constants
   independent of $K,L,N$ for fixed $A,\delta$.

Set $\delta=1/2$. After $K$ choose $L$ so the first loss is $\le N\rho/16$, then
take $N$ sufficiently large for the second to be $\le N\rho/16$ and for
$|S|\ge N\rho/4$. The survivors $B$ number at least $N\rho/8$. For a conflict
between distinct survivors choose either endpoint of maximal $\Omega$. Its
partner satisfies the witness test even in a tie. This contradiction gives
$c_2=\rho/8>0$ for every sufficiently large $N$.

### Strongest attack

I tried to force a loss of a logarithm by taking $ux$ near $2N$, where $D$ can
be 1 and one cannot expect the long-interval sieve saving. For instance
$N=b=77$, $c=21$, $L=7$, $K=2$, $\delta=1/2$ give $98\mid2\cdot77\cdot21$,
$\Omega(b)=\Omega(c)=2$, $u=11$, $v=3$, $x=14$ and $D=1$. The regularity bound
holds since $\Omega(b)=2$. The second term in (10) pays a constant there.
Throughout $y>T/4$ the positive lower endpoint $\log(3/2)$ and step size bound
its total cost. The normalized upper bound decays as $T^{M-3/2}$ for fixed
$K,L$. I also tried to insert $u=1$ after removing the orientation. Such terms
occur in the enlargement but cannot be actual witnesses. Imposing the block
cutoff first is essential.

### Premises and verdict

The common one-variable argument, the rough maximal estimate and (11) above
supply every analytic premise. Proposition 4.2 uses no result from Sawin beyond
the attribution of the coordinates, which were derived above. No numerical
certificate is necessary here. For example $A=1.01$ works since
$1+0.7+0.7^2/2+0.7^3/6>2$ gives $\log4<1.4$. The first row checked below gives
another explicit choice of $A$. The negative answer follows for the stated
finite intervals.

**Corollary 4.3 — refutation-failed.**

## First question — Theorems 1.2 and 1.1

### Restatement

For some absolute $\eta>0$, every sufficiently large integer $N$ admits
$A_N\subseteq[1,2N]$ of size at least $(1+\eta)N$ such that $a+b\nmid ab$ for
all distinct $a,b\in A_N$. Consequently for some absolute $\varepsilon>0$ and
integer $N_0$, every integer $X\ge N_0$ has $f_1(X)\ge(1/2+\varepsilon)X$. The
gain over the actual odd count is a positive proportion eventually. This
concerns cardinality, with no requirement to include all the odds.

### Weakest steps and rederivation

1. **Coordinates and the errata.** An odd $a\le2N$ and
   $b\in S\subseteq[\delta N,N]$ give a mixed conflict when $a+2b\mid2ab$,
   equivalent to $a+2b\mid ab$ since the divisor is odd. Write $a=gw,b=gu$ with
   $g=(a,b)$ and $x=2u+w$. Since $(u,w)=1$ and $w$ is odd, $(x,u)=(x,w)=1$. Thus
   $x\mid g$, uniquely $g=tx$. Conversely $a=twx,b=tux$ give $a+2b=tx^2\mid ab$.
   This is a bijection with the stated restrictions. The case $a=b$ must be
   counted here because the even member is $2b$.

   All of $t,u,w,x$ are odd and $t,u,x$ are rough. We have $w/u=a/b\le2/\delta$.
   Since $x\ge3$ divides $b$, $x\ge L$. If $u=1$ then $x\le2+2/\delta$,
   impossible once $L>2+2/\delta$. So $u\ge L$ and $x>2u$. The first erratum
   works with this lower bound on $L$, which is available in the construction.
   The assertion on p. 9 about $x$ dividing 1 under $u=1$ also needs the
   smallness of $x$ and roughness of $g$, since then $(x,g)=1$. It does not
   follow from $x\mid g$ alone. If Proposition 5.2 is read for
   $2<L\le2+2/\delta$ too, take $u<L$ separately. There are then $O_\delta(1)$
   pairs $(u,w)$ and at most $N$ choices of $t$ each, absorbed in
   $O_\delta(N\ell^{-2})$ on this bounded range. The remaining blocks have
   $u\ge L$.

   In fact $w<x$ identically, so no prime of $w$ exceeds $x$. The p. 14
   assertion that equality must be weakened in (14) is mistaken. The equality
   quoted there follows immediately in these variables. Since $u<x$ as well,

   $$
   \Omega_L(b,x)=\Omega_L(t,x)+\Omega(u)+\Omega(x),\quad
   \Omega_L(a,x)=\Omega_L(t,x)+\Omega_{\ge L}(w)+\Omega(x).
   $$

   The printed weaker inequality is true and its extra factor $q_o$ is harmless.
   With $Q_0=q_b^{K_b}q_o^{K_o}$ and $M=A_b\log q_b+A_o\log q_o$, exponentiation
   gives an upper weight for the joint indicator of

   $$
    Q_0(\log x/\ell)^M
    \alpha^{\Omega(u)}\beta^{\Omega_{\ge L}(w)}s^{\Omega(x)}s^{\Omega_L(t,x)}.
   $$

   This step does not require $t$ to be coprime to either endpoint.

2. **Mixed summation.** The interval for $t$ lies in $[\delta Y,Y]$ with
   $Y=N/(ux)$, and $Y\ge1$ for nonempty terms. Apply the common one-variable
   bound with $r=s$ excluding 2. Then (19) and $ux\asymp_\delta X^2$ give the
   two block bounds after dividing by $Q_0 N$,

   $$
       \ell^{1-R-M-s} y^{M+R+s-4},
       \qquad
       \ell^{1-R-M} y^{H}r_X^{s-1},
       \qquad H=M+R-3.
   $$

   Here $r_X=\log(3N/X^2)$ and $\log(3Y)\ge\log3$ differ by
   $\log(ux/X^2)=O_\delta(1)$, so the comparison is uniform despite $s-1<0$. Put
   $E=M+R+s-4$. The first power of $\ell$ is $-E-3$ and the sum over $y$
   contributes $\ll_E\ell^{E+1}$ when $E<-1$, giving exactly $\ell^{-2}$.

   Below $y=T/4$ the second sum without its $\ell$ factor is $O(T^{H+s})$ if
   $H>-1$, $O(T^{s-1}\log T)$ if $H=-1$, and $O_L(T^{s-1})$ otherwise. Above the
   split the endpoint sum of $r_X^{s-1}$ costs $O_s(T^s)$, giving $O(T^{H+s})$.
   All vanish for fixed $L$ since $H+s=E+1<0$ and $0<s<1$. No bound here depends
   on $K_b,K_o$ after extracting $Q_0$. This gives precisely the needed (12),
   including its normalized remainder.

3. **Strict inequalities and simultaneous choices.** I used the parameters of
   (21) as exact decimals, in order $A_b,q_b,A_o,q_o,z_o,c$ equal to
   $1.000001,2.48933,1.16312,1.34288,1.34305,3.3912$. Then $1<q_o<z_o<2$,
   $q_b>1$, and $A_b>1$ permits $z_b$ close to 1 as in the rough construction.
   My independent rational bounds follow. Both integer columns are in units of
   $10^{-14}$.

| Expression | Lower integer | Upper integer |
| --- | ---: | ---: |
| $A_b\log4-5/2$ | -111370425258575 | -111370425258574 |
| $A_o\log z_o-(z_o-1)$ | 427305720 | 427305721 |
| $c\log z_o-1$ | 21119986896 | 21119986897 |
| $1-c\log q_o$ | 21807714180 | 21807714181 |
| $E$ | -100040772374271 | -100040772374270 |

The check bounds $\exp(t)$ for $0\le t\le2$ between the degree-32 Taylor sum and
that sum plus $t^{33}/(33!(1-t/34))$. Every ratio beyond the first omitted term
is at most $t/34$. It rejects undecided comparisons. Inverting by 64 rational
bisections from $[0,2]$ gives width $2^{-63}$ with maintained endpoints. For
example at $t=1$, $\exp(1)>1+1+1/2=5/2$ and $\exp(1)\le 2+(1/2)/(1-1/3)=11/4<4$,
bracketing the first split for $q_b$ and 4 on opposite sides. The negative
coefficient in row 4 reverses its endpoints. The mixed rational part was
evaluated as $(q_b+q_o+2)/(q_bq_o)-4$. Rounding each interval outward still
proves every one-sided margin of Table 1, including the short gap in row 4. This
inverse exponential method shares neither the supplement's logarithm
transformation nor its tail formula.

**Composition.** Fix these parameters and $\delta=1/2$, then $K_b$ from the
rough construction. Take $L>6$ large, with $K_o=\lceil c\log\ell\rceil$
evaluated at the final $L$. The source first loss relative to $N\rho$ is
$O(4^{K_b}\ell^{-3/2})$. Of the $N$ odds through $2N$, at most $O(N z_o^{-K_o})$
fail regularity by the unrestricted maximal estimate. Relative to $N\rho$ this
costs $O(\ell^{1-c\log z_o})$. The first mixed term relative to $N\rho$ costs
$O(q_b^{K_b}q_o\ell^{c\log q_o-1})$ by the ceiling bound. These three
expressions go to zero **as $L$ grows**. Choose $L$ so the source first loss
costs at most $1/16$, the odd exclusions $1/32$ and the mixed first loss $1/64$
in those units. With $L,K_o$ fixed, take $N$ large enough for source retention,
source second loss at most $1/16$ and mixed remainder at most $1/64$. These last
bounds use **$N$ growing at fixed $L$**. Reading all occurrences of $o_L$ in the
paper with one limit convention would be unsafe.

Let $O$ denote the surviving regular odds and $B$ the rough survivors. Removing
the odd projection of conflicts against $B$ costs no more than the count of
pairs against $S$, at most $N\rho/32$. Odd pairs have even sum and odd product.
The condition for two even members $2b,2d$ to conflict is exactly $b+d\mid2bd$,
excluded by $B$. All mixed edges have lost their odd endpoint. The odd and
doubled parts are disjoint, with total size at least

$$
 N-N\rho/32-N\rho/32+N\rho/8=(1+\rho/16)N.
$$

Thus $\eta=\rho/16$. For integer $X$, taking $N=\lfloor X/2\rfloor$ gives
$(1+\eta)N\ge(1/2+\eta/4)X$ once $X\ge2(1+\eta)/\eta$ and the construction
applies. The odd count is $\lceil X/2\rceil$, so the gain is at least
$\eta X/4-1/2$, eventually at least $\eta X/8$.

### Strongest attack

I tried to create a linear set of mixed conflicts from the omitted $u=1$ block.
For $L=7$, $b=7,a=35$ does give $x=7$ and $u=1$ since $49\mid245$. It lies
outside $a\le4b$, forced by the actual endpoints with $\delta=1/2$. At $L=5$,
$b=5,a=15$ has $u=1$ even within $a\le4b$, so the large-cutoff condition
matters. Neither survives $L>6$ in the required range. For $k=3$ a large rough
prime $a=b$ would have $x=3$ and $x\nmid g$ even though $a+2b\mid3ab$. No step
transfers the $k=1$ argument to that setting. I also tried to realize the
discarded prime of the second erratum. The strict inequality $w<x$ rules it out,
so retaining the extra cost only weakens the upper bound.

### Premises and verdict

The proof needs the actual location and size of $B$ and the witness deletion
from §4, beyond the bare lower bound on $f_2$. These were checked first. It uses
Lemma 3.1 for all integers as well as for rough ones, the common one-variable
estimate, (19), the mixed coordinates and the independent strict inequalities
above. No premise about historical priority or other proofs enters. The local
misdescription in erratum 2 and the overly broad box shorthand do not defeat
either deduction.

**Theorems 1.2 and 1.1 — refutation-failed.**

## Computation, controls and reading limits

I recomputed the five rows directly from the decimal inputs with
`util/check_parameters.py`. Using separate changes to the inputs in its final
call, I observed nonzero exits at rows 1 through 5 respectively for $A_b=1.1$,
$A_o=1.16311$, $c=3.39$, $c=3.4$ and $q_b=2.2$. The row 2 mutation leaves a
positive sign but violates the stronger published margin, which the checker
rejects. Reducing the loop to 63 steps without changing the required width also
failed. Replacing the exponential approximation with degree 1 and its
corresponding geometric bound gave an undecided comparison at $t=2$ against 4
and failed. These tests change only the stream sent to the interpreter. The
retained program is the successful exact one. To repeat the row 4 negative
control from the same directory use
`sed 's/3.3912/3.4/' util/check_parameters.py | nice -n 19 python3 -I -B -S -`.

The supplement takes a different route. For $v=(x-1)/(x+1)$ its series follows
by integrating the geometric series for $2/(1-v^2)$. Beyond 250 terms the
omitted tail is at most $2v^{501}/(501(1-v^2))$. All four $v$ are in $(0,3/5]$
and $(3/5)^{10}<1/100$, proving the claimed width below $10^{-80}$. The rational
inputs reduce to (21), and the displayed test comparisons are in the correct
directions. The separate computations above check the stronger printed margins.
The non-logarithmic checks were addressed algebraically for all the indicated
inputs. In particular odd $a$ alone gives odd $w$ and the coordinate derivation
still works for even $b$ in the supplement. Its converse works for arbitrary
coprime $u,w$ by direct multiplication. For the broader test $w\le4x$, $x\ge5$,
even two copies of a prime above $x$ would force $w>x^2>4x$. The narrower actual
coordinates have no such prime.

The supplied checks have real coverage limitations. The mixed prime-2 comparison
`Fraction(1) == 1` cannot fail. The coordinate dictionary sees each pair once,
so it cannot detect two distinct representations of that pair. Checking the
reduced denominator of $q_o$ alone would not establish independence from a
growing parameter. The p. 9 definitions, the exact gcd inverse and the local
calculation above settle these issues. The programs' finite loops and their
printed labels are not proof of the general lemmas. No supplied execution record
was part of the subject. I did not run the quoted third-party command or certify
any program-output claim. The verdicts concern the two mathematical arguments.

## Checklist verdicts by question

The entries apply to the respective arguments with the common checks above. A
limitation on an unused claim of the supplemental tests is recorded separately
from the mathematical verdict.

| Audit item | Second question, Corollary 4.3 | First question, Theorems 1.2 and 1.1 |
| --- | --- | --- |
| Quantifiers and scope, almost all versus all | Clear. Fixed $L$ gives the claimed bound for each sufficiently large $N$. | Clear. The floor bound covers odd and even endpoints after one threshold. |
| Induction presuming termination | Inapplicable. The grid is covered by a convergent series. | Inapplicable. The successive choices are finite and require no recursive construction. |
| Probabilistic or averaging heuristics | Clear. Markov and a union bound give deterministic counts. | Clear. The upper bounds count actual integer pairs. The auxiliary marked sieve takes a finite expectation pointwise. |
| Circularity or equivalent assumption | Clear. Roughness, regularity and witness counts precede admissibility. | Clear. The construction uses the separately derived rough survivors and no prior estimate of $f_1$. |
| Lost exceptions | Clear. The floor error, regularity tail, both losses and ties are covered. | Clear. All source losses, excluded odds, mixed projection and rounding are charged. |
| Finite or statistical overreach | Clear. All primes and all dyadic scales are treated analytically. No sample inference. | Clear. Computation certifies fixed numbers only. No inference from correlated samples or tested prime lists. |
| Relaxed or averaged objects substituted | Clear. Each deleted member has a counted tuple, with the enlarged nonnegative sum on the upper side. | Clear. The mixed parametrization is exact and removing the odd projection eliminates all actual mixed edges. |
| Model, conventions and entailment | Clear. Distinct positive members and multiplier 2 are used directly. No extension of an axiom system. | Clear. Cancellation for odd sums and doubling give exactly multiplier 1. No classification by syntax or change of model. |
| Uniformity and infinite families | Clear. $K$ precedes $L$, only the interval error and eventual threshold need depend on fixed $L$. The constants in (7) depend on $A,\delta$. | Clear. Both class and box constants are uniform in $L$. With fixed bases, slopes and $\delta$, the remainder after $Q_0$ is independent of the offsets. |
| Extremal conclusions in original units | Clear. The finite maximum exists between 0 and $N$ and is at least $N\rho/8$. No sharpness claimed. | Clear. The maximum exists between 0 and $X$. The gain is checked against $\lceil X/2\rceil$. No optimality claim. |
| Consequences | Clear. A positive lower bound for $f_2(N)/N$ precludes $o(N)$. No infinite-set conclusion. | Clear. The even-interval gain implies the stated eventual positive proportion, including for odd $X$. |
| Quantified hypotheses actually carried | Clear. The full interval, roughness, orientation, coprimality and $D\ge1$ are retained where needed. | Clear. Large $L$, $w/u$ bound, parity, roughness, $Y\ge1$ and the strict parameter conditions were all checked. |
| Composition and premises | Clear. Proposition 2.1 is proved directly and (11) checked by two routes. No native premise. | Clear. The stronger located source, (19), residual sums, margins and budget all compose. No native premise. |
| Computation, exactness and ranges | No essential machine calculation. The common row 1 is also checked exactly. | Clear. Exact rational intervals and outward rounding prove all five stronger table bounds. The auxiliary finite checks have the limits above. |
| Certified brackets and caps | Inapplicable to the analytic construction. The optional explicit row uses the same checked intervals. | Clear. Unresolved exponential comparisons and incorrect widths raise errors. There is no periodic estimate. |
| Failing inputs and failure exits | No required harness. $A_b=1.1$ fails the optional row 1. | Clear for the independent calculation. All five rows have tested failure cases. The supplement's constant check and uniqueness test cannot carry the proof. |
| Reproduction, commands and coverage | Analytic derivation retained. No external run is relied on. | Independent calculation rerun from its own inputs. The submitted execution command is outside the authorized scope and remains unverified. |
| Cached evidence | Inapplicable. No cached input. | Clear. The rerun regenerates every interval and inequality. |
| Source fidelity and verifier quotations | The revised Corollary and the problem agree. No prior ruling was supplied. The earlier version is excluded. | The revised theorem agrees with the target. The second erratum's rationale is wrong as detailed above. No prior ruling was supplied. |
| Verdict words | **refutation-failed** | **refutation-failed** |

**Grading boundary.** These are independent mathematical findings. A distinct
grader evaluates the report and independence. No grading or publication decision
is made here.
