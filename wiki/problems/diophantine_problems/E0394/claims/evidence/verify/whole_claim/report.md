---
name: problems/diophantine_problems/E0394/claims/evidence/verify/whole_claim/report
title: "Problem 394 — independent review of the written proof"
desc: |
  Independent review of 22 December 2026. The verdict was
  refutation-failed for Koch's Theorem 1 and for its application to
  both questions of Problem 394.
created: 2026-12-22T05:07:13Z
updated: 2026-12-22T05:07:13Z
---

# Problem 394 — independent review of the written proof

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6), in a fresh context
separate from authorship and grading. I had no part in constructing the
argument. I was asked to refute the theorem, its proof or either application.

**Subject.** The freeze was 2026-12-22 04:58:19 UTC. I examined the supplied
text on 2026-12-22 at 05:01:29 UTC. The repository subjects are the Statement
in `wiki/problems/diophantine_problems/E0394/_index.md` and the Claim in
`wiki/problems/diophantine_problems/E0394/claims/2026_12_12_koch.md`,
including sharpness and the consecutive-length ratio. The convention is
positive integer starting points and each fixed integer length at least two.
The written proof is Theorem 1 and its entire argument in Koch, *The average
order of the least starting point of a divisible product of consecutive
integers*, 12 December 2026, [Zenodo 25129805](https://doi.org/10.5281/zenodo.25129805),
`Koch-394-source.zip`, `main.tex`. My line references use the supplied copy
`koch.tex`. Independent checks and derivations are below. The proof uses no
computational evidence.

**Reading boundary.** I read the frozen extraction (`subject.md`), review
contract (`verification.md`), all of `koch.tex` and the two supplied
single-page extracts (`mertens.pdf` and `prime-counting.pdf`, identified
below). This was the full permitted mathematical read set. I used those
unchanged copies throughout. I did not inspect a live checkout, retrieve
sources, run manuscript code or consult other reviews. I received no private
argument, prior verdict or excluded communication. The bibliographic
identifications are those of the supplied extraction. I did not authenticate
the copies against remote files. The historical comparisons and supplementary
examples supply no premise and are outside the verdict.

## Restatement

For each integer $n\ge1$, let $t_k(n)$ be the first positive integer $m$
for which the product of the $k$ integers from $m$ through $m+k-1$ is a
multiple of $n$. It exists since $m=n$ works. For each fixed integer
$k\ge2$ there are $0<c_k\le C_k<\infty$ and $x_k$ such that for every
real $x\ge x_k$,

$$
c_k x^2(\log x)^{1/k-1}\le S_k(x)=\sum_{1\le n\le x}t_k(n)
\le C_k x^2(\log x)^{1/k-1}.
$$

The largest attainable logarithmic saving exponent for the first question
is $1/2$. For each such $k$, $S_{k+1}/S_k$ lies between positive
$k$-dependent multiples of $(\log x)^{-1/(k(k+1))}$ eventually, hence
tends to zero. This asks for neither a leading constant nor uniformity as
$k$ grows. The extracted question leaves the domain of $m$ implicit.
Allowing $m=0$ as the least nonnegative start would make all sums zero
and the ratio undefined. The supplied positive convention matters.

## Premises and reading depth

There is no native claim consumed, pending dependency, batch order or
conditional hypothesis. I checked the proof and both consequences for
such uses. The earlier results cited in the introduction play no part.
The two lemmas in the manuscript are proved there and checked below.
I use elementary integer factorization, the Chinese remainder theorem,
finite inversion, translation invariance of uniform measure and elementary
inequalities. The analytic inputs are as follows.

- **Prime counts, claims checked.** Thorner and Zaman,
  [arXiv:1803.02823v3](https://arxiv.org/abs/1803.02823v3), p. 1,
  (1.1)–(1.2). For a Galois extension $L/F$, these count unramified prime
  ideals of $F$ of norm at most $T$ with Frobenius in the given conjugacy
  class $C$ of $G$. For $\log T\gg(\log D_L)^2/n_L+n_L(\log n_L)^2$,
  the count is
  $$
  \frac{|C|}{|G|}\left(\operatorname{Li}(T)
  -\theta_1\operatorname{Li}(T^{\beta_1})
  +O(T\exp(-c_1\sqrt{\log T/n_L}))\right),
  $$
  with $c_1>0$, $D_L$ the absolute discriminant, $n_L$ the absolute
  degree, and $\theta_1\in\{-1,0,1\}$ zero in the absence of the possible
  exceptional zero. For $L=F=\mathbb Q$ the group and class have size
  one, $D_L=n_L=1$, and all rational primes occur with norm $p$.
  The range holds for large $T$. A possible fixed $\beta_1<1$ gives a
  term $o(T/\log T)$, as does the exponential error. Only (1.2), the
  unconditional estimate, is used. The extract states this literature
  result. I did not review its proof.
- **Prime reciprocals, claims checked.** Villarino,
  [arXiv:math/0504289v3](https://arxiv.org/abs/math/0504289v3), p. 4,
  Theorem 3 states that $\sum_{p\le y}1/p-\log\log y$ has a finite limit
  as $y\to\infty$. Thus $\sum_{p\le y}1/p=\log\log y+O(1)$ for $y\ge3$.
  This is all that the product estimates consume. Theorem 4 prints an
  $O(1/\log y)$ remainder but its formula for $B$ sums
  $\log(1-1/p)+1/p$, strictly negative term by term, inconsistent with
  the positive decimal on the same page. I exclude that identification
  of $B$ and use no numerical value. No proof of these theorems was
  supplied. As a cross-check, (1.2) above gives $R(T)=\pi(T)-
  \operatorname{Li}(T)$ with $R(T)/T\to0$ and
  $\int_2^\infty |R(T)|\,dT/T^2<\infty$ by the exponential decay in
  $\sqrt{\log T}$ and the fixed power saving in the possible extra term.
  In the partial summation identity
  $\sum_{p\le y}1/p=\pi(y)/y+\int_2^y\pi(T)\,dT/T^2$, the
  $\operatorname{Li}$ terms give $\log\log y$ plus a constant by integration by
  parts. This also proves the needed reciprocal estimate without the disputed formula.

In particular, taking logarithms and using $\sum_p p^{-2}<\infty$ yields
$\prod_{p\le y}(1+1/(kp))\asymp_k(\log y)^{1/k}$, also after deleting
$p\le k$ for fixed $k$. The other prime sum in lines 166 and 192 follows
without further literature. For $y\ge2$,

$$
(y/2)\sum_{p\le y}\frac{\log p}{p}
\le \sum_{p\le y}\lfloor y/p\rfloor\log p
\le \log(\lfloor y\rfloor!)\le y\log y .
$$

## Weakest steps and independent derivations

### 1. Replacing the discrete grid and controlling collisions (lines 42–106)

Fix squarefree $a$ with primes $p>k$, $s=\omega(a)$ and $K=k^s$.
Take independent $\theta_p$ uniform on $\{1/p,\ldots,(p-1)/p\}$. For
$w\in\{0,\ldots,k-1\}^s$, let $X_w=\sum_{p\mid a}w_p\theta_p$ modulo
one. Let $G$ be the smallest representative in $(0,1]$ among all $X_w$.
The words share grid variables, so I tested the fourth power of the sum
of centered indicators one ordered quadruple at a time. Group the
prime positions by the four digits at that position. For a nonempty group
of product $Q$, multiplying its sum by $Q$ gives modulo each constituent
prime a uniform nonzero residue times a unit. The sum modulo one is
therefore uniform on the reduced fractions with denominator $Q$, and
disjoint groups are independent. Inclusion-exclusion counts reduced
numerators in an initial interval of length $uQ$ with error at most
$2^{\omega(Q)}$ from $u\varphi(Q)$. Dividing by $\varphi(Q)$ bounds the
distribution error by $O(Q^{-1/2})$, since $2\sqrt p/(p-1)\le1$ for
$p\ge7$ and smaller factors cost an absolute constant together.

A uniform quantile and the reduced fraction at that quantile differ by at
most this distribution error, by taking the two one-sided limits at a jump.
Use separate quantiles for groups with $Q>K^{20}$. Movement of each word
on the circle is $O_k(K^{-10})$ since there are at most $k^4$ groups and
digits are bounded. The other groups together use at most
$H=O_k(s/\log(s+2))$ positions. Indeed, a group of size $m$ has product
at least $(m+1)!$, whose logarithm is at least $(m/2)\log(m/2)$ for
$m\ge2$. Compare with $20s\log k$ and sum over the bounded number of
groups. Choose one such integer $H$ independently of the quadruple.
For fixed $C\ge1$, $\sum_{j\le H}\binom sj C^j=\exp(o_k(s))$ for the
constants used here, since its logarithm is at most
$\log(H+1)+H\log(esC/H)$ for large $s$. Thus removing words supported on
at most $H$ primes leaves at least $K/2$ words for large $s$.

Condition on all small-group variables. Each retained word sees a nonzero
integer multiple of a uniform circle variable, hence is uniform after
replacement. For $f_t=1_{(0,t)}-t$, a change needs the new position
within the movement bound of $0$ or $t$. A union bound gives
$O_k(K^{-10})$ error per product since $|f_t|\le1$. A single coupling
for all words is unnecessary. Linearity sums this error over at most
$K^4$ terms of the original fourth moment.

Let $W$ be the real span of the large rows and $d$ its rank. The map
from the independent uniform variables to the four positions is an
integer matrix modulo one, followed by a fixed shift. A projection of
rank $d$ onto $d$ coordinates is onto the corresponding torus, since
every real lift has a preimage before reduction. Translation invariance
then gives independent uniforms even if a nonzero minor has absolute
value greater than one. If coordinate $i$ is independent of the other
three as a functional on $W$, some input direction moves only $i$ and
can translate it by any amount. Averaging over that translation kills
the centered product. Rank zero is impossible by retention and rank
four thus contributes zero. At ranks $1\le d\le3$, keeping a basis of
coordinates bounds the absolute expectation by $(2t)^d$ since
$\int |f_t|=2t(1-t)$ and all unused factors have modulus at most one.

For fixed $k$ the spans form a finite list. For a given span there are
$m_W\le k^d$ allowed rows in it, by injective projection. At most $H$
positions fall outside, giving at most
$m_W^s\sum_{j\le H}\binom sj k^{4j}$ quadruples. For $m_W<k^d$ the
ratio to $K^d$ is $O_k(e^{-c_k s})$ with $c_k>0$. In the equality case
the projection covers the entire digit cube. Each other coordinate is
a linear form with nonnegative integral coefficients by evaluation at
the unit vectors. Their sum is at most one by evaluation at the top
corner. Retention excludes zero, so each coordinate copies one basis
coordinate. A singleton class vanishes by centering, leaving $d\le2$.
If all copies agree at every prime, the count is at most $K^d$.

For any other such quadruple, fix a differing pair in one class before
sampling. Their difference $D$ comes entirely from small groups. On
the nonempty set of differing primes every digit difference is a unit.
For their product $Q$, the same residue argument gives

$$
\Pr(\|D\|\le t)\le 2\lfloor tQ\rfloor/\varphi(Q)
\le 2t\,2^H .
$$

The zero residue is absent. Given the small-group variables, the pair is
$(u,u+D)$ with $u$ uniform, independently of one representative of each
other class. For $\|D\|>t$, $0<t\le1/2$, the integral of the absolute
pair product is $2t^2(1-t)+(1-2t)t^2\le3t^2$ by disjointness.
Otherwise it is at most $2t$. Dropping unused factors and averaging
gives $(2t)^{d-1}(3t^2+4t^2 2^H)$. This leaves a factor of $t$ even
after allowing $\exp(o_k(s))$ choices of exceptional positions.

Let $u=Kt$ and sum centered indicators over retained words. On $G>t$
the absolute sum is at least $u/2$. Dividing the moment bounds just
derived by $(u/2)^4$ bounds the miss probability on $1\le u\le K/2$
by a $k$-dependent multiple of

$$
K^{-6}u^{-4}+u^{-3}+u^{-2}
+e^{-c_k s}(u^{-3}+u^{-2}+u^{-1})
+K^{-1}e^{o_k(s)}(u^{-2}+u^{-1}).
$$

Integration with $dt=du/K$ costs $O_k(1/K)$, since the logarithms
from $u^{-1}$ are absorbed by the respective decays. At $u=K/2$
the same bound is $O_k(1/K)$ and monotonicity covers the upper tail.
The lower tail has length $1/K$. Thus $\mathbb E G\ll_k K^{-1}$.
For bounded $s$ including $s=0$, $G\le1$ suffices after increasing the
constant. The representative of zero is always $1$.

### 2. Sieve and transfer to actual starting points (lines 108–166)

Put $\alpha=1/10$. For positive $a\le X^\alpha$, a unit class $v$
modulo $a$ and $2\le z\le X^{\alpha/2}$, let $\mathcal D$ and $B$ be
as in lines 117–122. For the given weights, $\lambda_1=1$ by
squarefreeness and $|\lambda_d|\le d$ by bounding the defining subsum
by $B$. In $\sum_{r\mid d,\ d\in\mathcal D}\lambda_d/d$ the coefficient
of $\mu(h)/(B\varphi(h))$ for $r\mid h$ is
$\sum_{r\mid d\mid h}\mu(h/d)=1_{h=r}$. All intermediates occur by
divisor closure. On an integer with no prime factor at most $z$, only
the term $d=1$ survives, so the squared weight majorizes its indicator.

For the pair $d,e$, the two congruences on $b$ give one class modulo
$a[d,e]$ by coprimality. The interval ends at $X/a$, accounting for the
second factor of $a$ in $X/(a^2[d,e])+O(1)$. Summing errors costs
$O((\sum_{d\le z} d)^2)=O(z^4)$. Using
$1/[d,e]=\sum_{r\mid d,e}\varphi(r)/(de)$ and the inversion, the main
term is

$$
\frac{X}{a^2 B^2}\sum_{r\in\mathcal D}\frac{1}{\varphi(r)}
=\frac{X}{a^2 B}.
$$

The reciprocal mass over all integers of radical $r$ is
$\prod_{p\mid r}1/(p-1)=1/\varphi(r)$, so $B$ dominates the harmonic
sum to $z$ coprime to $a$. The full harmonic sum to $z$ is at most that
coprime sum times $a/\varphi(a)$ by extracting all powers of primes
dividing $a$ and allowing that part unrestricted size. Thus
$B\ge(\varphi(a)/a)\log z$. The target $X/(a\varphi(a)\log z)$ is
$\gg X^{4/5}/\log X$, absorbing $z^4\le X^{1/5}$. This proves the
required uniform per-class upper bound, including $a=1$.

Now extract $D$ from $n$ as the full powers of primes at most $k$ or
with exponent at least two. Then $n/D$ is squarefree and coprime to $D$.
The product for $\sum_D D^{-3/4}$ has finitely many ordinary geometric
factors at $p\le k$ and factors $1+O(p^{-3/2})$ elsewhere, so converges.
The cost for $D>x^{1/4}$ is at most $x^2\sum_{D>x^{1/4}}D^{-1}
\ll_k x^{2-1/16}$ by counting multiples and using $t_k(n)\le n$.

For smaller $D$, put $X=x/D\ge x^{3/4}$. Take the longest initial
prime segment of $n/D$ of product $a\le X^\alpha$ and write $n=Dab$.
When $b=1$ the cost is at most $xX^\alpha$. Otherwise $q$, the least
prime factor of $b$, satisfies $aq>X^\alpha$. For a word $w$, take
the least positive $u$ with $u\equiv-w_p(Db)^{-1}\pmod p$ at each
$p\mid a$. Then $Db$ divides the first factor and every $p\mid a$
divides its designated factor. The Chinese remainder idempotent at $p$
is $(a/p)((a/p)^{-1}\bmod p)$, so $u/a$ is precisely the representative
in $(0,1]$ of the grid sum in lines 145–149. Minimizing yields
$t_k(n)\le nG\le xG$. For $a=1$ this is $u=1$.

For fixed admissible $D,a$, varying a unit $b\bmod a$ permutes each
nonzero prime residue by inversion and multiplication by a fixed unit.
The **unweighted** unit-class average of $G$ is therefore exactly the
grid expectation. Actual $b$ need not be equidistributed. In a range
forcing $q>z$, use positivity and the sieve per class to get

$$
\sum_b G\ll\frac{X}{a\varphi(a)\log z}
\sum_{v\bmod a,\ (v,a)=1}G(v)
\ll_k\frac{X}{a k^{\omega(a)}\log z}.
$$

For $q>X^{\alpha/2}$ take $z=X^{\alpha/2}$ and sum using the product
bound in Premises. For smaller $q$, the intervals
$(\sqrt y,y]$, $y=X^{\alpha/2^{j+1}}$, $j\ge0$, partition the range
down to $1$. In a nonempty interval $y\ge3$, $q>\max(2,\sqrt y)=z$
since $q>k$, and $\log z\ge(\log y)/2$. All primes of $a$ are below
$q$, and $a>X^{\alpha/2}$. The weight
$(a/X^{\alpha/2})^{1/\log y}\ge1$ gives the factor
$\exp(-2^j)$ times the product with $p^{1/\log y}/(kp)$ in place of
$1/(kp)$. Its logarithmic increase is bounded by
$(e-1)\sum_{p\le y}(\log p)/(kp\log y)=O_k(1)$ by convexity and the
factorial bound above. Relative to $X(\log X)^{1/k-1}$ the resulting
sum of $G$ costs $O_k(e^{-2^j}2^{(j+1)(1-1/k)})$ per interval, a
summable series. Multiplying by $x$ absorbs the $b=1$ contribution
in $O_k(xX(\log X)^{1/k-1})$. Now $\log X\asymp\log x$ and
$\sum_D 1/D<\infty$, giving the asserted upper bound including the tail.

### 3. Surviving primes and mass in the lower bound (lines 168–193)

Restrict to squarefree $a\le x^\alpha$ with primes above $k$ and
$P$ prime in $(x/(2a),x/a]$. Then $P>\sqrt x$ eventually and is the
unique prime factor of $aP$ this large, preventing double counting.
Set $K=k^{\omega(a)}\le a$. If the first start is at most
$\lambda aP/(2K)$, a factor is $Pu$, hence the start is $Pu-j$ for
$0\le j<k$, $u\ge1$. Since $P>x^{9/10}/2$, for fixed $\lambda>0$
and large $x$ we have $(k-1)/P\le\lambda/2\le\lambda a/(2K)$.
Thus $u\le U=\lambda a/K$ uniformly.

For a given $j,u$ and $p\mid a$, if $p\mid u$ then $i=j$ works for
all $p-1$ units. Otherwise $P\equiv(j-i)/u\bmod p$ allows precisely
$k-1$ nonzero residues since $p>k$. Squarefreeness and the Chinese
remainder theorem multiply these counts. A potential excess of starts
with many common prime factors with $a$ is controlled exactly by

$$
\sum_{1\le u\le U} N_a(u)
=\sum_{d\mid a}(k-1)^{\omega(a/d)}
  \left(\prod_{p\mid d}(p-k)\right)\lfloor U/d\rfloor
\le U\prod_{p\mid a}(k-1+(p-k)/p)
=UK\varphi(a)/a.
$$

Every coefficient is nonnegative, including for the empty product, so
this remains an upper bound even for $U<1$. Taking the union over $j$
gives at most $k\lambda\varphi(a)$ bad unit classes.

With $T=x/a\ge x^{9/10}$, the error at each of $T,T/2$ in the prime
count is $o(T/\log T)$ uniformly, because the smaller argument is
already at least $x^{9/10}/2$ and the field is fixed. The main difference
is $\int_{T/2}^T dt/\log t\ge T/(2\log T)$. Thus the interval has at
least $c x/(a\log x)$ primes with absolute $c>0$ eventually. All exceed
$x^{\alpha/2}$, so the sieve with $X=x$, $z=x^{\alpha/2}$ gives at
most $C k\lambda x/(a\log x)$ excluded primes for absolute $C$.
Choosing $0<\lambda<c/(2Ck)$ first and then $x$ large leaves a fixed
fraction of the lower bound. Each survivor contributes more than
$\lambda x/(4K)$. There is no prime distribution assumption in
progressions of growing modulus.

For fixed small $\beta>0$, normalize the product on $k<p\le x^\beta$
from Premises. Its terms have weights $1/(a k^{\omega(a)})$ and each
prime occurs with probability $1/(kp+1)$. The mean of $\log a$ is
at most $2\beta\log x/k$ by the factorial bound. Taking
$2\beta/k\le\alpha/2$ keeps at least half the weight at $a\le x^\alpha$
by Markov's inequality. This gives mass $\gg_{k,\beta}(\log x)^{1/k}$
with $\beta$ now fixed in terms of $k$. Summing the distinct survivors'
contributions gives the claimed lower bound.

## Strongest attack

I tried to make the full-projection rank-two terms lose the desired
constant. With $k=2$, use two large blocks of odd primes with rows
$(1,1,0,0)$ and $(0,0,1,1)$, and a single exceptional prime $3$ with
row $(0,1,0,0)$. Blocks of comparable size have product above $K^{20}$
eventually by the factorial bound. All words survive, but neither
centering nor a strict deficit in the projection count removes this
quadruple. Allowing sparse changes and bounding by $O(t^2)$ alone
would leave a possible $\exp(o(s))/K$ after integration, too large.
Here the split pair differs by $\pm 1/3$ modulo one, so for $t<1/3$
the arcs cannot meet. For arbitrary changes I tried to make the shifts
cluster at zero by cancellation over several primes. Reduction at any
one differing prime rules out zero, and the reduced-residue count in
step 1 controls even denominators much larger than $1/t$. Conditional
averaging supplies the extra factor of $t$ and an integrated cost
$O_k(e^{o_k(s)}(1+\log K)/K^2)$. The attack fails. A separate attempt
to concentrate all interval primes in the exceptional classes fails by
the absolute sieve constant and the order of choice of $\lambda$ in
step 3.

## Exact application

For $k=2$, dividing by $x^2/(\log x)^c$ gives a ratio of order
$(\log x)^{c-1/2}$. It is bounded at $1/2$ and diverges for every
larger fixed $c$. For the second question, dividing opposite sides of
the two positive bounds gives lower and upper constants
$c_{k+1}/C_k$ and $C_{k+1}/c_k$, respectively, times
$(\log x)^{1/(k+1)-1/k}$. The exponent is $-1/(k(k+1))<0$. Thus
both questions have affirmative answers under the stated convention.

## Checklist

1. **Quantifiers and scope — survives.** Every fixed $k\ge2$ and all
   sufficiently large $x$ are covered. There is no almost-all upgrade or
   discarded exceptional set. The upper bound pays for the full $D$ tail
   and $b=1$. Positivity permits restriction in the lower bound. Empty
   prime sets, bounded $s$ and the interval endpoints are covered.
2. **Circularity — survives.** No equivalent target is assumed. The
   argument uses no termination assumption or induction. The prime
   segment is finite, and all unconditional analytic inputs concern
   ordinary primes.
3. **Model and convention changes — survives.** The grid is reached by
   an exact average over units with a proved per-class majorant. The
   continuous replacement has an explicit error per term. No convergence
   of a relaxed system is used. Classification of axiom or certificate
   extensions is inapplicable. The actual entailment for positive
   starting points is proved in steps 2 and 3.
4. **Finite and statistical overreach — survives.** No finite test or
   heuristic sampling is used. The collision analysis retains correlations
   between words. Product probabilities and both moment arguments use
   exact measures.
5. **Uniformity — survives.** The span list, truncation and exponential
   losses depend at most on fixed $k$. Both sieve applications use the
   proved ranges with an absolute constant. The prime-count error is
   uniform over the stated endpoints. All inventories used in counting
   have explicit size bounds. Products and sums at finite cutoffs are
   finite and the infinite tails have summable bounds.
6. **Extremal conclusions — survives.** The minimum exists and uses the
   positive representative. The normalized ratio in Exact application
   checks optimality and attainment at $1/2$ directly.
7. **Consequences and composition — survives.** Both upper and lower
   estimates use the same convention. The two question answers, the
   exclusion of every larger saving and both directions of the ratio
   estimate follow separately. No missing premise from prior work or
   unproved progression asymptotic enters.
8. **Computation — inapplicable.** No numerical certificate, capped
   enclosure, periodic window or test harness supplies a deduction.
   Failing-input and exit-code checks have no object here.
9. **Reproduction — inapplicable.** There is no rerun instruction, gate,
   cache or computational coverage claim. All independent mathematical
   checks are recorded here.
10. **Source and verdict fidelity — survives for the consumed claims.**
    Theorem 1 matches the extracted claim. The external statements and
    limits of reliance, including the unused inconsistent constant,
    are given in Premises. No verifier ruling is quoted in the supplied
    claim. Standing prose is outside the review. Verdicts are spelled
    out in full.

## Verdict and grading

**Written proof of Theorem 1 — refutation-failed.** Proof verified for
the stated two-sided order and consecutive-length comparison, subject to
the identified unconditional literature inputs at the reading depth above.

**Application to Problem 394 — refutation-failed.** Full coverage of both
questions for positive starts and fixed lengths, including sharpness of the
first exponent. No formal proof, variable-length assertion or asymptotic
leading constant was assessed. Grading is reserved for a distinct grader.
