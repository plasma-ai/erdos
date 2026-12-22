---
name: problems/diophantine_problems/E0672/claims/evidence/verify/whole_claim/report
title: Problem 672 — review of the written proof
desc: |
  Whole review of An's written argument and its arithmetic. The
  verdict is refutation-failed for positive common difference.
created: 2026-12-22T05:47:04Z
updated: 2026-12-22T05:47:04Z
---

# Problem 672 — review of the written proof

***

## Subject and independence

I am the independent mathematical reviewer (GPT-6). I had a fresh context
for this proof, no role in constructing or using it and no earlier review
or grade. I tried to break the entire argument, including the transfer to
the question. The subject was frozen on 2026-12-22 at 05:03:01 UTC. I
examined the frozen materials on 2026-12-22 from 05:06 to 05:10 UTC.

- The target is the Statement in
  `wiki/problems/diophantine_problems/E0672/_index.md`. The precise
  assertion and its consequence are the Claim in
  `wiki/problems/diophantine_problems/E0672/claims/2026_12_15_an.md`.
  The convention is positive initial term and positive step, coprime,
  with all lengths at least four and all integer powers of exponent at
  least two and positive base.
- The proof is An Xiru, *Perfect powers in products of consecutive terms
  of a primitive arithmetic progression*, version 1, 15 December 2026,
  [`paper/main.pdf`](https://github.com/dawncx0825/JSP-000546/blob/f099e49fcb2d4271068bc8839af42cb9d3cdacbd/paper/main.pdf), Theorem 1, §§1–4, pp. 1–4, references p. 5.
  The companion is [`scripts/verify.py`](https://github.com/dawncx0825/JSP-000546/blob/f099e49fcb2d4271068bc8839af42cb9d3cdacbd/scripts/verify.py) at the same version.
- Allowed and read were the unchanged frozen extracts in `subject.md`,
  the contract in `verification.md`, the proof copy `an.pdf`, the
  companion `verify.py.txt` (static inspection only) and all supplied
  portions of `es.pdf`, `gyory.pdf`, `euler.pdf`, `st.pdf` and
  `spectral.pdf`. These short names identify the supplied copies.
  Source versions and locations are below. I read the actual extracts,
  including the image of the survey's §2.1. I did not consult live
  files, outside sources, other reviews, prior decisions or private
  arguments. No excluded communication or search result reached me.
  I used no code from the submission. The reasoning, numerical inputs,
  independent check and instructions to rerun it are in this report.

## Restatement and convention

For any positive integers $a,d$ with $\gcd(a,d)=1$ and any integer
$k\ge4$, none of the infinitely many numbers $y^\ell$ with integers
$y\ge1$ and $\ell\ge2$ equals $\prod_{i=0}^{k-1}(a+id)$. This includes
$a=1$, $d=1$, composite exponents and all relative sizes of $a,d,k$.

This answers the question negatively for a positive step, exactly the
convention in the claim and in the cited coprime-progression literature.
A decreasing progression of positive integers reverses to this case,
since $\gcd(a+(k-1)d,-d)=\gcd(a,d)$. There is a genuine ambiguity if
one reads only “arithmetic progression of positive integers” in the
question. If a zero step is allowed, coprimality forces $a=1$. Then
$1,1,1,1$ has product $1=1^2$ under the displayed base convention.
That would refute an unrestricted negative answer including zero step
and base one. It is outside the frozen theorem. If perfect powers must
exceed one, the zero-step case adds no such power.

## Premises and reduction

I derived the following uses from the proof. There are no native claim
dependencies, standing rows to check, pending premises, batch order or
unproved extra hypotheses on the progression. I use the cited literature
on the strength of the statements in the supplied sources. I do not
certify those papers in full.

1. **Claims checked.** Erdős and Selfridge, *The product of consecutive
   integers is never a power*, Illinois J. Math. 19 (1975), p. 292,
   (1) and Theorem 1. Products from $N+1$ through $N+k$ with $N\ge0$
   and $k\ge2$ are never integer powers of exponent at least two.
   Set $N=a-1$ for $d=1$, including $N=0$.
2. **Claims checked.** Győry, Hajdu and Pintér, *Perfect powers from
   products of consecutive terms in arithmetic progression*, Compositio
   [Math. 145 (2009)](https://doi.org/10.1112/S0010437X09004114), pp. 846–847, convention and Theorem 1.1. For
   $3<k<35$ there is no such power with positive initial term and step
   of gcd one. This includes 34 and makes no lower cut on $a$ beyond
   positivity.
3. **Claims checked.** Hirata-Kohno, Laishram, Shorey and Tijdeman,
   *An extension of a theorem of Euler*, undated 29-page [author copy](https://www.isid.ac.in/~shanta/PAPERS/Eulerextn.pdf)
   retrieved 22 December 2026, p. 1, (1) and Theorem 1. The square
   equation is impossible with coprime initial term and step both at
   least two, positive square root and $4\le k\le109$. For $\ell=2$
   and $35\le k\le100$ use this directly when $a\ge2$. For $a=1$
   delete only that unit, retaining the same product, step and gcd,
   with first term $1+d$ and length 34 through 99. Larger even
   exponents need no reduction to squares.
4. **Claims checked through the survey.** Shorey and Tijdeman, *Prime
   factors of arithmetic progressions and binomial coefficients*,
   2007 [author copy](https://pub.math.leidenuniv.nl/~tijdemanr/shoretij.pdf), introduction p. 1 and §2.1 p. 6. For $x,d$ coprime,
   $x>0$, $d\ge2$, $k\ge3$, the survey attributes to [ST90b] the
   bound $P(\prod_{i<k}(x+id))>k$ for the greatest prime factor except
   at $(2,7,3)$. I rely on the survey statement, without inspection of
   the 1990 proof. Put $x=a$. The exception cannot occur. Even if
   concerned about $x=1$, deleting the unit and applying the result to
   $x=1+d$ gives $p>k-1$, all that is needed. The survey discusses
   $d=2$ separately. For $a\ge k+2$ its Sylvester implication applies
   at $x\ge d+k$. Below that cutoff, Bertrand gives a prime in
   $(k,2k]$, strictly below $2k$ since $k\ge35$. It is odd, as is $a$,
   and lies between $a\le k+1$ and $a+2(k-1)\ge2k-1$.
5. **Claims checked for the global theorem, proof partially verified
   for the local material.** OpenAI, *Absolute spectral height
   inequalities on the projective line*, [preprint](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf) of 14 December
   2026, §2 pp. 7–14 and §3.2 pp. 16–18, version supplied. I take
   Theorem 2.1 on p. 9 as an external result. Its global proof is
   outside the extract and unverified here. I use the ring and
   evaluation facts of pp. 7–8, including $\ker\theta=\xi A_{\rm inf}$, and
   the existence, independence of order and continuous extension of
   the weighted pivot sum from Lemma 2.2, pp. 10–11. I checked the
   local arguments needed here for the scalar input, (2.7), Lemma
   2.4 and (3.10) against their supplied derivations. I did not verify
   the foundations of the Witt-vector construction. The precise
   specialization and checks follow. No unrestricted-weight result for
   nonrational marks is used.

For the residual solution put $n=k-1$, $s=\sqrt n$, $X_i=a+id$,
$M=X_n$, $H=\log M$. Use $(j,c)=(3,0.44)$ for $\ell\ge3$, $n\ge34$,
or $(2,0.36)$ for $\ell=2$, $n\ge100$. A prime $p>n$ from item 4
divides a term, so $p\nmid d$ by coprimality. Any two indices it hits would
differ by a nonzero multiple of $p$ of absolute value at most $n$.
Its entire positive exponent in the product therefore occurs in one
term and is divisible by $\ell$. Hence $M\ge p^\ell$ and
$H>\ell\log n\ge j\log n$. No primality assumption on $\ell$ enters.
The other bibliography entries supply no mathematical premise.

## Weakest steps and independent deductions

### 1. From valuations to a stable test

Write $m_p=\max_i v_p(X_i)$ for integer exponents, $\mathcal P=\{p>7:
m_p\ge2\}$, $\Theta=\sum_{7<p\le n}\log p$ and
$Z=(n-4)H-n\log n-\Theta$. For each prime separately, an index
attaining $m_p$ belongs to every nonempty level $p^r\mid X_i$.
At that level $d$ is invertible modulo $p^r$ and successive eligible
indices are spaced by $p^r$. Removing that one index leaves at most
$\lfloor n/p^r\rfloor$ hits. Summing in $r$ bounds the remaining
valuation by $v_p(n!)$. The maximizing index can change with $p$.
Taking logs and using $X_i-iM/n=a(1-i/n)\ge0$ gives
$$
\sum_p m_p\log p\ge\log\left(\prod_i X_i/n!\right)
\ge n(H-\log n).
$$
Remove at most $4H$ for the first four primes. For $p>7$ the remaining
charge $m_p-\mathbf1_{p\le n}$ is zero when $m_p=1$ and nonpositive
when $m_p=0$. Thus $\sum_{\mathcal P}m_p\log p\ge Z$. With
$f(m)=\sqrt{m^2-1}-m/2$, the ratio $f(m)/m$ increases, exceeding
$0.36$ at 2 and $0.44$ at 3. The dangerous case is $m=2$, $j=3$.
Here $p>n$ is impossible by the single-index argument. Only one
unit of exponent needs covering and $f(2)>0.72>0.44$. Consequently
$\sum_{\mathcal P}f(m_p)\log p\ge cZ$ with just one deduction of
$\Theta$.

For the product of primes through $n$, the part above $\lceil n/2\rceil$
divides the middle binomial coefficient. Its bound $2^n$ improves to
$2^{n-1}$ for odd $n$ by the two equal central terms. Multiplying
by $4^{\lceil n/2\rceil}$ yields at most $4^n$ in either parity.
This induction decreases for $n\ge2$ and starts at 1. Thus
$\Theta<1.4n$, and
$$
Z/(nH)>1-4/n-1/j-1.4/(j\log n)>0.3
$$
by monotonicity and the endpoint checks below.

Use the height theorem with $E=\mathbb Q$ (each local degree weight
is 1), the constant mark $P=[a:d]$ and order two on $[1,T)$,
$T=4s$, zero off this interval. Its masses against $dz/z^2$ and
$dz/z$ are $R=2(1-1/T)$ and $B=2\log T$. The primitive rows
$\alpha_i=(-i,1)$ with complement $(1,0)$ form integral bases of
determinant $-1$. They represent distinct lines and none represents
$P$ since $X_i>0$. For each selected $p$ use a maximizing $i$ and
$w_p=\sqrt{m_p^2-1}\log p/(2s)$. The other weights vanish. Only
finitely many are positive. Their sum satisfies
$$
W\ge\sqrt3 Z/(4s)>3sH/40>\max\{2,H/s\},
$$
using $s>5$, $H>7$ and $n\ge34$. In particular $W>R$. Even if
several primes select the same line, the product of their maximal
prime powers divides that one $X_i$. Its line mass is at most
$H/(2s)<W/2$. The mark has mass $R<(W+R)/2$. This is the full
half-mass condition on *every* line.

Put $b=n/2$. The real matrix acts on a row by
$(x,y)\mapsto ((x+by)/\sqrt b,\sqrt b\,y)$, with determinant one.
The finite corrections vanish on primitive rows. The difference
$M^2-(a+bd)^2-b^2d^2=2bd(a+bd)$ is positive and
$b+(b-i)^2/b\le2b$. Thus $h(P)\le H-\log(b)/2$ and
$h(\alpha_i)\le\log s$.

### 2. Normalization, unused primes and the strongest attack

For a finite Galois extension $E/\mathbb Q$ and $L\in\mathrm{SL}_2(\mathbb R)$, Theorem
2.1 for stable step data bounds the local-degree-weighted sum of
$D_v^0-C_p^0/2-w_vh(\alpha_v)$ by the order-weighted mark height
integrated against $dR$ plus $(C_P+D_P)/2$. Here the stability
test above has one conjugate, and $D_p^0$ is the pivot sum with
the factor $p^{-r}$ at slot $z=p^r u$, $1\le u<p$. Formula (2.2)
counts both orders at $z$ and $z/p^h$ on $[p^h,T)$, giving
$C_p=4\log p\sum_{h\ge1}(p^{-h}-1/T)_+$ and $C=\sum_p C_p$.
Only $p<T$ can contribute to $C$. The single interval in (2.3) gives
$R(\mathcal H(T)-\Gamma_0)$, with
$\mathcal H(T)=\log(T/(T-1))+\log T/(T-1)$ and
$\Gamma_0=\gamma+\log(2\pi)$. The sign in (2.4) is negative
because complex conjugation fixes this mark. The factor $1/4$
cancels the product of orders. With $t=1/T$ the reciprocal variables
give the *full* square integral
$$
D(T)=\int_t^1\int_t^1\frac{dx\,dy}{x+y}
=F(2)+F(2t)-2F(1+t),\qquad F(x)=x\log x,
$$
by $F''(x)=1/x$. Thus $A=R(\mathcal H(T)-\Gamma_0)-D(T)$
and the theorem's right side is $Rh(P)+A/2$.

**Strongest attack.** Treating the slots separately at every prime
would lose exactly the scalar contribution on which the short range
relies. I tested whether joint readings at weight zero really recover
it even for primes dividing $d$ and repeated layers. Without shifts the
lattice is the full two-column lattice. Bézout completes the fixed
primitive row $(a,d)$ to a unimodular matrix over the integers.
Thus every reading tests the same single coordinate, with its exact
rational lift. The other coordinate cannot improve any pivot. After
one layer at slot $r$ the scalar kernel acquires a factor $\xi_r$.
At a later layer the previous factors at that same slot cancel in
the layer division. Each earlier layer at $q\ne r$ contributes
$p^{-\max(q,r)}\log p$ by (2.5). Each unordered pair of distinct
slots supplies four such contacts, counted once per pair of layers.
Changing variable to the higher frequency gives precisely $C_p$.
For instance $T=4\sqrt{34}$ and $p=7$ have only the pair of slots
$u,7u$ for $1\le u<T/7$. Their four contacts integrate to
$4\log7(1/7-1/T)$. Hence at every unused prime
$D_p^0=C_p$ and the net term is $+C_p/2$.

For a separate application take identity metric, mark $[1:0]$,
basis $(0,1),(1,0)$, and put weight $R$ at a single prime, zero
elsewhere. Both lines have mass exactly half, permitted by the
theorem, and height zero. Only the negatively shifted scalar column
is read. Its shift subtracts $zw_p/2$ per layer, totaling $w_pB/2$
against $dR$, with the same contacts. Consequently
$(C-BR)/2\le A/2$, precisely the part of (3.10) required. This check
uses no conclusion about the original progression.

### 3. Selected primes, separation and composition

Fix $p\in\mathcal P$ and write $m=m_p$, $w=w_p$, $u=\log p$.
As $p\nmid d$, the mark is represented in the chosen basis by
$\alpha_i+z_0(1,0)$ with $z_0=X_i/d=p^m v$, $v$ a rational
$p$-adic unit. The rational coordinate lifts to itself. Its denominator is a
unit in the Witt ring $A_{\rm inf}$ and $v-\langle v\rangle\in\xi A_{\rm inf}$ by evaluation.
Using $\langle p\rangle^m\langle v\rangle$ as bracket, split the
difference into $p^m(v-\langle v\rangle)$ and
$(p^m-\langle p\rangle^m)\langle v\rangle$. Division by
$\xi=p-\langle p\rangle$ and evaluation give an integral multiple
of $p^m$ plus $mp^{m-1}v$. Even when $p\mid m$, the valuation is
at least $(m-1)u$. A bracket change affects the coefficient only at
valuation at least $mu$.

In Lemma 2.4 use $c_{\rm loc}=mu$, $d_{\rm loc}=(m-1)u$.
For $x=zw$, the first isolated pivot is
$r=\min(x/2,mu-x/2)$. Cancellation with the smaller column leaves
a second value of valuation $\nu(\partial z_0)-r$, while the
chosen column multiplied by $\xi$ again gives $r$. Their minimum
plus $r$ is bounded below by $\min(x,(m-1)u,2mu-x)$.
Imposing conditions from other slots shrinks kernels, so (2.7)
preserves this lower bound on the joint **pivot sum**. Singleton
grouping uses finitely many pieces for each prime. Real shifts
follow by continuity and the slot factor converts the base measure
to $dz/z^2$. The whole subtraction $C_p/2$ still applies.

The two transitions $z_\pm=2s\sqrt{(m\pm1)/(m\mp1)}$ lie between
$2s/\sqrt3$ and $2s\sqrt3$, hence strictly inside $(1,T)$.
Integrating the three pieces yields
$$
w\log z_- +(m-1)u(1/z_--1/z_+)
 +2mu(1/z_+-1/T)-w\log(T/z_+).
$$
The reciprocal terms sum to $2w-2mu/T$, and $z_-z_+=4s^2$.
Thus $D_p^0\ge w\log s+f(m)u/s$. Summing and subtracting flag
heights gives a left side at least
$cZ/s-C/2+\sum_{p\notin\mathcal P} C_p$. With
$C_*=C_2+C_3+C_5+C_7$ this proves
$$
cZ/s\le Rh(P)+(A+C)/2-C_*
\le RH+R(\log(4\sqrt2)+\mathcal H(T)-\Gamma_0)-D(T)-C_*,
$$
since $C\le A+BR$ and $T/\sqrt b=4\sqrt2$.

## Range closure and numerical reproduction

Since $16\cdot34>23^2$, we have $T>23$ and $R>44/23$.
The derivative $\mathcal H'(T)=-\log T/(T-1)^2$ is negative,
the square of integration for $D$ grows and each contact is
nondecreasing. At 23 the active powers for $C_*$ are
$2,4,8,16$, $3,9$, $5$ and $7$. Their four sums of
$1/p^h-1/23$ are $281/368,74/207,18/115,16/161$.
The independent bounds below give $\Gamma_0>2.4$,
$\log(4\sqrt2)<1.74$, $\mathcal H(23)<0.19$,
$D(23)>1.08509$ and $C_*(23)>5.46925$.
Already $(44/23)(2.4-1.74-0.19)+1.08+5.46>7.3$.
In particular the coefficient multiplying $R$ is negative, so its
lower bound gives the required upper bound $cZ/s<RH-7.3$.

In the short intervals the prime bounds are checked below. Only
37 and 41 change the sum after 34 through 42. On 100 through 119
the sum at 119 is less than 110. Take $\lambda=0.7,1.4$ on
$34\le n\le42,n\ge43$ respectively for $j=3$, and $1.1,1.4$
on $100\le n\le119,n\ge120$ for $j=2$, so $\Theta\le\lambda n$.
The coefficient of $H$ in $cZ/s-RH+7.3$ equals
$cs-2-(4c-1/2)/s$, increasing and positive at the relevant left
endpoint. Substituting $H\ge j\log n$ now bounds this expression
below by
$$
G(s)=2\log s\left((j-1)cs-2j-\frac{j(4c-1/2)}s\right)
 -c\lambda s+7.3 .
$$
Its derivative exceeds $2(j-1)c\log s-4j/s-1.4c$, since
$2(j-1)c$ and $2j(4c-1/2)(\log s-1)/s^2$ are positive.
That lower bound increases and starts positive. For $n=34,43,100,120$
the check gives strict lower bounds on $G(\sqrt n)$ of $0.15448$,
$0.22947$, $0.63215$ and $0.68732$ respectively. Thus the expression is positive
throughout every interval, contradicting the strict negative upper
bound.

### Independent arithmetic

This check uses rational Taylor polynomials for the exponential in
place of the submission's logarithm series. It proves each proposed
log bracket $[a,b]$ by $e^a<x<e^b$. For $0<a<5$ the omitted terms
after degree 32 are at most $a^{33}/(33!(1-a/34))$ by their ratios.
For the prime products only a lower bound on the exponential is
needed. Sieving to 119 suffices since $11^2>119$. This product test
avoids accumulating prime logarithm errors. For $\pi$, the tangent
addition formula gives $\pi/4=\arctan(1/2)+\arctan(1/3)$, and six
alternating terms in each give a lower bound. The sequence
$\sum_{i\le N}1/i-\log(N+1)$ increases strictly to $\gamma$ by
$\log(1+x)<x$.

I eliminated square roots from the endpoint tests using signs before
squaring. In particular $G(\sqrt n)>q$ is equivalent to
$$
((j-1)cn-j(4c-1/2))\log n-c\lambda n
 >\sqrt n\,(2j\log n-7.3+q).
$$
The code compares a positive lower bound on the left to an upper
bound on the right. Thus a wrong root rounding rule or the wrong
sign choice for the original log multiplier cannot transfer directly
from the submission.

The following Python 3.9+ block contains all input. From the directory
containing `report.md`, run

```sh
nice -n 19 python3 -I -B -c 'from pathlib import Path; f=chr(96)*3; exec(Path("report.md").read_text().split(f+"python\n")[1].split(f)[0])'
```

```python
from fractions import Fraction as Q
from math import factorial, prod

def check(ok, name):
    if not ok:
        raise ValueError(name)

def poly(x, k):
    y = 1
    for i in range(k, 0, -1):
        y = 1 + x*y/i
    return y

def log_bounds(x, u):
    a = Q(u, 10**8)
    b = a + Q(1, 10**8)
    check(0 < a < b < 5, x)
    tail = a**33 / factorial(33) / (1 - a/34)
    check(poly(a, 32) + tail < x < poly(b, 32), x)
    return a, b

table = {2:69314718, 3:109861228, 5:160943791, 7:194591014,
         22:309104245, 23:313549421, 24:317805383,
         34:352636052, 43:376120011, 100:460517018,
         101:461512051, 120:478749174, Q(157,25):183736998}
L, U = {}, {}
for x, digit in table.items():
    L[x], U[x] = log_bounds(x, digit)

pi0 = 4*sum(Q((-1)**i, (2*i+1)*d**(2*i+1))
            for d in (2,3) for i in range(6))
check(pi0 > Q(314,100), "pi")
gamma0 = sum(Q(1,i) for i in range(1,101)) - U[101] + L[Q(157,25)]
h = Q(23,22)*U[23] - L[22]
D = (48*L[2] + 46*L[23] - 48*U[24])/23
C = 4*(Q(281,368)*L[2]+Q(74,207)*L[3]+Q(18,115)*L[5]+Q(16,161)*L[7])
check(gamma0 > Q(240,100) and 5*U[2]/2 < Q(174,100), "height")
check(h < Q(19,100) and D > Q(108509,100000), "integrals")
check(C > Q(546925,100000), "contacts")
check(44*(240-174-19)+23*(108+546) > 23*730, "loss")
check(2*U[2] < Q(14,10) and L[34] > Q(35,10)
      and L[100] > Q(46,10), "basic logs")
check(3 > (2*Q(86,100))**2 and 8 > (3*Q(94,100))**2, "f")

sieve = set(range(2,120))
for d in range(2,11):
    sieve.difference_update(range(d*d,120,d))
for n in [*range(34,43), *range(100,120)]:
    limit = Q(7*n,10) if n < 43 else Q(110)
    check(prod(p for p in sieve if 7 < p <= n) < poly(limit, 240), n)

for n,j,lam,g in [(34,3,7,15448), (43,3,14,22947),
                  (100,2,11,63215), (120,2,14,68732)]:
    c = Q(44 if j == 3 else 36, 100)
    a, b = L[n], U[n]
    check(1-Q(4,n)-Q(1,j)-Q(14,10)/(j*a) > Q(3,10), "Z")
    coef = c*(n-4)+Q(1,2)
    check(coef > 0 and coef**2 > 4*n, "coefficient")
    slope = c*((j-1)*a-Q(14,10))
    check(slope > 0 and n*slope**2 > (4*j)**2, "derivative")
    v = (j-1)*c*n - j*(4*c-Q(1,2))
    left = v*a - c*Q(lam,10)*n
    right = 2*j*b - Q(73,10) + Q(g,10**5)
    check(v > 0 and left > 0 and right > 0 and left**2 > n*right**2,
          ("G",n))
print("All inequalities certified")
```

The check returned `All inequalities certified`. Negative controls
each exited 1 with an exception. To repeat one, change just the
indicated input in memory before execution. Raising `69314718` by
one invalidates the bracket for 2. Raising the lower targets for
$\pi,D,C_*$ from `314,108509,546925` to `315,108510,546926`
respectively fails each corresponding check in isolation. Using
$0.68n$ in place of $0.7n$ fails at 41. Increasing the $Z$ fraction
to $0.31$ fails in the square range. Increasing `15448` to `15449`
fails at 34. There is no step cap or floating-point comparison
in the certificate.

The supplied companion uses exact fractions, integer square roots
and a geometric tail after twenty terms of the odd log series.
For $v=(x-1)/(x+1)\in[0,1/3]$ that tail is at most
$2v^{41}/(41(1-v^2))$ by bounding the denominators below by 41.
Its sign choice for multiplying a log interval is correct. Its
prime loops, powers and four endpoints cover the stated checks.
This is static coverage only. Python optimization would remove
the companion's assertions, including `assert __debug__`, so its
printed success message alone would be insufficient evidence.
I executed only my independent arithmetic.

## Checklist verdicts

- **Quantifiers and scope — clear under the stated convention.** All
  lengths and exponents are covered. There is no almost-all, density,
  exceptional-set or limiting upgrade. I tested the unit start, the
  sole exceptional triple, both step signs and the zero-step ambiguity
  above.
- **Circularity — clear.** None of the reductions assumes the general
  claim. The induction on the prime product decreases. The second
  application of the spectral theorem uses independent coordinate data.
- **Model and convention changes — clear.** This is an entailment
  for the actual primitive rows and progression. No relaxed system,
  convergence surrogate or classification by syntactic similarity
  enters. The local coefficient and full joint contact were checked
  in the source conventions.
- **Finite and statistical overreach — clear.** Finite cases serve
  only their stated intervals or endpoints. There is no inference
  from samples, correlated observations, averages or heuristics.
- **Uniformity — clear.** The constants depend only on the indicated
  case and range. The derivative and binomial arguments cover the
  infinite tails. For each solution tested the supported weights,
  contact primes and slots per prime are finite, with no exchange of
  uncontrolled limits. The flag mass bound uses the actual product
  dividing one term even for an arbitrary number of selected primes.
- **Extremal conclusions — clear.** The maxima are attained among the
  $n+1$ terms. The local minima, transitions and endpoint inequalities
  were checked in their original units. No sharpness or infinite
  extremum is claimed.
- **Consequences and composition — clear for positive step.** The
  two inequalities for $cZ/s-RH+7.3$ conflict on the entire domain.
  The answer to the question inherits the stated step convention.
  Every required source interface is above. No numerical result
  substitutes for a missing deduction.
- **Computation — clear for the independent certificate.** The
  bracket proofs, signed comparisons, failure examples and nonzero
  exits are given above. There are no uncertified caps or periodic
  windows. Optimized execution of the source companion carries no
  weight.
- **Reproduction — clear within the assignment.** The retained block
  recomputes from its inputs with no cache. I reran it. No author
  execution, empirical coverage tally or build is asserted. There is
  no batch or second-cycle obligation.
- **Source and verdict fidelity — clear.** Each theorem was checked
  at the named location to the stated depth. There was no quoted
  previous verdict in the subject. Standing prose and any comparison
  with earlier reports are outside this blind review. The verdict is
  spelled out below.

## Verdict and grading

**refutation-failed** for Theorem 1 and its negative answer under
the positive-step convention. I found no unsupported essential
deduction from the identified external results. This verdict does
not establish the global spectral theorem independently or certify
a formalization. A separate grader must assess this review.
