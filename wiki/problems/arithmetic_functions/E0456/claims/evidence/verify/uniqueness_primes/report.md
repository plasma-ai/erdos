---
name: problems/arithmetic_functions/E0456/claims/evidence/verify/uniqueness_primes/report
title: "Problem 456. Whole-claim review of the uniqueness-prime bound"
desc: |
  Independent examination of the reconstructed proof of Turturean’s
  bound for uniqueness primes, including the full sieve estimate.
created: 2026-12-22T07:24:10Z
updated: 2026-12-22T07:24:10Z
---

# Problem 456. Whole-claim review of the uniqueness-prime bound

***

## Subject and independence

I was the independent mathematical reviewer (GPT-6), charged to refute the
quantitative third answer and either part of its reconstructed proof. I had
a fresh, isolated assignment, no role in constructing the argument and no
prior work relying on it. I examined the freeze of 2026-12-22T07:12:16Z
on 2026-12-22 UTC. The following paths identify the subject at that freeze.

- `wiki/problems/arithmetic_functions/E0456/_index.md`, Statement, lines
  26–31, third question only.
- `wiki/problems/arithmetic_functions/E0456/claims/2026_09_23_turturean.md`,
  third-question extract of lines 44–50, including the quantitative bound.
- `wiki/problems/arithmetic_functions/E0456/claims/evidence/assets/uniqueness_primes/subject.md`
  preserves both extracts and the scope of this examination.
- `wiki/problems/arithmetic_functions/E0456/claims/evidence/assets/uniqueness_primes/arithmetic.md`,
  entire proof, including the integer table and illustrative Python at lines
  45–53.
- `wiki/problems/arithmetic_functions/E0456/claims/evidence/assets/uniqueness_primes/sieve.md`,
  entire proof, including its three external inputs and estimates (1)–(5).
- `docs/verification.md` is the review contract. The two library paths and
  exact pages are given under Premises.

The subject is the lower bound for distinct primes whose fiber under the
least-positive-totient-multiple map is exactly the singleton containing
their predecessor. The independent derivations and the complete finite
check, its inputs and rerun command are below in this report. Its designated
home is `wiki/problems/arithmetic_functions/E0456/claims/evidence/verify/uniqueness_primes/report.md`.

I read only the supplied extraction for mathematical and review material.
It comprised the subject with the quoted cuts, both proof files, the contract
and the four pages in the supplied reading copy, `references.pdf`. Those
were also the full allowed inputs. The supplied files were read-only and
remained unchanged throughout my examination. I rely on the extraction's
identification of them with the named snapshots and pages. I made no
comparison to a live checkout. I saw no author working context, other
assessment, unsolicited mathematical communication or excluded search
material. I used no network, other paper, project build, supplied code
execution or earlier verdict. I read the illustrative code as text and
performed my own exact computation.

## Restatement

For each positive integer $d$, let $m_d$ be the least positive $u$ for
which $d$ divides Euler's $\varphi(u)$. There exist absolute constants
$c>0$ and $Y_0$ such that for every real $Y\ge Y_0$ at least
$cY/(\log Y)^{55}$ distinct primes $p\le Y$ satisfy

$$
\{d\in\mathbb Z_{>0}\mid m_d=p\}=\{p-1\}.
$$

This implies infinitely many such primes. In particular, the subscript in
$m_d$ ranges over all positive integers, independently of the auxiliary
sieve variable. All logarithms are natural.

I also tested the full intermediate assertion. For fixed $a_j=36^j$,
$1\le j\le54$, $L_j(n)=a_jn+1$ and $L_0(n)=n$, there are fixed $c_1>0$
and $\epsilon>0$ such that for every sufficiently large real $X$ at least
$c_1X/(\log X)^{55}$ distinct composite integers $X<n\le2X$ give at least
two primes among the 54 positive-index forms and have every prime factor
of $\prod_{i=0}^{54}L_i(n)$ strictly greater than $X^\epsilon$.

## Premises

**Local dependencies.** I traced the inference from the count back through
both files, including the roughness, compositeness and infinitude clauses.
The set of project ledger results consumed as established theorems is empty.
The sieve conclusion assumed in the arithmetic file is proved within this
reviewed subject. The divisor criterion is proved there too. No standing
lookup or pending dependency decision is needed, and there is no batch
order. I did not consult a live ledger.

**External statements.** Reading depth for each is **claims checked**.
I checked the formulas and hypotheses against the supplied pages, including
the rendered absolute value signs in the distribution estimate. I use these
statements as literature premises. I did not verify their proofs or the
numerical work underlying the variational lower bound.

**1.** `library/integer_sequences/polymath_2014_variants_selberg_sieve_bounded_intervals_containing/polymath_2014_variants_selberg_sieve_bounded_intervals_containing.pdf`,
published edition, Research in the Mathematical Sciences 1 (2014),
article 12, p. 14, (31)–(33) and Theorem 23(vii). For nonzero real
$L^2$ functions $G$ up to almost-everywhere equivalence, supported on
$\mathcal R_{54}=\{t\ge0:\sum t_i\le1\}$,
$I(G)=\int G^2$ and
$J_i(G)=\int(\int_0^\infty G\,dt_i)^2\,dt_{\ne i}$ on the orthant.
The supremum of $\sum_{i=1}^{54}J_i(G)/I(G)$ exceeds $4.00238$.
Only the definitions from Theorem 22 and the separate bound in
Theorem 23 are needed. No distribution conjecture or prime-tuple
conclusion from Theorem 22 is used.

**2.** `library/primes/maynard_2015_small_gaps_between_primes/maynard_2015_small_gaps_between_primes.pdf`,
arXiv:1311.4600v3, p. 1 (1.3) and p. 2 opening sentence.
Bombieri–Vinogradov gives, for fixed $0<\theta<1/2$ and every fixed
$A>0$,

$$
\sum_{q\le y^\theta}\max_{(b,q)=1}
  \left|\pi(y;q,b)-\pi(y)/\varphi(q)\right|
  \ll_{\theta,A} y(\log y)^{-A}.
$$

Here $\pi(y;q,b)$ counts primes up to $y$ in the indicated class.
The proof needs two applications at fixed endpoints for each $j$ with
$\theta=0.4999$, allowing arbitrarily large fixed $A$. It does not need
a maximum over endpoints or a theorem on general linear forms.

**3.** The same published Polymath PDF, p. 78 immediately before (149), states
$\pi(y)=y/\log y+O(y/\log^2 y)$. This gives both the long-interval
asymptotic at fixed dilation and $\pi(y)\ll y/\log y$ for $y\ge2$,
enlarging the constant on a bounded interval.

Other inputs are standard elementary arithmetic and analysis. I check
their relevant domain, support and convergence conditions below. I did
not use the alternate preprint numbering for the published theorem or
historical attributions as premises.

## Weakest steps

### 1. Preserving the variational margin and controlling the Fourier tails

I tested whether the extra form forces a loss of scale, whether the
boundary conditions remove the useful prime terms, and whether a shift
along a coordinate can invalidate the asymptotic when the excluded prime
varies.

Each coordinate integral has $L^2$ norm at most that of the input by
Cauchy–Schwarz on fibers of length at most one and integration in the
other variables. Thus the quotient is continuous at every nonzero input
and bounded above by 54. The strict supremum bound gives a witness without
requiring attainment. The simplex boundary has measure zero, so density
of smooth functions compactly supported in its open interior lets us fix a
real witness of quotient $>4.002$. Compactness gives a fixed gap $2\delta$
to the sloping face. The derivative $h$ of a nonzero bump inside
$(0,\delta)$ has positive squared norm and integral zero. For
$F=h\otimes G$ the support stays strictly inside the 55-simplex, $J_0=0$,
and $I$ and all 54 old $J_j$ acquire the same factor $\|h\|_2^2$.
With $\rho=2499/10000$ the surplus obeys

$$
\frac{\gamma}{I(F)}
=\rho\frac{\sum_{j=1}^{54}J_j(F)}{I(F)}-1
> \frac{2499\cdot4002}{10^7}-1
=\frac{499}{5000000}>0.
$$

Integrating $F$ above $t$ in each variable gives a smooth $f$ on the
orthant, zero for $\sum t_i>1$ and on $t_0=0$. Extension of $F$ by zero
is smooth, and the lower cutoffs in the definition of the extension of
$f$ leave all orthant derivatives intact while making the extension compact.
Differentiating the moving lower endpoints gives $Df=(-1)^kF$ and
$D(f|_{t_j=0})=(-1)^{k-1}\int_0^\infty F\,dt_j$. Hence the squared mixed
derivative integrals are exactly $I(F)$ and $J_j(F)$. The face operation
precedes differentiation in the surviving variables.

For (1) and (2), set $m=k-\nu$, $\ell=\log(X^\rho)$ and use the transform
$\psi(\xi)=(2\pi)^{-m}\int g(t)\exp(\sum t_i+\mathrm i\xi\cdot t)\,dt$
of the fixed smooth extension. Its rapid decay follows by integration by
parts to arbitrary order. Inversion uses $z_i=1+\mathrm i\xi_i$ and
$e^{-z\cdot t}$. The second factor has independent frequency $\eta$ and
$z'_i=1+\mathrm i\eta_i$. There is a square in the original expression,
so this bilinear inversion uses no conjugation.

For $s=z/\ell$, $s'=z'/\ell$, a permitted prime can divide only the left,
only the right, or both entries in a **single** coordinate. The three
signs are $-,-,+$. Writing $A_i=p^{-s_i}$ and $B_i=p^{-s'_i}$ gives factor
$1-\sum_i(A_i+B_i-A_iB_i)/(p-\nu)$. Nonconstant absolute terms are
$\le3m p^{-1/\ell}/(p-\nu)$, summable for fixed $\ell>0$.
Thus the two inversions and the unrestricted divisor series can be
interchanged even though the inverted exponential kernels have lost the
support cutoff.

For the zeta quotient $Z$ in the proof, its one-coordinate local factor is

$$
\frac{(1-A_i/p)(1-B_i/p)}{1-A_iB_i/p}
=1-\frac{A_i+B_i-A_iB_i}{p}+O(p^{-2}).
$$

All moduli $|A_i|,|B_i|\le1$. The inverse factor is bounded by
$(1+1/p)/(1-1/p)^2$. Multiplication over fixed $m$ and
$1/(p-\nu)=1/p+O(p^{-2})$ leave a ratio $1+O_m(p^{-2})$ at included
primes. At excluded primes the ratio is just the inverse local product,
uniformly bounded, with at most $\omega(W)+1$ exceptions. This bounds
$H=P/Z$ independently of frequencies and the additional prime. No lower
bound on the oscillating factors of $P$ is required. With no additional
prime, uniform summability permits the limit at each fixed frequency pair.
At zero the ratio is $(1-1/p)^{-m}$ on $W$ and
$(1-m/(p-\nu))(1-1/p)^{-m}$ elsewhere. This gives exactly $C_\nu$,
strictly positive since $p>55$ off $W$ and the tail converges absolutely.

Here is a single majorant that also tests the moving frequency split.
For $\Re w>0$, comparing $x^{-1-w}$ with its left endpoint values on
unit intervals costs at most
$\int_1^\infty |1+w|x^{-2-\Re w}\,dx$, bounded for $|w|\le1$.
This proves the pole estimate with uniform remainder. If
$S=|\xi|+|\eta|\le\sqrt\ell$, all arguments $s_i,s'_i,s_i+s'_i$
are $O(\ell^{-1/2})$. Factoring out the poles gives

$$
\ell^m Z=(1+O_m(\ell^{-1/2}))\prod_i\frac{z_i z'_i}{z_i+z'_i}.
$$

The denominator in each fraction has real part 2. Outside this region,
absolute convergence bounds each zeta or reciprocal by
$\zeta(1+1/\ell)\ll\ell$ for $\ell\ge1$. Therefore
$\ell^m |Z|\ll_m\ell^{4m}\le S^{8m}$ there. On both regions
$|\ell^m P|\ll_{m,W}(1+S)^{8m}$. Against two rapidly decreasing
transforms this is integrable even with two further powers of $1+S$.

Dominated convergence now applies for fixed empty exclusion. Inserting
$\int_0^\infty e^{-(z_i+z'_i)t_i}\,dt_i$ in place of each reciprocal
and using mixed differentiation in both factors gives the orthant
integral of $(Dg)^2$. Absolute convergence follows from $e^{-2\sum t_i}$
and the same transform decay. This proves (1). For the difference in (2)
the two extra factors have product of magnitude at most
$u^2|z_i z'_i|$, by integrating the derivative from 0 to $u$. The same
majorant gives the claimed $O_g(u^2\ell^{-m})$ for every $0\le u\le1$
and every permitted exclusion, including $u=0$. No limit uniform in a
varying prime has been assumed.

### 2. The nonmonic progression and the weighted distribution error

I tried to make congruence roots coincide and to obtain a spurious factor
from the prime powers in $a_j$. For 2 and 3 the class 1 works for all
forms. For any larger prime, zero is forbidden by $n$, while the other
forbidden classes lie among the negatives of nonzero squares since
$a_j=6^{2j}$. At most half the units are lost. The determinant for two
positive-index forms is a nonzero difference of coefficients, and the
determinant with $L_0$ is a unit up to sign. Thus $W$ is fixed and
squarefree, a simultaneous admissible $b$ exists by the Chinese remainder
theorem, and off $W$ all 55 roots are defined and distinct.

A nonzero term of the expanded square has squarefree entries. A factor
from $W$ or a prime used in two different coordinates is impossible for
a compatible pair. Conversely the starred restrictions specify exactly
one class modulo $WM$, with $M$ the product of coordinate least common
multiples. For real endpoints the class count is $X/(WM)+O(1)$ by
subtracting floors. Each tuple has product at most $R=X^\rho$. Summing
$R/(d_1\cdots d_{k-1})$ over the first $k-1$ coordinates bounds the
tuple count by $R(1+\ell)^{k-1}$. Thus the total counting error is
$O(X^{2\rho}(1+\ell)^{108})=o(T)$ for
$T=C_0X/(W\ell^{55})$. Equation (1) with $f$ now gives (3).

In the prime count the $j$th divisors must both be 1 since $L_j>R$.
Write $a=a_j$ and $r$ for the class of $n$ modulo $WM$. The map to
$a n+1$ takes that class bijectively to $ar+1\bmod aWM$ in
$(aX+1,2aX+1]$. In reverse, congruence first permits division of the
value minus one by $a$ and then forces the class modulo $WM$.
Primes of $a$ give residue one, primes of $W$ see the unit chosen by
$b$, and primes of $M$ see roots distinct from that for $j$.
Since $\operatorname{rad}(a)\mid W$ and $(W,M)=1$,

$$
\varphi(aWM)=aWM\prod_{p\mid WM}(1-1/p)
=a\varphi(W)\prod_{p\mid M}(p-1).
$$

In particular multiplying by $\varphi(a)$ instead of $a$ here would
miscount by a factor of three.

It remains to justify replacing prime counts by their main terms after
summing over divisor pairs. For either endpoint $y\asymp_a X$,
$aWM\le aWX^{0.4998}\le y^{0.4999}$ eventually. The strict exponent
gap also absorbs flooring an endpoint. Moduli are distinct in $M$ for
fixed $a$. For $E(M)$ the sum of the two maximum absolute discrepancies,
the cited estimate therefore gives
$\sum_{M\le R^2}E(M)\ll_A X(\log X)^{-A}$. The two maxima need not be
attained by the same class. A single squarefree $M$ can occur for at most
$162^{\omega(M)}$ pairs by the three choices of sides at each of 54
possible coordinates. A trivial bound valid also before restricting $M$
is $E(M)\ll X2^{\omega(M)}/M$. Indeed the counts in a progression are
$\le y/(aWM)+1$, $M\le X^{0.4998}$ absorbs the 1, and
$\varphi(aWM)\ge\varphi(aW)\varphi(M)$ with
$M/\varphi(M)\le2^{\omega(M)}$.

To check the cost of collisions, put $D=2\cdot162^2=52488$.
The square of the sum of errors with multiplicities, apart from a fixed
coefficient bound, is at most

$$
\left(\sum E(M)\right)
\left(\sum \mu^2(M)162^{2\omega(M)}E(M)\right)
\ll_A X^2(\log X)^{-A}(1+2\ell)^D.
$$

In the second sum, assigning each prime of a squarefree $M$ to one of
$D$ factors gives $D^{\omega(M)}$ ordered factorizations. Forgetting the
product constraint except for each factor $\le R^2$ costs at most
$(1+2\ell)^D$ in reciprocal mass. The fixed choice $A=52600$ yields
error $O(X(\log X)^{-56})=o(T)$ even with all multiplicities.
The bounded coefficients of the two $f_j$ factors require no
cancellation.

For either fixed $a$ or any of the 54 choices, the prime number theorem
at the endpoints gives a difference $aX/\log X+O_a(X/\log^2 X)$.
For $p\nmid W$,
$(1-54/(p-1))(1-1/p)^{-54}=(1-55/p)(1-1/p)^{-55}$.
On $W$ the ratio of the two local constants is $1-1/p$. Consequently
$C_1/C_0=\varphi(W)/W$. The prime main term relative to $T$ is

$$
\frac{aX}{\log X}\frac{C_1 J_j(F)}{a\varphi(W)\ell^{54}}
\frac{W\ell^{55}}{C_0 X}=\rho J_j(F).
$$

The remaining errors are $o(1)$ on this scale, even for $J_j=0$.
This proves (4) with the stated normalization.

### 3. Deleting small factors without losing the positive excess

Write $S(n)$ for the inner divisor sum, so $w=S^2$. I attacked the
deletion at prime powers, across the cutoff and for the auxiliary
coordinate itself. For $p\mid W$ the progression precludes all the bad
events. For $p\nmid W$ and $p\mid L_i(n)$, only coordinate $i$ can use
$p$. Partition the squarefree tuples in $S$ according as they contain
$p$ or omit it. Removing $p$ in the first group bijects it with the
second group before restricting support, even if $p^2\mid L_i(n)$.
The signs are opposite, so the new coefficient is exactly
$f(t)-f(t+u\mathbf u_i)$ with $u=(\log p)/\ell$. Terms beyond the
cutoff vanish in that formula. On the orthant the new support still
forces product $\le R$ and the coefficient is at most
$2\|f\|_\infty$ in absolute value.

Both tuples in the new square omit $p$, so the extra root condition is
independent in the Chinese remainder theorem modulo $pWM$. This gives
$X B_{0,\{p\}}(f-f(\cdot+u\mathbf u_i))/(pW)$ with the same counting
error as (3). For $p\le X^\epsilon$, $0<\epsilon\le\rho$, estimate (2)
applies since $u\le1$. This proves (5), with the factor $u^2$ present
before summation. On $2^{d-1}<p\le2^d$ the sum of $(\log p)^2/p$ is
$O(d)$ by the cited prime count. Summing gives $O((\log y)^2)$ up to
$y\ge2$. Below 2 the sum is empty. Nonnegativity permits a union bound
over all 55 coordinates even for highly correlated bad events. The lost
weight is at most

$$
K\epsilon^2 T+O\big(X^{3\rho}(1+\ell)^{108}\big)
=K\epsilon^2 T+o(T),
$$

with fixed $K$ independent of $\epsilon$ and $3\rho=0.7497<1$.
For the separate cutoff $(\log X)^{60}$ in coordinate 0 the main
fraction is $O((60\log\log X/\ell)^2)$ and the counting error is
$O(X^{2\rho}(\log X)^{60}(1+\ell)^{108})=o(T)$.

Let $P$ count only the 54 prime candidates. Summing (4) and subtracting
(3) gives $(\gamma+o(1))T$ for $\sum(P-1)w$. The bad set can remove
at most 53 times its weight from this signed sum. Choose a fixed
$\epsilon>0$ with $\epsilon\le\rho$ and $53K\epsilon^2<\gamma/4$,
then take $X$ large. The retained sum is at least $\gamma T/2$. A prime
$n>R$ forces $d_0=1$ in every supported term, so $w(n)=0$ by the
zero face. Since $n>1$, a positive contribution requires composite $n$
and $P\ge2$.

Each retained $L_i(n)\le2a_{54}X+1\le X^2$ eventually. If it has $b$
prime factors with multiplicity then $X^{\epsilon b}\le X^2$.
It has at most $2^{2/\epsilon}$ squarefree divisors. Thus each positive
summand is bounded by $53\|f\|_\infty^2 2^{4k/\epsilon}$, fixed after
choosing $\epsilon$. Negative contributions can only increase the
number of positive ones required. This proves the distinct-integer
lower bound, including compositeness. Also
$\epsilon\log X>60\log\log X$ eventually, which yields the needed
strict logarithmic cutoff.

## Strongest attack

I tried to force a loss of the small positive margin in (4) by combining
the repeated prime powers of $a$ with repeated uses of the same modulus.
Even after correct global scaling, an omitted local condition at a small
prime or an unjustified use of an unweighted discrepancy estimate could
defeat the sign argument.

As a separate normalization check, count residue choices directly at a
prime $p\nmid W$. Before any distinguished root is forbidden, exactly
$p-55$ classes miss all roots. After removing the $j$th root, exactly
the same $p-55$ classes survive among $p-1$ possibilities. Their fractions
are $(p-55)/p$ and $(p-55)/(p-1)$. Relative to the respective ordinary
factors $(1-1/p)^{55}$ and $(1-1/p)^{54}$ these are identical. At
$p\mid W$ the fixed class already avoids all roots and the normalized
ratio is $1-1/p$. If $p^v$ exactly divides $a$, lifting a fixed class
of $n\bmod p$ to prime values fixes one unit modulo $p^{v+1}$ out of
$p^v(p-1)$ units, exactly the extra $p^v$ in the totient denominator.
These finite residue counts check the constants without assuming any
probabilistic law for primes. The weighted distribution calculation in
step 2 separately controls actual prime discrepancies, including their
worst multiplicities. Neither attack produced a loss at the scale of
the margin.

## Arithmetic and transfer to the final count

For $d\ge1$, $\varphi(d^2)=d\varphi(d)$, including $d=1$, so the
minimum exists. If $d\mid d'$ every witness for $d'$ works for $d$.
For odd prime $p$, put $M=p-1$. Then $\varphi(1)=1<M$ and
$\varphi(u)\le u-1<M$ for $2\le u\le M$, whereas $\varphi(p)=M$.
Thus $m_M=p$. If $m_d=p$, then $d\mid M$. For a proper divisor choose
a prime $r\mid M/d$, giving
$m_d\le m_{M/r}\le p$. Conversely each $M/r$ is a proper positive
divisor, so equality there is itself a failure of uniqueness. This
proves both directions of the test. The lower bound requires no claim
for $p=2$.

For $1\le h\le53$, the exponents $(u,v)$ of $2,3$ in $36^h/r$ are
$(2h-1,2h)$ or $(2h,2h-1)$ for $r=2,3$ respectively. The table's
first five binary weights cover $[0,31]$ in integer subset sums.
Successively adjoining $17,18,19,20$ raises the right endpoint to
$48,66,85,105$ without holes, since the translated interval starts
no later than the preceding endpoint plus one. The full range
$u-1=0,\ldots,105$ is needed. For any choice of sum $u-1$, its
$f$-column sum $s$ satisfies $s\le u-1\le v$. With the distinct primes
$q>3$ verified below,

$$
\varphi\left(3^{1+v-s}\prod q\right)
=2\cdot3^{v-s}\cdot 2^{u-1}3^s=36^h/r.
$$

This includes the empty choice at $(h,r)=(1,2)$ giving $C=27$,
and all rows at $(53,3)$. Each included prime multiplies
$C/\varphi(C)$ by $q/(q-1)>1$. The seven apart from 7 and 37 are
at least 257. Thus even the upper bound using seven copies of
$257/256$ is the strict rational bound below, less than 2. We get
$C<2\cdot36^h/r\le36^h$, including the tight case $r=2$.

Pick one pair $i<j$ for each sifted integer and set $q'=a_i n+1$,
$p=a_j n+1$. With $h=j-i$, every $C$ used is less than $36^{53}$.
For $X\ge36^{53}$ we have $a_i n>C$, so $q'$ is a prime coprime to
$C$ and

$$
\varphi(Cq')=(36^h/r)a_i n=(p-1)/r,\qquad
p-Cq'=(36^h-C)a_i n+1-C>0.
$$

Hence both $2,3$ pass the strict minimum test uniformly in the pair.
A fixed $j$ determines $n$ from $p$ so the number of distinct candidate
primes is at least the number of selected integers divided by 54.
In fact the intervals for different $j$ are disjoint, since
$a_{j+1}=36a_j$.

I tried to reuse one failed divisor across many primes. For each failed
candidate the criterion forces some other prime $r\mid M$ with
$m_{M/r}=p$. Such $r$ divides $n$, hence $r>(\log X)^{60}$, even if
it occurs repeatedly. Select just one label $M/r$ per failed prime.
The same label would give the same least witness, so labels are
injective on these primes. They are positive integers at most
$2a_{54}X/(\log X)^{60}$. Compared with the candidate lower bound this
costs at most a fixed constant times $(\log X)^{-5}$ in relative terms.
No assumption about how many divisors belong to a failed prime is needed.

All surviving primes are at most $2a_{54}X+1$. For any sufficiently
large real $Y$, take $X=(Y-1)/(2a_{54})$. It tends to infinity,
$X\ge Y/(4a_{54})$ for $Y\ge2$, and $0<\log X\le\log Y$ eventually.
The half-open sieve interval lies within the interval used by the
arithmetic proof. Hence the bound holds for all such $Y$ and diverges.

## Independent finite check

The illustrative code's divisor range includes the integer square root
and all possible least factors of these nine numbers if composite. Its
assertions require ordinary enabled assertions, and distinctness is
visible separately in the literals. No recorded execution was assumed.
I used multiplicative orders instead. For each candidate $q$ the checked
factorization of $q-1$ has only 2 and possibly 3 as prime divisors.
For every prime $b\mid q$ the supplied witness in my table has order
dividing $q-1$ modulo $b$. The gcd tests exclude every proper divisor
as its order, since each such divisor divides $(q-1)/d$ for some prime
$d\mid q-1$. Consequently $q-1\mid b-1$, forcing $b=q$.
This avoids the trial division stopping rule entirely.

I also inverted the construction, enumerating all subsets and recovering
the implied $(h,r)$ from $u$ before checking their image and computing
each totient from the actual prime divisors of $C$. The following block
is self-contained. To rerun, pass its contents on standard input to
`python3 -IB -` with Python 3.8 or newer. All quantities are exact.
The order witnesses make any search for bases unnecessary.

```python
from math import gcd, prod
from fractions import Fraction

# e, f, q, order witness
rows = [(1, 1, 7, 3), (2, 2, 37, 2), (4, 3, 433, 5),
        (8, 0, 257, 3), (16, 0, 65537, 3), (17, 2, 1179649, 19),
        (18, 1, 786433, 10), (19, 3, 14155777, 7),
        (20, 3, 28311553, 5)]

def check(test, key):
    if not test:
        raise ValueError(key)

qs = [q for e, f, q, a in rows]
check(len(set(qs)) == len(qs) == 9 and min(qs) > 3, "basis")
for e, f, q, a in rows:
    check(e >= f >= 0 and e > 0 and q - 1 == (1 << e)*3**f, q)
    check(pow(a, q-1, q) == 1, q)
    for d in (2, 3):
        if (q-1) % d == 0:
            check(gcd(pow(a, (q-1)//d, q)-1, q) == 1, (q, d))

upper = Fraction(3,2)*Fraction(7,6)*Fraction(37,36)*Fraction(257,256)**7
check(Fraction(3,2)*prod(Fraction(q,q-1) for q in qs) <= upper < 2, upper)
hits = set()
for mask in range(1 << len(rows)):
    group = [row for i, row in enumerate(rows) if (mask >> i) & 1]
    u = 1 + sum(row[0] for row in group)
    h, r = (u+1)//2, (2 if u % 2 else 3)
    v = 4*h-1-u
    t = 1 + v - sum(row[1] for row in group)
    check(t >= 1, mask)
    c = 3**t * prod(row[2] for row in group)
    phi = c
    for p in [3] + qs:
        if c % p == 0:
            phi = (phi//p)*(p-1)
    check(r*phi == 36**h and c < 36**h, mask)
    hits.add((h, r))
check(hits == {(h,r) for h in range(1,54) for r in (2,3)}, "coverage")
print(len(qs), 1 << len(rows), len(hits), upper)
```

I obtained `9 512 106 19179250318664144387/10376293541461622784`,
giving the number of distinct primes, subsets and distinct target pairs,
followed by the upper bound for $C/\varphi(C)$. Twice the denominator
exceeds the numerator. I ran two separate negative checks by changing a
single input row each time, starting from the block above.

- Replacing `(8, 0, 257, 3)` by `(9, 0, 513, 3)` preserves the entry
  formula but gives a composite. It failed with `ValueError: 513`.
- Replacing `(20, 3, 28311553, 5)` by `(3, 2, 73, 5)` leaves valid
  prime witnesses but destroys high-end coverage.
  It failed with `ValueError: coverage`.

Both exited with status 1. For completeness, the short search used to
select my order witnesses is below. It accepts the same rerun command.
It returns the displayed witness for each listed candidate or raises
if none exists. The certificate check above suffices independently.

```python
from math import gcd
for n in (7,37,433,257,65537,1179649,786433,14155777,28311553):
    print(n,next(a for a in range(2,n) if pow(a,n-1,n)==1 and all(gcd(pow(a,(n-1)//d,n)-1,n)==1 for d in (2,3) if (n-1)%d==0)))
```

The finite check certifies the integer data
and coverage only. No sample of sieve outputs was extrapolated.

## Checklist

1. **Quantifiers and scope — survives.** The inequalities are eventual
   and hold for every sufficiently large real endpoint by the floor counts
   and final substitution. No almost-all assertion is upgraded. There is
   no limit inferior or superior substitution. Both the roughness
   exclusions and the failed fibers are charged explicitly.
2. **Circularity — survives.** The arithmetic reduction consumes the
   separately derived sieve estimate. The only inductive coverage step
   adds four specified rows after the binary block. There is no assumed
   termination or appeal to an equivalent uniqueness theorem.
3. **Model and convention changes — survives.** Exact congruences,
   Fourier inversion and bounds on actual prime discrepancies justify
   the transfers. The signed excess is converted into a lower bound for
   actual distinct integers, then primes. No axiom or model-class
   extension is proposed, so the classification pattern is inapplicable.
4. **Finite and statistical overreach — absent.** The enumeration covers
   exactly a finite exponent inventory. The infinite conclusion comes
   from estimates, with no independence assumption for prime events or
   correlated samples. No probabilistic heuristic or relaxed-system
   convergence supplies a theorem.
5. **Uniformity — survives.** Forms, $W$, smooth functions, distribution
   parameters and then $\epsilon$ are fixed before $X$ tends to infinity.
   The Fourier majorant covers changing excluded primes and shifts.
   Counting errors and the bad-weight constant work throughout
   $0<\epsilon\le\rho$. Dependence on the fixed data is harmless.
   No bound for an infinite family is inferred from a finite test.
6. **Extremal conclusions — survives.** Minimum existence and exclusion
   below $p$ are proved directly. The sole variational bound is used in
   its exact quotient units, with strict rational slack and no claim of
   an optimizer. No sharpness claim is required.
7. **Consequences and composition — survives.** The inventory of
   differences is exactly $1,\ldots,53$. The finite construction works
   throughout it. The nonmonic counts, compositeness, two prime values,
   strict roughness, logarithmic consequence, injective failure count,
   endpoint transfer and infinitude all follow at the stated strength.
   I found no omitted hypothesis or unproved intermediate premise.
8. **Computation — survives.** The order certificates, integer totients,
   rational bound and exhaustive image check use exact arithmetic.
   Composite and insufficient-coverage inputs fail with nonzero exits.
   No capped bracket, enclosure or periodic-window calculation occurs.
9. **Reproduction — survives.** I recomputed the finite results from
   the listed inputs and ran the two controls. No gate reads cached
   results. The snapshots state no command or prior execution result
   requiring replication. The illustrative trial division was inspected
   only, as required by the extraction.
10. **Source and verdict fidelity — survives within scope.** The three
    consumed statements match the supplied pages and their applications.
    There is no earlier verifier quotation to authenticate in the
    subject. Any later characterization of this verdict belongs to the
    distinct grader or integrator. The verdict is written in full.

## Verdict and grading

**refutation-failed** for the quantitative third answer and both named
proof snapshots, including the stronger three-condition sieve estimate.
I found no counterexample or unsupported essential deduction under the
specified external premises. This is a mathematical review of the
reconstruction only. It does not establish historical attribution, the
contents of any other manuscript, the first two answers, an independent
proof of the external theorems or a formal verification. A separate
grader must assess this report and its independence.
