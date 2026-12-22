---
name: problems/arithmetic_functions/E0456/claims/evidence/verify/whole_claim/report
title: "Written review of Problem 456, May 2026 manuscript"
desc: |
  Review for Problem 456. The first two answers are negative with the review’s
  correction to (5.37). Infinitely many uniqueness primes follow under the
  stated case of Dickson’s conjecture.
created: 2026-12-22T05:45:50Z
updated: 2026-12-22T05:45:50Z
---

# Written review of Problem 456, May 2026 manuscript

***

## Subject and independence

Independent adversarial written-proof reviewer, GPT-6. Examination on
2026-12-22 UTC of the extraction frozen on 2026-12-22 at 04:57:19 UTC. I had a
fresh assignment, no part in preparing the statements, proofs or extraction,
and no prior use of the argument in this review context. I read the unchanged
supplied copies. I received no excluded mathematical communication, earlier
rulings or outside search results.

The subject consists of the following frozen sections and proof.

- The Statement in `wiki/problems/arithmetic_functions/E0456/_index.md` and
  the Claim in `wiki/problems/arithmetic_functions/E0456/claims/2026_05_04_turturean.md`.
- The formulation in `library/arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/theorem_1_4.md`.
- D. Turturean, *A positive-density equality set in Erdős Problem 456, and a
  Dickson-conditional family of uniqueness primes*, May 2026 edition posted 4
  May, 71 pages, supplied as `turturean.pdf` from `library/arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/`.
  The edition is identified by https://www.overleaf.com/read/hqwctkrwwkgx in
  the assignment. The extraction specifies the library directory and
  reading-copy name only. I read the mathematical text on pp. 1–71 including
  Appendices A–C, excluding the process acknowledgment on p. 1.

I read the supplied subject and verification instructions and the allowed
external excerpts listed under Premises. The copy names there identify the
inputs, with editions and printed locators. I did not follow links, inspect
other repository material, check posting history, read the separate September
claim or perform formal replay. The charge concerns the written proof of
Theorem 1.1 and Corollary 1.2, and Theorem 1.4 including its unconditional
per-triple clause. This is partial coverage of Problem 456. The independent
evidence is mathematical and appears below. There is no computational proof,
code dependency or rerun procedure.

**Main finding.** Display (5.37) on p. 31 is false with the printed upper
limit on $k$. The failure can persist for arbitrarily large shells. I give the
counterexample and a complete deduction of (5.40) that bypasses the false
display. The correction preserves the exponent, uniformity, and all three
target conclusions. A reading that certifies every printed estimate would be
incorrect.

## Restatement

Throughout, $n,m$ are positive integers, $\varphi(1)=1$, $p_n$ is the least
prime $1\bmod n$, and $m_n$ the least $m$ with $n\mid\varphi(m)$.
Fixed-modulus prime existence follows from the progression estimate below,
also for modulus 1. Alternatively $n\,\mathrm{rad}(n)$ itself covers $n$.
Since $p_n$ covers $n$, $m_n\le p_n$. For $n=1$ the two minima are 1 and 2
respectively in the order $m_n,p_n$.

1. **Theorem 1.1.** There exist absolute $c>0$ and $x_0$ such that for every
   real $x\ge x_0$, at least $cx$ positive integers $n\le x$ satisfy
   $m_n=p_n$. The assertion is positive lower natural density. Existence of a
   limiting density is outside the claim.
2. **Corollary 1.2.** Neither strict inequality $m_n<p_n$ nor divergence
   $p_n/m_n\to\infty$ holds after excluding a set of natural density zero. The
   second failure also holds for divergence in density.
3. **Theorem 1.4.** The three forms $t,2t+1,8t+1$ are admissible, meaning that
   for each prime some residue gives three nonzero values. For every prime
   $\ell$ with $2\ell+1$ and $8\ell+1$ prime, the only positive $n$ with
   $m_n=8\ell+1$ is $8\ell$, and it does have that minimum. If infinitely many
   positive $t$ make the three forms simultaneously prime, there are
   infinitely many such uniqueness primes. The infinitude hypothesis is open
   here.

## Premises and reading depth

I found no native L-claim in any proof or consequence. The local dependency
check is empty at examination and verdict. The mathematical order is the
external statements below and elementary inequalities, then Theorem 1.1, then
Corollary 1.2. Theorem 1.4 stands separately, with only its final infinitude
implication using a conjecture. No result about an unconditional solution of
the third question is used.

**Shifted-prime divisors.** Fan and Pomerance, *Shifted-prime divisors*,
arXiv:2401.10427v5, 19 March 2024, supplied `fan.pdf` pp. 1–6, especially
definition on p. 1 and Theorem 2 after (14) on p. 5. Claims checked. For each
positive integer $j$, the set on which $\omega^*(m)=\#\{p:p-1\mid m\}=j$ has
positive natural density $\delta_j$, and $\sum_{j\ge1}\delta_j=1$. The prime 2
contributes even on odd integers, so $\delta_0=0$. Only existence and total
mass are needed. The proof begins on p. 6 and is not verified here. The fixed
multiplier, valuation tail and weight are checked below as deductions of the
manuscript.

**Progressions.** R. C. Vaughan, *The Bombieri–Vinogradov Theorem*, November
2005, https://personal.science.psu.edu/rcv4/Bombieri.pdf, supplied
`vaughan.pdf` pp. 1–3, definitions (1)–(4), Siegel–Walfisz and its character
variant on p. 2, Bombieri's version on p. 3. Claims checked, proofs outside
scope. I use the p. 3 bound, for every fixed $B>0$,

$$
\sum_{q\le Q}\max_{(a,q)=1}\sup_{y\le T}
|\psi(y;q,a)-y/\varphi(q)|
\ll_B T(\log T)^{-B}+\sqrt T Q(\log(TQ))^6 ,
$$

where $\psi$ sums von Mangoldt weights. The first progression display on p. 2
literally has error $O_A(\exp(-c_1\sqrt{\log x}))$ without the factor $x$.
That cannot hold even for $q=1$, since the step function is constant between
consecutive integers. The character variant has the factor $x$. I use neither
the erroneous display nor a conjectural bound. The maximal theorem itself
supplies all required logarithmic savings, including the individual
small-modulus input.

**Sieve.** H.-E. Richert, *Lectures on Sieve Methods* (1976),
https://mathweb.tifr.res.in/Documents/Publications/Lectures/tifr55.pdf,
supplied `richert.pdf` printed pp. 107–113 and 133–137. Statements and
relevant notation checked, with an independent derivation of the bounds used
below. Theorem 9.1, (9.33) on p. 111, for a sequence including multiplicities,
squarefree residue densities $\omega(d)/d$ multiplicative and
$0\le\omega(p)/p\le1-1/A_1$, bounds the sifted count by

$$
X/G(z)+\sum_{d<z^2}\mu^2(d)3^{\omega_0(d)}|R_d|,
\quad
G(z)=\sum_{d<z}\mu^2(d)\prod_{p\mid d}\frac{\omega(p)}{p-\omega(p)}.
$$

Here all primes can be included, $\omega_0(d)$ counts distinct prime factors,
$X$ is the approximating length and $R_d=|\mathcal A_d|-X\omega(d)/d$. In
(9.15) the printed $|\mathcal A|$ lacks the $d$ of (9.7), (9.10) and the
calculation (9.25)–(9.26). Under the additional one-sided estimate (11.4),
$\sum_{w\le p<z}\omega(p)\log p/p\le k\log(z/w)+A_2$, (11.5) and Theorem 11.1,
(11.7) on p. 135, give the corresponding $O(XW(z))$ main term with
$W(z)=\prod_{p<z}(1-\omega(p)/p)$, and a remainder through $z^2$. The
restriction in (11.7) appears with the prime set itself, whereas (9.33) uses
its complement. I retain **all** squarefree errors as in (9.33) and derive the
bound independently. No reliance on a smaller remainder, unspecified
fundamental lemma or a uniform two-sided dimension estimate.

**Other standard inputs.** The assignment supplies the Montgomery–Vaughan
(1973), *The large sieve*, Brun–Titchmarsh inequality $\pi(T;q,a)\le
2T/(\varphi(q)\log(T/q))$ for $T>q\ge1,(a,q)=1$. Original page unavailable and
unread. Both uses need only an absolute implied constant in class 1, proved
below. The supplied Mertens product $\prod_{p\le y}(1-1/p)\sim
e^{-\gamma}/\log y$ has no separate source page here. Only two-sided
comparison and the reciprocal-prime sum are needed, both derived below. There
is no dependence on the precise 2 or $e^{-\gamma}$. I do not rely on separate
statements of Goldfeld, Halberstam–Richert, Ford, or an uninspected proof of
Dirichlet's theorem.

### Consequences of the progression premise

Take $Q\le\sqrt T(\log T)^{-B-8}$ for any chosen $B>0$. Removing prime powers
in $\psi$ costs $O(\sqrt T\log^2 T)$ per modulus even by counting integers at
each exponent, absorbed upon summing. For any fixed $0<\eta<1$, partial
summation on $(\eta T,T]$ against $1/\log u$ converts the main term to
$(\operatorname{li}(T)-\operatorname{li}(\eta T))/\varphi(q)$, with error
bounded by $O_\eta(1/\log T)$ times the maximal error per modulus. The same
bound applies to endpoints within this interval. Thus any fixed logarithmic
saving can be obtained by enlarging the log loss in $Q$. Every $q\le(\log
T)^A$ is included eventually and the sum of absolute errors bounds each such
error. This supplies (A.3), with $B>A+2$, and prime existence for every fixed
modulus.

At $q=1$ this gives $\sum_{p\le y}\log p=y+O(y/\log^3 y)$. Partial summation
gives $\sum_{p\le y}\log p/p=\log y+O(1)$, $\sum_{p\le y}1/p=\log\log y+O(1)$,
and $\pi(y)\ll y/\log y$. Taking logs and summing $O(p^{-2})$ gives the
product comparison used throughout. These consequences justify the
bounded-error one-sided condition (11.4).

## Theorem 1.1

Here $w_A(n)=\prod_{\ell\mid n}(1+A/\ell)$ with $\ell$ prime. The cofactor
statistic is

$$
I(s)=\sum_{d\mid s,\ d>1}\frac{R_s(d)}{m_d},\qquad
R_s(d)=\varphi(d)\prod_{\substack{\ell\mid d\\v_\ell(d)=v_\ell(s)}}\frac{\ell-2}{\ell-1}.
$$

The product includes 2 if saturated. The early-prime statistic and the normal
constraint used in the attack are

$$
Y_K(s)=\sum_{\substack{e\mid\mathrm{rad}(s)\\e>1}}
\sum_{\substack{K<k\le(\log e)^\delta\\ke+1\ {\rm prime}}} k^{-\alpha},
\qquad
\omega_Y(s)=\#\{\ell\mid s:\ell\ {\rm prime},\,\ell\le Y\}\le A_1\log\log Y
\quad(X_0\le Y\le S).
$$

### Strongest attack — the missing end of a shell

In (5.31)–(5.32), a divisor $e\in(X,2X]$ contributes for $K<k\le(\log
e)^\delta$ with $ke+1$ prime. In (5.37) the sum stops at $(\log X)^\delta$.
The missing interval can contain the only allowed integer. No multiplicative
constant repairs a zero right side.

Take $\alpha=9/10,\delta=4/5,A_1=6/5,K=3,X=256,S=s=e=307$. These satisfy
(5.33), (5.35), since $2-A_1+A_1\log(A_1/2)>0.18>0.08$. Both 307 and
$4\cdot307+1=1229$ are prime, by division through 17 and 31 respectively. The
normal constraint holds for $3\le X_0\le256$, since the first factor of $s$
occurs at 307. Now

$$
\log256 < 4^{5/4}=4\sqrt2 < \log307.
$$

Thus $k=4$ contributes positive weighted mass to the left and the printed
$k$-sum is empty.

**Testing the large-$X$ qualification.** This is also a failure of the uniform
estimate used for arbitrarily large $K$, even with fixed sufficiently large
$X_0$. Here is an independent construction that avoids a prime-pair
conjecture.

1. Choose arbitrarily large even $k=2n$ with $F(n)=(2n)^{5/4}/\log 2$ having
   fractional part in $(0,1/2)$. Indeed $\Delta F(n)$ increases to infinity
   with successive differences tending to zero. As the integer $m$ grows,
   there are increasingly long runs of successive $n$ with $\Delta
   F(n)\in[m+1/8,m+1/6]$. Over such a run the fractional parts move in steps
   between $1/8$ and $1/6$ modulo one, so one lies in $(0,1/2)$. Put
   $X=2^{\lfloor F(n)\rfloor}$, $K=k-1$, $S=2X$. Then $X<\exp(k^{5/4})<\sqrt2
   X$. Every $3X/2<e\le2X$ passes the upper cutoff for $k$, while (5.37) has
   no summand.
2. Use the uniform counting measure on integers $e$ in this last interval with
   $ke+1$ prime. With $T=2kX+1$, $U=3kX/2+1$,
   $D=\operatorname{li}(T)-\operatorname{li}(U)$, the count with $d\mid e$ is
   $D/\varphi(kd)+E_d$. For $d\le X^{1/4}$, the moduli $kd$ are distinct and
   in the maximal theorem's range since $k\asymp(\log X)^{4/5}$. Hence $\sum_d
   |E_d|\ll_B T/\log^B T$ for arbitrary fixed $B$. The population is
   asymptotic to $D/\varphi(k)\gg X/\log X$. After division by its size we can
   sum the probabilities using $\varphi(k)/\varphi(kd)$, with errors tending
   to zero faster than any fixed inverse log power for the sums below. The
   main-term totals in those sums are $O((1+\log\log X)^2)$.
3. For primes $r\le X^{1/8}$, the sum of probabilities of $r^2\mid e$ is at
   most $\sum_r 1/(r(r-1))+o(1)\le11/12+o(1)$, by omitting at least 4 from the
   telescoping sum over all integers $\ge2$. Larger squares exclude at most
   $2X\sum_{j>X^{1/8}}j^{-2}=O(X^{7/8})$ integers. A proportion at least
   $1/12-o(1)$ is squarefree.
4. For any $3\le Y\le 2X$, count factors $r\le\min(Y,X^{1/8})$. The mean is at
   most $\log\log Y+O(1)$ since each main probability
   $a_r=\varphi(k)/\varphi(kr)\le1/(r-1)$. For distinct $r,t$ the main
   probability for $rt\mid e$ is $a_ra_t$. The summed error control in step 2
   applies to these pairs, each product occurring at most twice. The variance
   is at most $\sum a_r+o(1)$. At most nine further factors exceed $X^{1/8}$
   for large $X$. Choose $1<A_2<A_1$, $1+\xi<A_1/A_2$, and
   $u_j=(1+\xi)^j\log\log X_0$. In a block $u_j\le\log\log Y\le u_{j+1}$, a
   normality violation forces the count at the right endpoint capped at $2X$
   to exceed $A_2u_{j+1}$. Chebyshev applied to the truncated count, allowing
   the nine extra factors, costs $O_{A_2}(1/u_{j+1})$ for large $X_0$. The sum
   is $O_{A_2,\xi}(1/\log\log X_0)$, less than $1/24$ for a fixed large $X_0$.

Thus a squarefree, normal $s=e$ with $ke+1$ prime exists at arbitrarily large
shells. This refutes (5.37) as printed in the uniform range. The obstruction
is an endpoint error in an upper estimate of a positive sum. Even an interval
of length below one cannot be discarded when the proposed majorant can vanish.

### Weakest step 1 — uniform sieves and local factors

I checked pp. 28–30, 42, 44–46, 54–55 and Appendix B using an interval of
length $Y$ and $j$ fixed primitive linear forms, each value larger than the
sieving primes. In the absence of a local obstruction let
$\nu(p)\le\min(j,p-1)$ count roots of their product. Set $\nu(d)=\prod_{p\mid
d}\nu(p)$ for squarefree $d$. The Chinese remainder theorem and counting
integers in a residue class give

$$
|\mathcal A_d|=Y\nu(d)/d+R_d,\qquad |R_d|\le 2\nu(d).
$$

This includes $d=1$ and either convention at the endpoints. Thus Richert's
$\Omega_1$ holds with $A_1=j+1$, and $\Omega_2(j)$ follows from $\nu(p)\le j$
and the reciprocal log-weight sum above. Both constants are independent of the
coefficients.

For clarity I rederive the sieve estimate, so the notation defects in the
supplied pages cost no premise. Omit primes with no roots. For squarefree
divisors of the product of the remaining primes below $z$, put
$f(d)=\nu(d)/d$, $g(d)=\prod_{p\mid d}f(p)/(1-f(p))$. Use weights $\lambda_d$
supported on $d<z$, $\lambda_1=1$. The square of their divisor sum majorizes
survival. Its main quadratic form is

$$
\sum_{d,e}\lambda_d\lambda_e f([d,e])
=\sum_r\frac{1}{g(r)}
\left(\sum_{r\mid d}\lambda_d f(d)\right)^2 ,
$$

since $\sum_{r\mid(d,e)}1/g(r)=1/f((d,e))$. Make the inner sum
$\mu(r)g(r)/G(z)$ for $r<z$ by finite Möbius inversion. This gives main
coefficient $1/G(z)$ and

$$
\lambda_d=\frac{\mu(d)}{G(z)}
\prod_{p\mid d}(1-f(p))^{-1}
\sum_{\substack{t<z/d\\(t,d)=1}}g(t).
$$

All sums here use the squarefree support. The formula gives $\lambda_1=1$ and
$|\lambda_d|\le1$ by including every $ut$, $u\mid d$, in $G(z)$. Each least
common multiple $m<z^2$ occurs at most $3^{\omega_0(m)}$ times. The total
error is

$$
\ll \sum_{m\le z^2}\mu^2(m)(3j)^{\omega_0(m)}
\ll_j z^2(1+\log z)^{3j-1}.
$$

Indeed on squarefree integers the summands are the ordered $3j$-fold divisor
count, whose sum is bounded by counting the last factor and using harmonic
sums for the others.

To control $G$, take $v=z^{1/(4j)}$. Weight all subsets of primes below $v$ by
$g(d)$ on their product. Their total weight is $1/W(v)$ and the weighted mean
of $\log d$ is $\sum_{p<v}\nu(p)\log p/p\le(\log z)/4+O_j(1)$. At least half
the weight has $d<z$ for large $z$. Also $W(v)/W(z)\ll_j1$ by the
reciprocal-prime estimate. Hence $1/G(z)\ll_j W(z)$, giving the requisite
(11.5)–(11.7) reduction.

For B.1 take $z=Z^{\min(1/2,\eta/4)}$. Since $Y\ge Z^\eta$, the entire error
is $o(Y/\log^j Z)$. This accounts for the **squared** cutoff in the sieve
remainder. Every form value exceeds the sieving primes. Write
$F_p=(1-\nu(p)/p)(1-1/p)^{-j}$. For $p>j$,

$$
F_p\ge (1-j/p)(1-1/p)^{-j}=1+O_j(p^{-2})>0
$$

with the positivity referring to the displayed lower factor. For $p\le j$
unobstructed factors have a fixed positive lower bound. Consequently every
omitted tail has product bounded below uniformly, and $W(z)\gg_j(\log
z)^{-j}$. The product converges for each family because away from primes
dividing
$\prod_i a_i\prod_{i<l}(a_ib_l-a_lb_i)$
there are $j$ distinct roots. This gives $W(z)\ll_j\mathfrak S/(\log z)^j$ for
the full normalized product $\mathfrak S$. B.1's sentence about resultants
alone misses primes dividing leading coefficients. For $T,aT+1$ the
determinant is 1 but a prime dividing $a$ loses a root. The lower bound on
every tail above establishes the comparison even for those primes. A local
obstruction requires $p\le j$, so no prime tuple with all values $>j$ survives
it.

The individual applications are as follows.

- Lemma 5.10 uses $z=Y^{1/4}$ directly, with no size restriction on $a$. For
  $p,ap+1$ with odd $a$ the parity obstruction is absolute for $p>Y\ge3$.
  Otherwise a prime dividing $a$ removes only the zero class, with normalized
  factor $(1-1/\ell)^{-1}$. All other primes remove two classes. The error is
  $O(Y^{1/2}(1+\log Y)^5)$, absorbed into $O(Y/\log^2Y)$ with small $Y$
  handled by counting integers. The claimed $h(a)$ follows.
- For the two and three forms above fixed $s\le\sqrt x$ take $Z=\sqrt x/3$,
  $Y=x/(2s)\ge\sqrt x/2$, $\eta=1$, and for instance $C_0=4$ for large $x$.
  All forms have values between $Z$ and $Z^4$, and coefficients in range since
  $c<b\le H$, $H=\lfloor\kappa\log x\rfloor$ with fixed $\kappa$. The
  constants are independent of $\kappa$ once $x$ is large enough. B.3 uses the
  surrounding $s,b$ restrictions even though it does not repeat them. No
  uniform claim for unrestricted $s,b$ is needed. For two shifts $b_i n+1$,
  $b_1\ne b_2$, the same $Z$ works on $(x/2,x]$. All forms are primitive and
  distinct in slope when both constant terms are 1. In the three-form case
  equality would require $c=bd$.
- For the diagonal and Appendix A, sieve $qm+1$ for $0<m\le Y=T/q$, with
  $z=Y^{1/4}$. At most $O(z+1)$ small values need separate counting. The
  one-form product is bounded by $\prod_{p\mid q}(1-1/p)^{-1}=q/\varphi(q)$.
  The error $O(Y^{1/2}(1+\log Y)^2)$ and small values are absorbed for large
  $Y$, giving $\pi(T;q,1)\ll T/(\varphi(q)\log(T/q))$. This includes $q=1$ and
  supplies both actual Brun–Titchmarsh uses.

For $P,bsP+1$ exceptional primes divide $bs$. For $b_1n+1,b_2n+1$ they divide
$b_1b_2(b_1-b_2)$, including loss of both roots if both leading coefficients
vanish. Their normalized factors are bounded by $1+C/\ell$ with an absolute
$C$. For $P,bsP+1,(s/d)cP+1$, at $\ell\mid s$ the unsaturated case gives
$(1-1/\ell)^{-2}$. Saturation gives this same factor times
$(\ell-2)/(\ell-1)$, including zero at 2, because $(c,d)=1$. At $\ell\nmid s$
every coincidence or missing root requires $\ell\mid bc(bd-c)$. The generic
factors are at most 1, including possible obstruction at 3, and exceptional
ones are at most $(1-1/\ell)^{-2}\le1+6/\ell$. This proves (8.4) with the
exact $R_s(d)/\varphi(d)$ loss. It does not presume uniform distribution of
short coefficient intervals.

### Weakest step 2 — cofactor tightness and the corrected shell estimate

Use $\mu_{A,S}(E)=(\log S)^{-1}\sum_{s\le S,\ s\in E}w_A(s)/s$, for $S\ge2$.
Tightness means that the limsup of the mass above a threshold tends to zero
with the threshold. No normalization to a probability measure is required.
Finite unions add upper bounds. For tight $V$, $B^{-\eta}\exp V$ tends to zero
in this sense for $\eta>0$, by first restricting to $V\le M$ and then sending
$B$ to infinity. These facts justify Lemma 5.1.

**Finite bounds before infinite unions.** For a multiplicative kernel weight
$h$ with $h(p^a)=h(p)\ge1$ for $a\ge1$, expand $\prod_{p\mid s}(1+(h(p)-1))$
and count multiples. This gives

$$
\frac1{\log S}\sum_{s\le S}\frac{h(s)}s
\le\frac{1+\log S}{\log S}\prod_{p\le S}\left(1+\frac{h(p)-1}{p}\right).
$$

It proves all fixed positive moments of $w_A$ uniformly in $S$ and $\sum_{s\le
S}w_A(s)\ll_A S$ by the analogous unweighted count. Submultiplicativity gives
$\mu_{A,S}(d\mid s)\ll_A w_A(d)/d$ uniformly, including when $d>S$. This
supplies (5.48), Lemma 5.23 and C.4. It permits summations over changing
divisors before taking limsups.

For C.2 the unweighted natural density above $K$ is $1-\sum_{1\le j\le
K}\delta_j$, by a finite complement. Partial summation of the counting
function divided by $t^2$ gives the same logarithmic density. Restricting
$m\le LS$ to multiples $m=Ls$ costs at most $L\log(LS)/\log S$, bounded for
fixed $L$. Hölder with the moment bound transfers this tail to $w_A$. If also
$p^J\mid s$ and $p-1\mid Ls$, the two coprime factors $p^J$ and
$(p-1)/(p-1,L)$ divide $s$. Before taking limits the unweighted union costs at
most

$$
\frac{1+\log S}{\log S} L\sum_p\frac1{p^J(p-1)}.
$$

This vanishes as $J\to\infty$, and Hölder transfers it. For Lemma 5.2, $d\mid
s,\ m_d\le Bd$ implies $\varphi(m_d)=jd\mid L_Bs$ with $1\le j\le B$,
$L_B=\mathrm{lcm}(1,\ldots,\lfloor B\rfloor)$. All prime bases $p$ of $m_d$
therefore satisfy $p-1\mid L_Bs$, and their exponents are at most
$v_p(L_Bs)+1$. Outside the two tails there are boundedly many such integers,
including all exponent choices. Each allows at most $\lfloor B\rfloor$ choices
of $d$. Since $R_s(d)\le d<m_d$ for $d>1$, this proves tightness of the cheap
part for every fixed $B$.

**Squarefree costs and divisor damping.** Write $c(e)$ for the minimum cost of
a single prime-power cover of $e$. For squarefree $e>1$ such a cover either
uses a prime congruent to 1 modulo $e$, or a prime $q\mid e$ with $e/q\mid
q-1$ to exponent at least two. Higher exponents cannot lower cost. This gives
(5.6). Assigning each prime of a squarefree $d$ to one factor of a cover whose
totient supplies it yields a partition with product of block minima at most
the cover. Conversely, merge repeated prime bases by keeping the largest
exponent. The totient of that power is divisible by those of the smaller
powers. Thus the block product bounds an actual cover from above, proving
(5.7), also for empty $d=1$.

The ratio $\theta_s(e)=R_s(e)/e$ lies in $[0,1]$ and multiplies across
disjoint blocks. If $m_d/d>B$, every partition has $\prod c(e)/e>B$.
Multiplying the reciprocal cost by $R_s(d)$, summing over partitions, and
using this strict inequality gives the factor $B^{-(1-\alpha)}$ with residual
weights $\theta_s(e)(e/c(e))^\alpha$. Each disjoint family determines its
union and partition uniquely. Dropping disjointness gives a product of one
plus each residual weight, bounded by $\exp U_\alpha(s)$ where
$U_\alpha(s)=\sum_{e\mid\mathrm{rad}(s),\,e>1}\theta_s(e)(e/c(e))^\alpha$.
This gives the bounds in (5.10)–(5.15), including the subtraction of the empty
family in (5.12).

For $F_t=\prod_{p\mid s}(1+p^{-t})$, apply the finite bound above with
$h=w_AF_t^q$. For $0<t\le1$, the log product is at most

$$
(2^q-1)\log(1/t)+O_{A,q}(1).
$$

Indeed primes up to $\exp(1/t)$ give the first term, the weight correction
costs $O_{A,q}(\sum p^{-2})$, and larger primes cost
$O_q(\sum_{p>\exp(1/t)}p^{-1-t})=O_q(1)$ by partial summation and $\pi(y)\ll
y/\log y$. Choose $\log2<\beta<\lambda$ and $q>0$ so $q\beta>2^q-1$. The union
of $F_{2^{-j}}>2^{j\beta}$ over $j\ge J$ costs $O(\sum_{j\ge
J}2^{-j(q\beta-2^q+1)})$ **uniformly in $S$**. Pointwise limsups in (5.19)
alone would not justify this countable union. The proof of (5.18) also gives a
finite bound. Monotonicity interpolates between dyadic points. The Mellin
integral for $D_\lambda$ over $t\le2^{-J}$ is bounded on the complement by
integrating $O(t^{\lambda-1-\beta})$. Above that cutoff each $e>1$ contributes
$O_{\lambda,J}(e^{-2^{-J}/2})$, with $e$ the divisor. The weighted mean is
finite by $\sum_e w_A(e)e^{-1-2^{-J}/2}<\infty$. Thus Lemma 5.5 and C.3 hold.
Corollary 5.6 follows from $\min(T^{-1},(\log e)^{-\lambda})\le T^{-\rho}(\log
e)^{-(1-\rho)\lambda}$ with the new exponent still $>\log2$.

**Normal set and early primes.** In Lemma 5.7, the same finite bound for
$h=z^{\omega_Y}$, $z>1$, gives $O_z(\exp((z-1)\log\log Y))$. Use the blocks in
the attack above, now with all $s\le S$ and endpoints capped at $S$. Markov
with $z=A_2$ costs $O(\exp(-(A_2\log A_2-A_2+1)u_{j+1}))$ per block. The sum
tends to zero as $X_0$ grows. Hölder inserts $w_A$. This is simultaneous
control over scales, with no independence assumption.

Put $L=\log\log X$. For a fixed squarefree $e\in(X,2X]$ with $r$ factors and
$e\le S$, write $s=eu$. Extra powers of primes of $e$ cost $e/\varphi(e)$. At
most $A_1 L-r+O_{A_1}(1)$ other distinct primes up to $\min(2X,S)$ may occur
on the normal set. The contribution with exactly $j$ such primes is at most
$(L+C_A)^j/j!$, by the elementary symmetric sum in $(1+A/p)/(p-1)$. This
includes the last shell $S<2X$. Larger primes give a product
$O_A(1+\log(S/e)/\log(2X))$ by the product comparison, with empty product 1.
After division by $\log S$, this is $O_A(1/\log X)$. Together these prove
(5.25)–(5.27) with prefactor $w_A(e)/(\varphi(e)\log X)$. The additive cutoff
constant may depend on fixed $A_1$, bounded absolutely in the application
$1<A_1<2$.

For (5.29), separate the largest prime $p$ of $e=fp$. With $1\le r\le C_1L$, a
nonempty range forces $Y=X/f\ge X^{1/r}/2$, so $\log Y\gg_{C_1}(\log X)/L$.
Drop the largest-prime restriction only after retaining this bound. Lemma
5.10, with coefficient $kf$, bounds the reciprocal sum over $p$ by
$O_{C_1}(h(k)h(f)L^2/\log^2X)$ **for every positive $k$**. The remaining
$f$-sum with $r-1$ primes is bounded by $(L+C)^{r-1}/(r-1)!$ up to a fixed
factor. Indeed $w_A(f)h(f)\ll_A w_{A+C_0}(f)$ by a convergent correction
product, and the squarefree sum is bounded coefficientwise by the
corresponding elementary symmetric sum in $w_{A+C_0}(p)/(p-1)$. This argument
avoids extracting coefficients from a merely pointwise inequality on positive
real $z$ on p. 30.

**Replacement for (5.37).** Set $U_X=(\log(2X))^\delta$. For all counted $e$
the original range lies in $K<k\le U_X$. Even the stated range of Lemma 5.11
suffices by using any fixed $\delta'\in(\delta,1)$ there, since $U_X\le(\log
X)^{\delta'}$ eventually. Retain $U_X$ in the summation to keep the exponent
$\delta$. Combining the preceding two bounds and using $r/(L+C)\ll1$ bounds
the actual shell mean on the normal set by

$$
\ll \frac{L^{O(1)}}{(\log X)^3}
\left(\sum_{K<k\le U_X} k^{-\alpha}h(k)\right)
\sum_{\substack{r,j\ge0\\r+j\le A_1 L+O(1)}}
\frac{(L+C)^{r+j}}{r!\,j!}.
$$

All constants are uniform in $K,X,S$ for fixed auxiliary parameters. The first
sum is $O_\alpha(U_X^{1-\alpha})$ by the mean bound on $h$ and partial
summation. For the second use $v=A_1/2<1$, inserting the majorant
$v^{r+j-A_1L-O(1)}$ on the truncated range. The sum is at most
$v^{-A_1L-O(1)}\exp(2v(L+C))\ll(\log X)^{2-c(A_1)}$,
where $c(a)=2-a+a\log(a/2)$. This independently gives (5.39). Since
$c(1)=1-\log2>\delta(1-\alpha)$, choose fixed $A_1>1$ sufficiently close to 1.
The corrected bound is $O((\log X)^{-1-\epsilon})$ for some fixed $\epsilon>0$
after absorbing the powers of $L$. This is the conclusion needed from (5.40).

Only shells $2X>\exp(K^{1/\delta})$ contribute. Summing over dyadic $X$ is
bounded by the tail of a convergent $j^{-1-\epsilon}$ series, uniformly in
$S$. For any fixed $X_0$ these shells eventually have $X\ge X_0$. Choose $X_0$
to make the exceptional mass small, then $K$ large and apply Markov **on the
normal set only**. This proves (5.34), including the omitted endpoints, with
no global mean bound.

**From atoms to all divisors.** For a chain $e=qf$, $f\mid q-1$, the uniform
divisibility bound above gives total mean at most a constant times

$$
\sum_q q^{-1-\alpha}\sum_{f\mid q-1}w_A(qf) f^{\alpha-1}<\infty .
$$

For any fixed $\epsilon>0$ the inner sum is $O_{A,\epsilon}(q^\epsilon)$,
since both the divisor count and the weight are bounded by arbitrarily small
positive powers by separating finitely many small primes in their products.
Take $\epsilon<\alpha$. For prime atoms with $k\le K_0$, at fixed $k$ the map
$e\mapsto ke+1$ is injective and $ke\mid ks$. C.2 bounds the resulting finite
sum in (5.45) in density. For $k>K_0$ the early range is dominated by the
just-proved $Y_{K_0}$. The other range is bounded by Corollary 5.6 with
$T=K_0^\alpha,\lambda=\alpha\delta>\log2$. Take $K_0$ large before the
threshold for the finite piece. This proves Lemmas 5.13–5.16 and Propositions
5.17–5.19 via the exponential bound.

Finally $\log Q(s)$ for $Q=s/\mathrm{rad}(s)$ has bounded weighted mean by
summing $\sum_{\ell,j\ge2}(\log\ell)/\ell^j$ over primes and exponents $j\ge2$
at finite $S$. For $d=eh$, $e=\mathrm{rad}(d)$, saturation can only decrease
the loss multiplier, hence $R_s(d)\le hR_s(e)$. Also $m_e\le m_d\le
h\,\mathrm{rad}(h)m_e$. Multiplying by each $\ell^{v_\ell(h)+1}$ supplies the
missing valuation whether $\ell$ already divides $m_e$ or is new, without
diminishing any prior valuation. On $Q\le H_0$, $h\mid Q$, so $m_d/d>B$
implies $m_e/e>B/H_0$, stronger than (5.52). For each $e$ the sum of possible
$h$ is at most $\max_{q\le H_0}\sigma(q)$. Choose $H_0$ to bound the
exceptional mass and then $B$ large with $H_0$ fixed. The squarefree tail
controls the whole tail. Combining with the fixed-$B$ cheap part proves
Proposition 4.8 in its stated limsup sense.

### Weakest step 3 — base supply, deletions and counting distinct integers

**Supply, Appendix A and Section 6.** For $b\le(\log X)^A$ and fixed
$0<\eta<1$, the small-modulus estimate above and $\log((p-1)/b)=\log
X+O_{A,\eta}(\log\log X)$ give (A.3). Expanding
$\log((p-1)/b)=\sum_{d\mid(p-1)/b}\Lambda(d)$ requires $bd\mid p-1$, even when
$b,d$ overlap. For $y=\sqrt X/(\log X)^C$ choose $B>A+3$, $C>A+B+8$. Then
$bd\le \sqrt X/(\log X)^{B+8}$ for $d\le y$. For each fixed $b$ the mapping
$d\mapsto bd$ is injective. After the factor $\Lambda(d)\le\log X$, the
maximal estimate's summed progression error is $o(X/\varphi(b))$ uniformly.

For $d=q^a$, $\varphi(b)/\varphi(bd)$ equals $1/\varphi(q^a)$ if $q\nmid b$
and $1/q^a$ otherwise. Replacing all by $1/q^a$ costs $O(\sum_q\log
q/(q-1)^2)=O(1)$, as do the powers $a\ge2$ in the resulting sum. Thus for any
$u\ge2$

$$
\sum_{d\le u}\frac{\Lambda(d)}{\varphi(bd)}
=\frac{\log u+O(1)}{\varphi(b)}.
$$

This proves the needed (A.5) without suppressing shared factors of $b,d$.
Hence (A.4) gives $((1-\eta)/2+o(1))X/\varphi(b)$ from $d\le y$. For
$y<d\le\sqrt X$, $\log(X/(bd))\gg\log X$. The one-form upper bound gives
$O_A(X\log\log X/(\varphi(b)\log X))$ by differencing the last divisor sum.
For prime powers $q^a>\sqrt X,\ a\ge2$, only $q^a\le X/b$ can occur. The
integer progression count $X/(bq^a)+1$ is at most $2X/(bq^a)$. The tail of the
convergent sum $\sum_{q,a\ge2}\log q/q^a$ tends to zero, so their total is
$o(X/\varphi(b))$. Subtraction proves (A.1). No two distinct primes $>\sqrt X$
can divide $(p-1)/b$, and each carries weight at most $\log X$. This gives
(A.2) and Lemma 6.1.

At $X=bx,\eta=3/4,A=2$, every $1\le b\le H$ qualifies eventually. Each counted
prime gives $P>\sqrt{bx}$, $s=(p-1)/(bP)$, $x/2<sP\le x$, $P^2>p$. Different
primes for fixed $b$ give different triples, and $b$ itself is part of the
triple. Since $b/\varphi(b)\ge1,\log(bx)\le2\log x$ eventually and
$H\ge\kappa\log x/2$ eventually, the supply is $\ge c_0\kappa x$ with $c_0>0$
independent of fixed small $\kappa$. This checks the stronger constant
dependence needed in Proposition 6.2 beyond the notation in Corollary A.2.

**Peeling, Sections 2 and 4.** Consider a base triple in $x/2<sP\le x$.
Suppose $m=m_{sP}<p_{sP}\le p=bsP+1<P^2$. Then $P>bs$, so $P\nmid s$ and
$s^2b<sP\le x$. The formula for $\varphi$ on prime powers shows that
$P\mid\varphi(m)$ must come from a prime $q=aP+1\mid m$ because $P^2\nmid m$.
Since $q^2>m$, write $m=qv$ with $q\nmid v$. Then $s\mid a\varphi(v)$. With
$g=(a,s),d=s/g,c=a/g$, one has $d\mid\varphi(v)$, $(c,d)=1$. If $d=1$,
$q\equiv1\bmod sP$ and $q\le m<p_{sP}$, impossible. Hence $d>1$, $qm_d\le
m<p$. The argument needs the strict comparison with the **least** prime. The
informal overview on p. 3 should not be used to infer $d>1$ for every cover
below a nonminimal base prime. For instance $(b,s,P)=(3,2,11)$, $p=67$, admits
the smaller cover 23 with $d=1$. Lemma 4.2 and Proposition 4.4 have the
correct hypothesis.

For $d>1$, $m_d>d$ because $\varphi(m)\le m-1$ for $m>1$. The difference
$p-qm_d=(sP/d)(bd-cm_d)+1-m_d$ is positive only if $cm_d<bd$. Conversely this
inequality gives $m_d<bd\le bs<P$ and $bd-cm_d\ge1$, proving positivity. Thus
$c<b$ and the two affine slopes differ. At saturation of $\ell\mid d$, $P$ is
a unit and $q>P>\ell$, so the forbidden class cannot count as $q=\ell$. The
unit counts lift to prime powers and multiply, giving (4.6). Cleanliness rules
out $m_n<p_n$, enough because $m_n\le p_n$. No converse or assertion $p=p_n$
for every clean base is needed.

**Coefficient averages, Sections 7–8.** A large-$I$ deletion costs at most

$$
C\frac{xH}{\log^2 x}
\sum_{\substack{s\le\sqrt x\\I(s)>M}}\frac{w_A(s)}s
$$

by the two-form bound, submultiplicativity and $\sum_{b\le H}w_A(b)\ll_A H$.
The constant and weight parameter are independent of $\kappa$. Proposition 4.8
at $S=\sqrt x$ permits choosing $M\ge1$ independently of $\kappa$ to make this
at most $c_0\kappa x/4$. This is an iterated cutoff estimate. The shorthand
$o_M(\log S)$ need not be little-oh as $S\to\infty$ for a fixed $M$.

I tried to concentrate many small prime divisors of $db-c$ on a very short
$b$-interval. With $dH+H\le\exp(C_\kappa H)$, factors above $H$ contribute at
most $\exp(A C_\kappa/\log H)\le2$ eventually, by counting such primes. This
size restriction follows from $d\le\sqrt x$ and fixed $\kappa$. Expand the
smaller factors of $w_A(b)w_A(db-c)$ with squarefree divisors $r,t$. If
$(c,d)=1$, a prime of $t$ dividing $d$ gives no solution, and all remaining
compatible conditions give a single class modulo $[r,t]$, including shared
primes dividing $c$. Enlarging to $1\le b\le H,\ db-c>0$ gives at most
$H/[r,t]+1$. After multiplying by $A^{\omega_0(r)+\omega_0(t)}/(rt)$ and
summing, the two terms cost at most

$$
H\prod_{\ell\le H}(1+2A/\ell^2+A^2/\ell^3)
+\prod_{\ell\le H}(1+A/\ell)^2\ll_A H.
$$

The second term is $O_A((\log H)^{2A})$. With $b,b+h$ shared roots occur only
at primes dividing $h$, giving the same bounds. This establishes both parts of
Lemma 8.3, with the threshold alone dependent on $C_\kappa$.

Fixing $c$ first and summing its weight up to $\gamma H$ gives
$O_A(H^2\gamma)$ whenever $\gamma H\ge1$. For $\gamma H\le1$ the strict region
$1\le c<\gamma b$ is empty. With $\gamma=d/m_d$ the three-form product sum is
thus

$$
\ll H^2 w_A(s)\frac{R_s(d)}{m_d}\frac d{\varphi(d)}
\le H^2 w_{A'}(s)\frac{R_s(d)}{m_d}
$$

up to a fixed constant, since $d\mid s$, $d/\varphi(d)\le w_2(s)$ and $A'$ can
absorb the product of weights. This proves Lemmas 8.4–8.7 and B.5–B.6 with no
short-interval equidistribution assumption. Counting all witnesses is an upper
bound even for multiple competitors. Lemmas 8.9–8.10 now cost

$$
\ll\frac{xH^2}{\log^3 x}
\sum_{\substack{s\le\sqrt x\\I(s)\le M}}\frac{w_{A'}(s)I(s)}s
\ll M\kappa^2x .
$$

No $M,\kappa$ enters the implied constant. After fixing $M$, take $\kappa>0$
small enough for this to cost at most $c_0\kappa x/4$, then take $x$
sufficiently large. This leaves at least $c_0\kappa x/4$ clean triples in the
restricted set.

**Multiplicity, Sections 9–11.** Use only these surviving triples with $b\le
H$ in $\mathcal C(x)$, as in Proposition 9.4. An unrestricted reading of the
shorthand on p. 56 would not give the indicated multiplicity bound. A fixed
$n$ has at most one prime factor $P>\sqrt n$, hence at most $R(n)=\#\{1\le
b\le H:bn+1\ {\rm prime}\}$ surviving triples. For the diagonal of $\sum
R(n)^2$, apply the one-form bound with $T=bx+1,q=b$ to include the upper
endpoint. The sum is $\ll xH/\log x$ by $b/\varphi(b)\le w_2(b)$. For $b_1\ne
b_2$, group ordered pairs by $h=|b_1-b_2|$. The two-form product sum is at
most a constant times

$$
2\sum_{h\le H}w_A(h)\sum_{b\le H-h}w_A(b)w_A(b+h)\ll H^2.
$$

Thus the off-diagonal is $O(xH^2/\log^2 x)$. Together they give $O_\kappa(x)$
without assuming independent primality. For the image $N(x)$ of the clean
triples, Cauchy–Schwarz gives
$|N(x)|\ge|\mathcal C(x)|^2/\sum_{x/2<n\le x}R(n)^2\gg_\kappa x$.
Every such $n$ has equality. Since the choices are now fixed for all large
real $x$, the dyadic result implies Theorem 1.1.

### Checklist for Theorem 1.1

1. **Quantifiers and scope.** Satisfied for all sufficiently large $x$. Lower
   density only. Both exceptional tails, the last partial shell and the strict
   inequalities are included above.
2. **Circularity.** Clear. No induction assumes termination. The minimizations
   have explicit covers and finite factor assignments. No appeal to the target
   or to Dickson.
3. **Model and convention changes.** Satisfied. The weighted logarithmic
   estimates enter only after an actual interval upper bound. The partition
   and multiplicity arguments transfer back to integers. No classification of
   axiom systems or model-class inference occurs.
4. **Finite and statistical overreach.** Clear for the conclusion. The shell
   counterexample is supplemented by an unbounded construction. The
   exponential series estimate is deterministic. There is no inference from
   independent samples or from finite base cases.
5. **Uniformity.** The printed (5.37) fails. The replacement above gives the
   uniform summable estimate required for (5.41). Finite bounds justify the
   other infinite unions and sums. The sieve and line-average constants
   survive the order $M,\kappa,x$.
6. **Extremal conclusions.** Satisfied in the stated units. Minima exist, and
   peeling handles exactly the alleged strict inequality with the least prime.
   No optimum density constant is asserted.
7. **Consequences and composition.** Satisfied with the explicit shell
   correction. Every required interval, weight, cofactor bound and
   multiplicity hypothesis is supplied. The intermediate statement (5.37)
   cannot itself serve as a premise.
8. **Computation.** Inapplicable. No numerical routine, capped bracket, test
   harness or computational certificate. The small counterexample uses exact
   trial division.
9. **Reproduction.** Inapplicable. No commands, cached gates, implementation
   coverage or execution claims. Mathematical evidence is given above.
10. **Source and verdict fidelity.** The target matches p. 2. External reading
    limits, misprints and the incorrect shell estimate are identified. No
    prior verifier quotation is part of the subject. Verdict words are given
    in full below.

## Corollary 1.2

### Weakest step and strongest attack

The only mathematical premise is the large-$x$ lower bound of Theorem 1.1,
with the qualification above. I tested whether a positive lower bound might
still allow a density-one subsequence on which the ratio diverges. If $D$ has
natural density one, at least $cx-o(x)$ equality cases up to $x$ remain in
$D$. Thus arbitrarily large members of $D$ violate strict inequality and have
the exact rational ratio $p_n/m_n=1$, contradicting eventual ratio $>2$ there.
Even the set with ratio $\le2$ cannot have density zero. The argument uses
neither an existing density for the equality set nor any uniform bound on the
other ratios.

### Checklist for Corollary 1.2

1. **Quantifiers and scope.** Satisfied. Both almost-all assertions fail under
   the stated convention. No assertion about all $n$.
2. **Circularity.** Clear. The theorem precedes its consequences, with no
   induction.
3. **Model and convention changes.** Clear. Actual positive integers and
   natural density are used throughout. No model-class or averaging transfer.
4. **Finite and statistical overreach.** Clear. The proof uses every
   sufficiently large $x$ and no samples.
5. **Uniformity.** Satisfied. The fixed $c>0$ survives subtraction of any
   $o(x)$ exceptional count.
6. **Extremal conclusions.** Satisfied. The ratio is exactly 1 on the retained
   integers. Its behavior elsewhere need not be estimated.
7. **Consequences and composition.** Both strict inequality and divergence
   were tested individually. The dependence on Theorem 1.1 includes the
   corrected deduction. No further external premise.
8. **Computation.** Inapplicable. No numerical bounds, routines or harness.
9. **Reproduction.** Inapplicable. No execution, cached evidence or rerun
   claims.
10. **Source and verdict fidelity.** Matches Corollary 1.2 on p. 2 and the two
    consequences on p. 57. No verifier quotation or stronger density
    conclusion.

## Theorem 1.4

### Weakest steps and strongest attack

I tried to find a second first-covered divisor by exploiting a deficient prime
power, especially when $\ell=2$ or $3$. For $M\ge2$ with $p=M+1$ prime,
$\varphi(p)=M$. Every $m\le M$ has $\varphi(m)<M$, also at $m=1$. Thus
$m_M=p$. Every $n$ with $m_n=p$ divides $M$. A proper divisor $n$ misses at
least one exponent of a prime $r\mid M$, hence divides $M/r$, even if the
missing prime has high multiplicity. A cover of $M/r$ covers every such $n$.
Conversely each $M/r$ is covered by $p$, so uniqueness requires a cover of
each by $M$ or less. This proves monotonicity, the endpoint result and both
directions of the criterion in Lemmas 2.1–2.3. The exception $M=1$ would fail
and is excluded.

For $M=8B,\ B\ge2,\ q=2B+1$ prime, $q\ge5$ is coprime to 3. Then
$\varphi(3q)=4B=M/2$ and $3q=6B+3\le8B$. This proves Lemma 3.1 once the
remaining odd prime divisors of $B$ are retained. With prime $B=\ell$ odd the
only other maximal divisor is 8, covered by $15\le8\ell$ with $\varphi(15)=8$.
At $\ell=2$, $M=16$ has only the maximal divisor 8 and the first construction
gives 15. In particular 17 is first only for 16. At $\ell=3$, $8\ell+1=25$
violates primality, so this is no exceptional triple. This checks Corollary
3.2 independently of any conjecture.

For admissibility the forbidden classes modulo 2 are just 0, and modulo 3 they
are 0 and 1 because $8\equiv2\bmod3$. For a prime $\rho\ge5$ the slopes are
units, leaving at least $\rho-3$ classes. This proves the required local
statement. Infinitely many positive simultaneous-prime inputs are assumed only
now. Their first forms are primes and the map $\ell\mapsto8\ell+1$ is
injective. This gives exactly the conditional infinitude.

### Checklist for Theorem 1.4

1. **Quantifiers and scope.** Satisfied for every prime triple including
   $\ell=2$. The infinitude is conditional only.
2. **Circularity.** Clear. The divisor criterion uses strict totient bounds
   and divisibility, with no recursive termination assumption.
3. **Model and convention changes.** Clear. Actual covers give divisibility.
   Admissibility by itself is not used to infer prime occurrence. No model
   classification or relaxed problem.
4. **Finite and statistical overreach.** Clear. Small cases check boundaries.
   The proof for arbitrary primes is algebraic and the infinite supply is an
   explicit assumption.
5. **Uniformity.** Satisfied. The inequalities hold for all $B\ge2$ where
   invoked and every prime modulus is handled.
6. **Extremal conclusions.** Satisfied. The endpoint is achieved and all
   possible earlier covers of it are excluded. Each competing index has an
   actual strictly earlier witness.
7. **Consequences and composition.** Satisfied. Both directions of the
   maximal-divisor criterion, the unconditional per-triple conclusion,
   admissibility and injective infinitude implication hold. No reliance on the
   density argument.
8. **Computation.** Inapplicable. Exact elementary identities, no numerical
   routines or harness.
9. **Reproduction.** Inapplicable. No computational claims, commands or cached
   gates.
10. **Source and verdict fidelity.** Definition 1.3, Theorem 1.4 on pp. 2–3,
    the Dickson formulation on p. 9 and Corollary 3.2 on p. 10 match the
    supplied text. No claim of unconditional infinitude and no verifier
    quotation.

## Verdicts and grading boundary

- **Printed (5.37), p. 31, as a uniform shell bound — refuted-as-stated.** A
  sum with an empty $k$-range can miss positive mass. The report supplies a
  replacement upper bound through $(\log(2X))^\delta$ proving (5.40) directly.
  The unqualified assertion that the frozen proof is correct line by line
  fails.
- **Theorem 1.1 — refutation-failed for the mathematical conclusion with the
  explicit correction above.** The supplied derivation has a local defect. The
  independent derivation of the missing estimate completes the same proof
  without any additional unproved premise. This verdict must carry the
  correction and does not certify the erroneous display. I have not examined a
  revised manuscript.
- **Corollary 1.2 — refutation-failed** for both negative answers under the
  same qualification on Theorem 1.1.
- **Theorem 1.4 — refutation-failed** for admissibility, the unconditional
  per-triple assertion and the implication from the stipulated conjecture. The
  conjecture itself and the unconditional third question are outside this
  verdict.

These are mathematical findings only. A distinct grader must judge the report,
its independence and the appropriate treatment of the printed error. No
grading or acceptance decision is made here.
