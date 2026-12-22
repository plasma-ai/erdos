---
name: integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/evidence/verify/whole_claim/review
title: "Problem 455 — review of the written proof with the substituted theorem"
desc: |
  The uniform finite bound and the full limit with Alpöge's
  Dirichlet theorem in Lemma 6, examined on 22 December 2026.
created: 2026-12-22T05:43:51Z
updated: 2026-12-22T05:43:51Z
---

# Problem 455 — review of the written proof with the substituted theorem

***

## Subject and independence

**Independent mathematical reviewer, GPT-6. Examined on 22 December 2026 at
05:22 UTC.**
The charge was to refute the uniform bound and its consequence or find an
unsupported essential inference in the entire argument with the specified
replacement in Lemma 6. This is one written review. The independent
derivations and attacks are in this report. No computational result,
independent program or rerun is needed.

The frozen excerpts at 04:57:19 UTC on 22 December 2026 are the Statement in
`wiki/problems/integer_sequences/E0455/_index.md` and the Claim in
`wiki/problems/integer_sequences/E0455/claims/2026_12_17_howe_huffman_kohlmeyer_kruer.md`.
The combined subject was frozen at 05:15 UTC that day. The written argument
is Howe, Huffman, Kohlmeyer and Kruer, *Superquadratic growth of sequences
of primes with nondecreasing gaps*, 17 December 2026, Hexagon 2612.03252v1,
`Erdos455.pdf` in the source repository `H0W4RD-dev/erdos-455-proof`,
Theorem 1 and §§1–5 with the substitution below. Its reading copy was
`howe.pdf`. The external statement has the repository locator
`library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_ne_zero_of_half_lt_re.md`.

I had a fresh isolated context, no part in constructing the argument, and
no prior assessment of it in this context. I used only the supplied frozen
material. I read the statement, claim, substitution, external excerpts and
analytic conventions in `../../assets/whole_claim/subject.md`, the review rules
in `docs/verification.md`,
the paper on pp. 1–13 and the references on p. 14. These were the allowed
readings. The acknowledgments, underlying linked files, other reviews,
standing text and author work outside this material were excluded. I had no
excluded communication or search exposure. I used the frozen copies throughout
and saw no change to them. I did not obtain a separate edition or compare
them to a live checkout.

## Restatement

There is one absolute integer $N_0$ such that for every integer $N\ge N_0$
and **every** strictly increasing list of primes $q_0,\ldots,q_N$ with
$q_{i+2}-q_{i+1}\ge q_{i+1}-q_i$ for $0\le i\le N-2$,

$$
q_N>N^2(\log\log N)^{1/16}.
$$

Logs are natural. Equal neighboring gaps are allowed. The list need not be
extendible or consist of consecutive primes. For each infinite list indexed
from 1 satisfying the gap inequality at every index from 2 on, the quotient
$q_n/n^2$ eventually exceeds each fixed real number.

## Premises and reading depth

I traced the proof and the consequence through the frozen text. There are
no native L-claims, pending standing decisions or batch dependencies to
resolve. The order of mathematical use is §1, Lemmas 6, 7, 8, 3, then the
short sample, Lemma 5, Lemma 4, Proposition 2, §2, Theorem 1 and the
one-based consequence. I checked the written deductions at proof depth
in the version so specified.

- The paper attributes its zero-free input to [5, Theorem 1.1] on p. 9.
  I did **not** rely on or verify [5]. I used the supplied statement of
  Alpöge's 20 November 2026 original release in
  `leanprover-community/riemann-hypothesis`, `src/Main.lean`,
  `LFunction_ne_zero_of_half_lt_re`, with `DirichletLNonvanishingRightOfHalf`
  in `src/Statements.lean`, and the supplied expansion of item 3 in the
  27 November 2026 Sutherland record. For every positive modulus $Q$,
  complex Dirichlet character $\chi$ modulo $Q$, and complex $s$ with
  $\Re s>1/2$, the continued $L(s,\chi)$ is nonzero if
  $\chi\ne1$ **or** $s\ne1$. The exception requires both equality conditions.
  This covers imprimitive characters themselves and includes the zeta case
  at modulus 1. Only nonprincipal characters and $\Re s>7/8$ are needed.
- I checked those quantifiers, the exception and the stated function
  against the provided expanded statement and analytic interface, Mathlib
  v4.33.1, `Mathlib/NumberTheory/LSeries/DirichletContinuation.lean`,
  `DirichletCharacter.LFunction` (line 61), `LFunction_eq_LSeries` for
  $\Re s>1$ and `differentiableAt_LFunction` when $s\ne1$ or $\chi\ne1$.
  This is statement depth on the supplied extracts. The original definitions'
  full source, proof terms, formal checks and any third-party certification
  are unexamined. The declaration header alone would not determine the
  mathematical proposition. Reliance is on the expanded source premise as
  supplied, including its identification with that continuation.
- I used standard theorem statements in the forms in the paper and the
  supplied conventions. In particular, the prime number theorem gives
  $\vartheta(x)=\sum_{p\le x}\log p\sim x$ and
  $\pi(2x)-\pi(x)\asymp x/\log x$ (§1, §§5.1–5.2).
  Mertens' prime reciprocal estimate gives
  $\sum_{p\le x}1/p=\log\log x+O(1)$ (§§2.1, 4.2).
  The arguments are positive and tend to infinity uniformly. Quadratic
  reciprocity with the two supplements, the analytic logarithm criterion
  on a simply connected domain, Borel–Carathéodory, three-circles and
  Cauchy's estimate enter §4.1 in the forms applied below. Ordinary
  inequalities for finite probabilities, entropy, and elementary algebra
  enter at the steps indicated below. These classical results are used at
  statement depth. No estimate is imported from [1]–[4] or [6]. The paper
  supplies the determinant and entropy arguments. I did not check historical
  priority, other papers' proofs or attribution beyond the supplied text.

## Basic bounds and uniformity — (1)–(8), (27)

Negating the finite assertion gives arbitrarily large $N$ with some list
satisfying $q_N\le N^2L^{1/16}$, where $M=\log N$ and $L=\log M$.
All bounds below apply to any such list. Take integer indices in
$I=[N/4,N/2]$ and $I^*=[N/5,3N/4]$. The gap $d_i$ is positive and
$c_i=d_{i+1}-d_i$ is a nonnegative integer. The inequalities
$q_i\ge i+2$, $q_i\le q_N<N^3$ and $(N-i)d_i\le q_N-q_i$ give (1),
including the factor 4. Telescoping through the last index of $I^*$ costs
at most $d_{\lfloor 3N/4\rfloor+1}=O(NL^{1/16})$.
Thus $\mathbb E_{i\in I}c_{i+t}=O(L^{1/16})$ for every shift used.
A gap value has consecutive occurrences. At least $\lceil4M\rceil$ of
them would give, for each prime $p\le4M$, at least $p$ progression terms
above $p$. Invertibility of the step would force a multiple of $p$.
Hence the gap would be divisible by $\exp(\vartheta(4M))=N^{4+o(1)}$,
impossible. This bounds every gap multiplicity by $O(M)$.

For the dyadic $Y$ of (2), $e^{(\log L)^2}\le Y\le\sqrt M$.
Write $W=B,b$ with $\lambda=\log W\sim Y^{0.10},Y^{0.001}$ respectively.
Then $\log\lambda\ge0.001(\log L)^2+o(1)$, so every fixed power of $L$
is $o(\lambda)$. Also $\lambda\le M^{0.05}$, $\log Y\le L$,
$M,Y=W^{o(1)}$ and $B=N^{o(1)}$. The integer parts give
$J=2^{\lfloor0.11j\rfloor}\asymp Y^{0.11}=o(b)$,
$m=\lfloor Y^{0.91}\rfloor\sim Y^{0.91}$ and $b=o(B)$.
All windows, including the second differences through shifts of size
$4B$ and their defining prime indices, fit in $I^*$ for large $N$.
The sieve bounds $y=M^{100}$, $z=\exp(L^{24})$ obey $Y<y<z<N/5$
since $100L<L^{24}=o(M)$.

One and two summations of $c$ give $S_i(t)=d_{i+t}-d_i$ and
$H_i(t)=q_{i+t}-q_i-td_i=\sum_{r<t}(t-1-r)c_{i+r}$.
Splitting at $u$ gives (5), in particular the cross term $rS_i(u)$.
Suppress $i$ and use superscript $u$ for offsets based at $i+u$.
The probability $S(4B)>BL^2$ is $O(L^{1/16-2})$ by the mean bound.
Otherwise the greedy intervals starting at the first remaining violator of
(6) are disjoint, end by $4B$ and cover every violator. Their total length
is at most $BL^2/L^4$. Thus at most $B/L^2$ times in $[0,2B)$ are lost.
For retained $t\in A$, $H^t(h)\le h S^t(h)\le L^4h^2$ for $1\le h\le2B$.
Finally (8) at the actual pair would give $p\mid q_{i+t+a}$, impossible
since this is a prime above $p$, even at inadmissible origins.

## Weakest step 1 — from nonvanishing to Lemma 6 and the sieve

### Characters and logarithm

I tested nonsquares with repeated prime factors, negative squares, and a
power of 2 times a square. For any nonsquare integer $\Delta$ of absolute
value at most $N^C$ with fixed $C>0$, zero is excluded. Put
$\Delta=(-1)^d2^a\prod_{\ell\ \mathrm{odd}}\ell^{e_\ell}$.
On positive integers coprime to $Q=4|\Delta|$, reciprocity gives

$$
(4\Delta/n)=
(-1/n)^{d+\sum e_\ell(\ell-1)/2}(2/n)^a
\prod_{\ell\ \mathrm{odd}}(n/\ell)^{e_\ell}.
$$

The first factor has period dividing 4 and the second needs period 8 only
if $a$ is odd, when $8\mid Q$. The remaining factors have periods dividing
$Q$. The Kronecker symbol vanishes exactly off the units. This gives a real
multiplicative character modulo $Q$, also complex-valued by inclusion.
If some $e_\ell$ is odd, choose $n$ a nonresidue there and 1 modulo 8
and every other odd prime dividing $\Delta$. The Chinese remainder theorem
gives character value $-1$. With all $e_\ell$ even, choose $5\bmod8$
if $a$ is odd or $3\bmod8$ if $a$ is even (then $d=1$), keeping
$n\equiv1$ modulo the odd prime factors. Again the value is $-1$. Thus
$\chi\ne1$ even
if imprimitive. For odd prime $\ell$, $\chi(\ell)=(\Delta/\ell)$,
including zero at every odd prime divisor of $\Delta$.

The substituted theorem applies to **all complex points** in
$|s-2|<9/8$, including 1. Excluding real zeros alone would give no such
disk. The continuation is holomorphic there by the stipulated interface.
The disk is simply connected, so fix $f=\log L(s,\chi)$ by prescribing
at 2 the absolutely convergent Euler logarithm
$\sum_{\ell,k\ge1}\chi(\ell)^k/(k\ell^{2k})$ with $\ell$ prime.
Its absolute value is at most $\log\zeta(2)$. On the connected overlap
with $\Re s>1$ the continued logarithm equals the Euler logarithm by
normalization. There is no undetermined multiple of $2\pi i$ at either
endpoint below.

Period sums are zero by multiplying the units by one of the $-1$ witnesses.
Thus $|A(x)|=|\sum_{n\le x}\chi(n)|\le Q$. The integral
$s\int_1^\infty A(x)x^{-s-1}\,dx$ equals the series for $\Re s>1$ by
partial summation and is holomorphic for $\Re s>0$ by local domination.
Uniqueness gives equality with the continuation there. On $|s-2|\le1.10$,
$|L(s,\chi)|\le |s|Q/\Re s\le 3.10Q/0.90$. Therefore
$\max\Re f\le\log Q+O(1)$. Borel–Carathéodory at radii $1.05,1.10$
has factor $2(1.05)/0.05=42$ for $f-f(2)$, so
$\max_{|s-2|\le1.05}|f|\ll_C M$ since $\log Q\le CM+\log4$.

At radius $1-1/L$, absolute Euler summation bounds $|f|$ by
$\log\zeta(1+1/L)\le\log(1+L)$. For $L>20$ the three radii
$1-1/L,1+1/L,1.05$ are ordered. The exponent on the outer bound in
three-circles is
$\theta=\log((1+1/L)/(1-1/L))/\log(1.05/(1-1/L))=O(1/L)$.
Thus $M^\theta=e^{L\theta}=O(1)$ and the middle maximum is
$O_C(\log L)$, even for the largest modulus allowed. For
$\delta=L^{-23}$ and $\epsilon=L^{-3}$, each disk of radius $1/(2L)$
about $[1+\delta,1+\epsilon]$ stays inside that middle disk.
Cauchy's derivative bound is $O_C(L\log L)$, so the difference in
$f$ from the first endpoint to the second has magnitude at most
$O_C(L^{-2}\log L)$.

### Weighted root sum

By integral comparison $\zeta(1+t)=1/t+O(1)$ for $t>0$ small.
Subtract the second endpoint from the first in $\log\zeta+f$.
The result is $\log(\epsilon/\delta)+o_C(1)=20\log L+o_C(1)$.
For each prime power the coefficient $(1+\chi(\ell)^k)/k$ lies in
$[0,2]$. Hence the $k\ge2$ terms have total difference bounded by
$2\sum_{n\ge2}\sum_{k\ge2}n^{-k}=2\sum_{n\ge2}1/(n(n-1))=2$.
The $k=1$ terms are
$(1+\chi(\ell))\ell^{-1}(\ell^{-\delta}-\ell^{-\epsilon})\ge0$.
For $\ell\le y$ the mean value theorem bounds their sum by
$2\epsilon\sum_{2\le n\le y}(\log n)/n=O(\epsilon\log^2 y)=O(1/L)$.
For $\ell>z$ comparison with all integers costs at most
$2(z^{-1-\delta}+z^{-\delta}/\delta)=O(L^{23}e^{-L})$.
The remaining terms are bounded above by $(1+(\Delta/\ell))/\ell$.
This proves precisely the lower bound in Lemma 6. Constants here are
independent of $\Delta$ once $C$ is fixed.

### Actual inputs to Lemma 6 — (28)–(31)

Suppose a rational graph $R$ of degree at most two has at least
$W e^{-\lambda^{0.95}}$ retained hits in Lemma 7. At those times
$P(t)=q_{i+u}+td_{i+u}+R(t)=q_{i+u+t}$. This forces $P$ nonconstant.
With $D_0=e^{5\lambda^{0.95}}$, the last hit and gaps above $D_0$ cost
at most $1+W/D_0=o(W e^{-\lambda^{0.95}})$ starting hits. If no
two successive spacings were short, at least half the spacings up to
rounding would be long. Hence there is a triple $t_1<t_2<t_3$ with both
spacings short. Use the positive Vandermonde determinant $D\le(2D_0)^3$
as common denominator. Cramer's rule bounds each coefficient of $DP$
by $6N^3W^3$. This removes any uncontrolled dependence on $R$.

The second secant slope minus the first is $A_2(t_3-t_1)$ for quadratic
coefficient $A_2$. Both are averages of consecutive gaps in a range of
width at most $L^4(t_3-t_1)$ by retention at $u+t_1$ and are ordered.
So $0\le A_2\le L^4$. At any hit with next spacing $h\le D_0$ the secant
is $P'(t)+A_2h$ and differs from $d_{i+u+t}$ by at most $L^4h$.
Thus $f=d_{i+u+t}-P'(t)\in D^{-1}\mathbb Z$ has $|f|\le2L^4D_0$.
Here $f$ is the local slope error. The pair $(t\bmod D,f)$ has at most
$D(1+4DL^4D_0)$ possibilities. The block of $k=\lfloor\lambda^{0.97}\rfloor$
second differences has sum at most $L^4 k$ by retention, giving at most
$\binom{\lfloor L^4 k\rfloor+k}{k}\le(e(1+L^4))^k$ choices.
Their combined log count is at most
$O(\lambda^{0.95})+k(4\log L+O(1))\le5k\log L$ eventually.

Fix an occurring record. The least residue $t_0$ gives $t=t_0+Dn$ with
$0\le n<W$. For $0\le a<k$, (4) gives the prime value

$$
G_a(n)=P(t_0+Dn)+a(P'(t_0+Dn)+f)+h_a=q_{i+u+t+a}>z
$$

at occurrences, where $h_a$ comes from the block. Writing
$DP(X)=A X^2+E X+F$, the nonconstant coefficients are $AD$ and
$2A(t_0+a)+E$. An occurrence forces the constant term integral.
All heights are $\le N^5$ eventually since $W,D,D_0,k,L=N^{o(1)}$
and $|h_a|\le L^4k^2$. All polynomials share a positive degree and the same
nonzero leading coefficient, even in the linear case $A=0$. Distinct
values at one occurrence preclude equality, and the common leading term
precludes proportionality.

A reducible quadratic factors into two nonconstant integral linear factors
by Gauss's lemma, absorbing any content. A prime value forces a factor
to equal $\pm1$, hence at most four possible $n$. Otherwise all polynomials
are irreducible over $\mathbb Q$ and pairwise coprime. Exclude primes
dividing the leading coefficient or any pairwise resultant. These integers
are nonzero, and the resultants are determinants of order at most four,
so the log of the absolute product is $O(k^2 M)$. At most $O(k^2M)$
distinct primes are lost. The loss in the weighted root formulas is
$O(k^3 M/y)=o(1)$ since $k\le M^{0.0485}$. For each remaining prime
the reductions have full degree and disjoint roots by the resultant
criterion. Each linear polynomial contributes one root. Completing the
square at these odd primes gives $1+(\Delta_a/\ell)$ for a quadratic,
including a single root if $\ell\mid\Delta_a$. Irreducibility makes
$\Delta_a$ nonsquare, with $|\Delta_a|\le5N^{10}\le N^{11}$.
This supplies a single $C=11$ to Lemma 6 **before** summing over the
growing number of polynomials.

Mertens gives $\log\log z-\log\log y+O(1)=23\log L+O(1)$.
The lower bounds per polynomial are thus $23\log L-O(1)$ in the linear
case and $20\log L-O(1)$ in the quadratic case before omissions.
Writing $\nu(\ell)$ for the union size, $0\le\nu(\ell)\le2k<y$ gives
the upper bound. Consequently $19k\log L\le\mu=\sum\nu(\ell)/\ell\le50k\log L$.

The sieve only enlarges the possible $n$ by using $[0,W)$.
For any $j$ chosen primes exactly $\prod\nu(\ell)$ residue classes modulo
their product meet all $j$ bad events by the Chinese remainder theorem.
Each class count differs from its length prediction by at most one.
Even truncation at the least even $h\ge500k\log L$ bounds avoidance
from above by Bonferroni. Restoring the full density product costs at most
$\sum_{j>h}\mu^j/j!$ since each set of $j$ distinct primes
occurs in $j!$ orders in the power. The product is at most $e^{-\mu}$. The tail
is at most
$(e/10)^{h+1}/(1-e/10)$ by $j!\ge(j/e)^j$, so together these are at
most $e^{-18k\log L}$. The additive count error is at most
$(h+1)(2kz)^h$, with log $O(\lambda^{0.97}L^{24}\log L)=o(\lambda)$
by (27). Since $k\log L=o(\lambda)$, the total per record, even in the
reducible case, is at most $W e^{-17k\log L}$. Summing gives
$1+W/D_0+W e^{-12k\log L}=o(W e^{-\lambda^{0.95}})$, a contradiction.
No independence of prime divisibility events was used.

## Weakest step 2 — both determinant estimates and the two distribution laws

For the retained points $(t,H^u(t))$ the first coordinates are distinct
and $<W$. At $W=B$, $H(t)\le B S(t)\le B^2L^2$ by admissibility even
if $0\notin A$. At $W=b$ the chosen $u$ is retained, so $H^u(t)\le L^4b^2$.
Thus both vertical bounds are $W^{2+o(1)}$.

**Multiple components and singular points in Lemma 8.** Start with any
nonempty zero set of the stated kind. With $n=\binom{Y+2}{2}$ columns
there is a rational dependence. A maximal independent column set spans
every further column. On an invertible minor of their rank, solve for
one such column and clear the determinant. This gives a nonzero integer
polynomial $P$ vanishing on the entire set. The log height is at most
$O(n\log n+nY\lambda)=O(Y^3\lambda)$ from the determinant expansion.
This choice avoids any height assumption on the given polynomial.

A fixed nonzero coefficient in $Z$ bounds by $Y$ the number of $t$ with
$P(t,Z)\equiv0$. At every remaining root take its multiplicity $a$ in
$Z$. Then $P_a=\partial_Z^{a-1}P$ vanishes there with nonzero vertical
derivative. Even after differentiating, the log absolute value of this
integer derivative is $O(Y^3\lambda)$ since the extra factor is at most
$Y^Y$ per monomial. It has $O(Y^3)$ prime divisors in
$[W^{0.90},2W^{0.90}]$. There are $\gg W^{0.90}/\lambda$ primes there,
so averaging loses at most half the remaining points for one choice of
$\ell$. If none remained, the bound already holds. Group the good points
by $a$ and the full residue pair. For each occurring $a$, $P_a$ is nonzero
modulo $\ell$ because a derivative is a unit. If its $Z$-degree modulo
$\ell$ is $d$, at most $Y-d$ first coordinates kill its leading coefficient
and elsewhere there are at most $d$ roots. This gives at most $Y\ell$
residues and $Y^2\ell$ groups in total.

At a group center $(x_0,z_0)$ write increments $\xi,\eta\in\ell\mathbb Z$.
In the rationals integral at $\ell$, the coefficient of $\xi^j$ after
substituting $\eta=c_1\xi+c_2\xi^2+c_3\xi^3$ in the centered $P_a$
is $\partial_Z P_a(x_0,z_0)c_j$ plus terms from earlier coefficients
for $1\le j\le3$. The constant is zero. Cancel those three coefficients.
The resulting value is zero modulo $\ell^4$. Subtracting the actual
equation factors the difference by the discrepancy in $\eta$ with
quotient reducing to the same unit derivative. Hence (35) holds for
every member, even when the first coordinates coincide modulo $\ell^2$.

Each of the two row types in (34) is consequently a sum of four fixed
vectors times $1,\xi,\xi^2,\xi^3$ and a row divisible by $\ell^4$.
A nonzero five-row determinant term cannot repeat a fixed vector and
pays at least $0+1+2+3+4=10$ powers of $\ell$. Both absolute determinants
are bounded by $5! W^{1+2+2+3+o(1)}<W^9\le\ell^{10}$.
They vanish over the integers. In a group of at least five, all five-row
minors vanish, while $1,X,X^2,X^3$ have rank four by distinctness.
The first list therefore gives one rational cubic or lower graph $R$
on the whole group. A genuine cubic would make $1,X,X^2,Z$ independent,
and the second list would force $XR(X)$ to agree with a cubic on at
least five distinct arguments, contradicting degree four.

For groups larger than $2Y$ we now have $P(X,R(X))\equiv0$ by degree.
Regardless of the many possible groups, there are at most $Y$ such
distinct graphs as roots over $\mathbb Q(X)$. Lemma 7 counts their
**union** by at most $YW e^{-\lambda^{0.95}}$. All other groups contribute
at most $2Y^3\ell$. Thus the initial size is bounded by
$Y+2(2Y^3\ell+YW e^{-\lambda^{0.95}})\le W e^{-\lambda^{0.94}}$
since $\log Y\le L$ and $\ell\le2W^{0.90}$. This proves Lemma 8.

**Dependence, collisions and averaging in Lemma 3.** For any allowed
set $\mathcal T$ of size at least $W e^{-\lambda^{0.93}}$, sample $n$
independent times with replacement. After any independent prefix of length
less than $n$, its rows have a nonzero rational annihilator. Fix one
before drawing again. A first dependence requires another zero, so by
Lemma 8 the determinant $\mathcal D$ is singular with probability at most
$n e^{-\lambda^{0.94}+\lambda^{0.93}}=o(Y^{-A_0})$ for every fixed
$A_0>0$. Repeated points are included in this failure event.

For $\mathcal D\ne0$ the same height estimate gives
$\log|\mathcal D|\ll Y^3\lambda$. Expand rows at identical integer lifts
within each class $z$ modulo $p$. A bidegree $(a,b)$ costs $p^{a+b}$
and leaves a scalar times a vector fixed by $z,a,b$. Within a class
these bidegrees must be distinct in each nonzero term. For a class of
size $r\ge16$, at most $r/2$ bidegrees have sum at most
$\lfloor\sqrt r/2\rfloor$, by the triangular count. The rest each cost
at least $\sqrt r/2$ powers. Allowing a linear subtraction for small $r$
gives (37). Divisibility survives cancellation. Summing with weights
$\log p$ is bounded by the log determinant, with $O(nY)$ added to
compensate for the linear subtraction.

Conditioning on nonsingularity could bias the class sizes. Instead restore
the singular samples at cost at most $O(n^{3/2}Y)\Pr(\mathcal D=0)=o(1)$
in the weighted sum of class powers. Now unconditional Jensen gives
$\mathbb E n_z^{3/2}\ge(n\nu_p(z))^{3/2}$. Dividing by
$n^{3/2}|\mathcal P|\log Y\asymp Y^4$ proves (17), with bound
$O((Y^3\lambda+nY)/Y^4)=O(\lambda/Y)$.

For (18) two independent times in the same long-scale set give identical
integer $S$ values with probability $O(M/|\mathcal T|)$ by the gap run
bound. Off equality the absolute difference lies in $[1,BL^2]$, giving
a total weight of dividing primes at most $\log(BL^2)=O(\lambda)$.
Equality costs $O(YM e^{\lambda^{0.93}}/B)=o(1)$ in expectation.
Modular equality has probability $\sum_z\sigma_p(z)^2$ and dividing the
weighted estimate by order $Y$ gives (18). Both distribution estimates
are uniform in the subset chosen before averaging over primes.

## Weakest step 3 and strongest attack — the prime-dependent exceptions

I tried to defeat (26) by concentrating the passing maps on different
successful origins for every prime. Applying Lemma 3 to the set of
successful origins at each prime would be invalid. The argument survives
because a common sample fixes a partition independent of the prime, and
one successful member at a given prime controls the passing maps of
the **whole** class. Here are the details, including the quantitative
losses on which this distinction depends.

For fixed admissible $i$, the forbidden set $T_p$ has at most
$\sum_{h=1}^J(1+L^4h^2)\ll Y^{0.34}$ elements by $L^4\le Y^{0.01}$
eventually and $J<p$. Two hits at $s,s+h$ would give
$h(v+S(s))+H^s(h)=0\bmod p$, impossible for a protected first hit and
$1\le h\le J$. Fix $\mathcal F$ and $m$ deficient lines $\Gamma_p$ at
each of its primes before any samples, as in §3.1.

The short starts $\mathcal U$ lose at most $b+O(B/L^2)$ positions from
$[0,B)$ since missing times cost at most $bB/L^2$ missing pairs and
each rejected window for density loses over $0.001b$ pairs.
At a retained start, (17) applies to at least $0.999b$ times. Scaling
their probability law down to mass $1/b$ per time can only decrease
$T(\mu)=\sum_z\mu(z)^{3/2}$, whose prime mean is thus $O(Y^{-0.999})$.
Removing points of mass above $p^{-1.99}$ costs at most
$p^{0.995}T(\mu)$, of mean $O(Y^{-0.004})$. By Markov, mass below
$0.998$ after removal occurs for a vanishing proportion of primes.

For a regular pair with remaining mass $M_0$, each point lies on $p$
of the designated lines, two different points on at most one. Hence
$\sum w=pM_0$ and $\sum w^2\le M_0^2+(p-1)\sum_z\mu(z)^2$.
The sum of squares about $M_0/p$ is at most $p^{-0.99}$ by the point
cap. A line below $0.99/p$ costs at least $(0.008/p)^2$, so there are
$O(p^{1.01})$ such lines. Removing marked samples with
$v+S^u(r)\in T_p$ affects at most $|T_p|$ lines per sample and costs
at most $|T_p|$ summed mass. At most $100p|T_p|$ lines lose more than
$0.01/p$. This proves (20) even with different marks at a single point.

Every $g_{\tau,s,h}(v,x)=(v+s,x+\tau v+h)$ is bijective. If fewer than
$0.03m$ images are exceptional, the sum of good marked masses is at least
$0.97\cdot0.98m/p=0.9506m/p$. Pairwise overlaps cost at most
$\binom m2 p^{-1.99}=o(m/p)$ since $mp^{-0.99}=O(Y^{-0.08})$.
The lower bound $0.95m/p$ therefore holds after restoring all retained
times too. This verifies the small slack in (23).

In Lemma 5 let $R(s)=\sum_v|\Gamma_v||E_{v+s}|$. Its sum is $m|E|$,
so $D=\{s:R(s)>mY^{0.45}\}$ has size $O(Y^{0.89})$. Outside $D$, one
slope contributes at most $\sqrt{R(s)}=O(Y^{0.68})=o(m)$ matches,
including for highly concentrated $\Gamma$. At least $0.03m$ matches
therefore produce $\gg m^2$ ordered match pairs of different slopes.
Each pair determines $(\tau,h)$ by subtracting the intercept equations
and dividing by the slope difference. Thus projecting to $(\tau,h)$
gives at most $O(\sum_{s\notin D}R(s)^2/m^2)=O(Y^{0.45}|E|)=O(Y^{1.79})$
possibilities. This constructs the cover without a
regularity assumption on $\Gamma$ or $E$.

With $K=\lceil Y^{0.09}(\log Y)^2\rceil$ independent uniform short draws,
a fixed map with the preceding lower bound passes the $0.92m/p$ test
with probability at most $\exp(-cKm/p)$ by the Bernoulli lower-tail bound
with relative drop $1-0.92/0.95$. Since $Km/p\gg(\log Y)^2$, a union
over $p^3$ maps still costs $o(1)$. Average over $u,p$, adding irregular
pairs, to obtain (24). No union over exponentially many starts and no
independence across maps or primes is needed.

For a fixed common sample each recorded offset is at most $L^4b^2$ and
each mark at most $L^4 b$, besides one retention bit per time. Thus the
log number of classes is $O(K\log b)=O(Y^{0.091}(\log Y)^2)=o((\log B)^{0.93})$.
Classes smaller than $B e^{-(\log B)^{0.93}}$
contain $o(B)$ starts in total. At a prime in $\mathcal F$ with any
successful representative in a large class, use its exceptional set in
Lemma 5. Condition (22) and hence passing for every fixed map use only
the common sample, record and fixed $\Gamma_p$. The cover therefore
works for all passing maps of that class. Take empty covers elsewhere
when no successful pair needs covering.

Use all members of the class for Lemma 3 at $W=B,u=0$. Cauchy–Schwarz
on residues and then primes bounds the mean probability of
$S(u)\in D_p$ by $O((Y^{0.89}Y^{-0.90})^{1/2})$.
Hölder on the pair residues and concavity on primes gives
$O(Y^{1.79/3}(Y^{-0.90})^{2/3})$ for $(u,H(u))\in F_p$.
Both vanish. Since $g_u=g_{u,S(u),H(u)}$, this bounds all successful
pairs with $g_u$ passing. Weighting classes by their sizes, adding the
small classes, then averaging samples and adding (24) gives (26).

Conversely (5) gives exactly the global hit equation at $u+r$ and
$v+S(u+r)$ for the mark. The time is in $[0,B)$ since $u\le B-b$,
and each time has probability at most $1/|\mathcal U|$ by counting
at most $b$ decompositions. By a union bound over $\Gamma_p$, the mean
counted fraction is at most $(B/|\mathcal U|)0.90m/p\le0.91m/p$ for
each $p\in\mathcal F$. Markov gives passing probability at least
$1-0.91/0.92=1/92$. Thus (26) forces $|\mathcal F|/|\mathcal P|=o(1)$,
proving Lemma 4. Outside $\mathcal F$, at most $m-1$ lines fail. Each
shift $a<J$ costs at most $a$ protected hits at the left end and
$J/B=o(1/p)$. The $J$ shifted events are disjoint by separation and
imply rejection, so the remaining lines have rejection probability at
least $0.89J/p$. This proves Proposition 2.

## Entropy and the actual conclusion — (9)–(16)

I tested whether the exceptional set could follow the realized state so
closely that the lower bound counts no information. At a fixed $i$ use
the distribution $\pi_{O_p(i)}$ of a **fresh draw** from the same
earlier-prime class. For this distribution the exceptional set fixed by
$i$ has outside mass $\alpha$. Recording membership and the state costs
at most $\log2+(1-\alpha)\log m+2\alpha\log p$ on good pairs and at
most $2\log p$ on bad pairs. The enlargement to the whole plane makes
$\alpha=0$ on the latter. Averaging the left side gives $H(X_p\mid O_p)$
even when the sets vary within a class. With $\beta_p=\mathbb E\alpha$
and bad frequency $\eta_p$ the coefficient of $\log p$ is thus at most
$0.91+1.09(\beta_p+\eta_p)$ up to additive $O(1)$ in entropy, since
$m\le(2p)^{0.91}$. The band mean of $\eta_p$ is uniformly $o(1)$ by
the two error bounds for origins and primes.

For any initial product $P$, $\log P\ll\sqrt M$ and $P<N$.
The number of gap values in one residue is $O(NL^{1/16}/P+1)$ and
each occurs $O(M)$ times. Thus the largest probability is at most
$O(ML^{1/16}/P)$ and its negative log is at least $\log P-O(L)$.
The states determine the gap modulo $P$ by the Chinese remainder theorem,
so the chain rule gives (10). Comparing with (9) yields a lower bound
$-O(L+r)$ for every length-$r$ prefix sum of
$(\beta_p+\eta_p-9/109)\log p$, since $0.09/1.09=9/109$.
Partial summation with $w_p=1/(p\log p)$ costs at most
$O(Lw_{\min p}+\sum w_p)=o(1)$, by $\min p\ge e^{(\log L)^2}/2$
and the dyadic prime count giving a convergent tail of $\sum1/(p\log p)$.
The bands are contiguous up to endpoints within fixed factors of the
limits in (2). Mertens gives a reciprocal sum
$\log L-2\log\log L+O(1)$, and within-band weights $1/p$ vary by at most
two. Hence bad pairs cost $o(\log L)$ in this sum. This proves (11).

For the independent time $t$, the observation $D_j$ determines the
rejection set by (5) and its recorded block. In each positive-probability
cell $(O_p,D_j)$, the posterior $\nu$ is supported on the complement of
that set. Its prior mass there is positive. Normalizing the prior on the
complement and expanding relative entropy yields
$D(\nu\Vert\pi)\ge-\log(1-\pi(R))\ge\pi(R)$ by nonnegativity.
The expectation is conditional mutual information. Holding $i$ fixed
when averaging over $t$ preserves the prior and gives at least
$0.89J\alpha/p$ by the definition of the exceptional set.
The chain rule uses the **same** $D_j$ within a band, with conditioning
on exactly the earlier states. Summing after division by $J_j$ gives
(12), at least $0.89(9/109-o(1))\log L$.

For the reverse bound a nonnegative integer of mean $a>0$ has entropy
at most $\log(1+a)+a\log(1+1/a)\le\log(1+a)+1$ by comparison with
the geometric law of mean $a$. At zero mean it is deterministic.
Thus $H(c_i)\le(\log L)/16+O(1)$, while at fixed $t$ the means of
$F_t=(S_i(t),H_i(t))$ are $O(BL^{1/16})$ and $O(B^2L^{1/16})$,
giving $H(F_t)=O(\log B)$ by subadditivity.

The map $(v,x)\mapsto(v+S,x+tv+H)$ at fixed $F_t,t$ is invertible
separately on both the current tuple $U$ and previous tuple $Z$.
With primes on variables denoting shifts and $V=C_J(i+t)$, the chain
rule gives

$$
I(U;F_t,V\mid Z)\le H(F_t)+I(U';V\mid Z',F_t)
\le2H(F_t)+I(U';V\mid Z').
$$

For the second inequality enlarge the observation to $(V,F_t)$ given
$Z'$ and expand with $V$ first. Simply removing the conditioning on
$F_t$ could be wrong. Couple uniform $I+t$ and $I$ to coincide except
with probability $\rho=t/|I|$. Given either function value, the mismatch
bit and, on mismatch, the other index recover the other value. This
bounds the absolute difference in each joint entropy by
$H_{\rm bin}(\rho)+\rho\log|I|=O((B/N)\log N)$, including zero shift.
It avoids any dependence on the alphabet size. Averaging at fixed $t$
is valid since $I(U;t\mid Z)=0$. This proves (14), whose normalized
errors sum to $O(\sum_j Y^{-0.01})=o(1)$ by geometric decay.

For $n\mid n'$ split $C_{n'}$ into length-$n$ blocks. The earlier
blocks and initial states determine the shifted states at each new
start by (4). Conditioning only on those shifted states increases or
preserves each conditional entropy. The same coupling costs
$O((n'/N)\log N)$ per block, hence $O(N^{-1+o(1)})$ after normalizing
the sum since $n'=N^{o(1)}$. This is (15). Each normalized information
is $f_{Z_{j-1}}(J_j)-f_{Z_j}(J_j)$ after removal of the shifts. Consecutive
lengths are powers of two with divisibility, including equality. Telescoping
over $O(L)$ bands with (15), dropping the last nonpositive term and
bounding the first by the case $n=1$ gives (16).

The lower coefficient $801/10900$ exceeds $1/16$ since $12816>10900$.
This rules out arbitrarily large offending lengths even if the
list changes with each length. This gives the absolute threshold
and strict bound. For the problem's indexing use the prefix
$q_1,\ldots,q_n$ with $N=n-1$ gaps. For every $n\ge N_0+1$ sufficiently
large,

$$
\frac{q_n}{n^2}>
\left(1-\frac1n\right)^2(\log\log(n-1))^{1/16}\longrightarrow+\infty .
$$

This is an eventual lower bound at every index, so it proves the full
limit.

## Checklist verdicts

### Erdos audit

| Item | Finding |
|---|---|
| Quantifiers and scope | Clear. The absolute threshold covers every list, equality of gaps and every sufficiently large prefix. |
| Circularity | Clear. The local estimates follow from the negated bound and the given hypotheses. The lemma order above has no return dependency. |
| Model and convention changes | Clear. The supplied continuation, actual prime states, marked times, shifted origins and indexing are connected explicitly. |
| Finite and statistical overreach | Clear. All laws are exact finite distributions. Shared samples are averaged without assuming independent successes. |
| Uniformity | Clear. The character estimate uses a fixed height exponent. The two scales, arbitrary fixed subsets and entropy errors admit uniform bounds. |
| Extremal conclusions | Clear. The quotient itself tends to infinity. No optimal exponent or attained extremum is asserted. |
| Consequences and composition | Clear. The root sum supplies (30), the graph and gap bounds yield the two residue laws, the incidence bounds give (12), and (16) contradicts it. The prefix consequence follows separately. |
| Computation | Inapplicable to executable checks. The numerical inequalities and truncation errors are derived above. |
| Reproduction | Inapplicable. The deduction uses no numerical experiment, executable certificate or advertised rerun. |
| Source and verdict fidelity | Clear for the supplied material only. The finite claim agrees with Theorem 1. The substituted theorem is explicit. No judgment on the printed reference [5] or a formal replay is implied. |

### Canonical modes and named patterns

| Mode or pattern | Finding |
|---|---|
| Almost all upgraded to all | Clear. The exceptional-prime proportion remains in $\eta_p$ and is summed with its actual weights. |
| Induction presupposing termination | Inapplicable. Greedy covering advances on a finite interval and determinant expansion uses finitely many rows. |
| Probabilistic or averaging heuristic | Clear. Bounds use explicit distributions, union bounds, moment inequalities and a lower-tail estimate for independent draws. |
| Circular equivalent statement | Clear. Neither the finite growth theorem nor a prime-sequence limit is assumed. |
| Exceptional sets dropped from density estimates | Clear. Omitted times, sieve exclusions, singular determinants, irregular pairs, small classes and bad origins are all charged. |
| Finite verification beyond base cases | Inapplicable. There is no extrapolation from checked lengths. |
| Relaxed or averaged convergence | Clear. The actual state survives every rejection test, and a fixed candidate list yields the contradiction. |
| Model-class transport instead of entailment | No classification claim. The precise nonvanishing premise entails the needed disk statement for the constructed character. |
| Uniformity from finitely many instances | Clear. No sampling of moduli or sequences supplies a uniform constant. The height and scale estimates prove it. |
| Extremal claims in own units | Clear. The explicit one-based ratio includes the square of the index correction. No sharpness is claimed. |
| Consequence sentences | Clear. The strict finite bound and full limit were tested separately. |
| Carry quantified hypotheses | Clear. Retention, polynomial degree, nonzero resultant, sample size, origin and prime independence where required, and divisibility of lengths are maintained. |
| Composition inherits unproved premises | Clear with the declared external reliance. The source-owned zero-free statement is taken at statement depth. Its application and downstream estimates are proved here. |
| Reproducibility notes | Inapplicable. No rerun or harness coverage claim is used. |
| Verifier quotations | Inapplicable. No standing text or earlier verdict was supplied or relied upon. |
| Verdict words in full | Satisfied below. |
| Certified brackets and caps | Inapplicable. The sieve truncation has an explicit mathematical tail estimate. |
| Harness with no failing input | Inapplicable. No harness. |
| Cached gate | Inapplicable. No gate or cached result. |

## Verdict and grading

**refutation-failed** for Theorem 1 and its one-based consequence using
the specified replacement in Lemma 6. I found no counterexample or
unsupported essential deduction under the stated external premise.
This finding relies on Alpöge's nonvanishing theorem as supplied. It
does not verify its proof, a formalization, or the original appeal to
[5, Theorem 1.1]. A separate grader must assess this report and its
independence.
