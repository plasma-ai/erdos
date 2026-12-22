---
name: problems/diophantine_problems/E0931/claims/evidence/verify/whole_claim/report
title: "Problem 931 — independent examination of the written proof"
desc: |
  Review of Liu's written proof of Problem 931, including independent finite
  checks. The verdict is refutation-failed with OpenAI's Theorem A as an
  external premise.
created: 2026-12-22T05:35:19Z
updated: 2026-12-22T05:35:19Z
---

# Problem 931 — independent examination of the written proof

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer, GPT-6. I received a fresh,
isolated assignment to find a false statement, a failed deduction or a missing
case. I did not construct the proof, help develop it, or use prior reviews. No
excluded discussion, verdict, advocacy or search material reached me. I used
only the supplied reading copies, read the seven source programs as text and
did my own finite checks. I observed no change to the frozen subject. I made no
repository or network inspection.

**Subject.** Frozen 2026-12-22 04:57:24 UTC. Examination completed 2026-12-22
05:09:02 UTC. The repository-relative texts as extracted in `subject.md` are
the Statement and Formulation of
`wiki/problems/diophantine_problems/E0931/_index.md` and the Claim of
`wiki/problems/diophantine_problems/E0931/claims/2026_12_12_liu.md`. I assessed
the entire ordered-block conclusion, including adjacent and equal-length
blocks. I used the versions identified in the extraction. The allowed and
actual read set consists of the following material.

- `subject.md` and `verification.md`, including the full report and checklist
  rules.
- Liu, version 1, 13 December 2026, `JSP-000773.md`, and the same date's
  version 1 of `Erdos-931-power-separation.md` as `power.md`, §§1–3. The latter
  supplies the equal-order exclusion.
- All of `Erdos-931/` in the supplied version. Appendices A–D are
  `Erdos-931-strict-degree-bound.md`, `Erdos-931-equal-lengths.md`,
  `Erdos-931-triples.md` and `Unequal-lengths.md`. I read their proofs and all
  of `verify_931_boundary.py.txt`, `verify_931_equal_lengths.py.txt`,
  `verify_931_lengths_4_to_6.py.txt`, `verify_931_triples.py.txt`,
  `verify_small.py.txt`, `verify_ranks.py.txt` and `verify_ranges.py.txt`. The
  extra `.txt` is a reading-copy suffix.
- In that directory the independent checks consumed all records of
  `Equal4-weight10.txt`, `Equal5-weight6.txt`, `Equal6-weight5.txt`,
  `triple-low.txt`, `triple-middle.txt`, `triple-high.txt`, `jets-19-5.json`,
  `jets-18-4.json`, `jets-17-4.json`, `small-jets.json`,
  `small-identities.json` and `rank-intervals.json`. The long coefficient lists
  were read programmatically.
- The whole supplied `height.tex` and all five image excerpts in `venkat.pdf`.
  Source locations and limits appear below. I did not follow links, execute
  commands from the source or run any third-party proof program.

**Independent evidence.** The mathematical checks are below. The accompanying
`bounds.py`, `jets.py` and `interpolation.cjs` contain my checks. From the
directory containing these files and the frozen `Erdos-931/` inputs, use Python
with assertions enabled and Node.js with its built-in modules.

~~~sh
nice -n 19 python3 -I -B bounds.py
nice -n 19 python3 -I -B jets.py
nice -n 19 node interpolation.cjs matrices
nice -n 19 node interpolation.cjs slopes
~~~

These commands regenerate the checks from the source data. The source's own
package installation and seven command lines were outside the static-reading
permission. I make no claim that they run verbatim on any particular system.
All mathematical computations on which my assessment rests were executed
independently.

## Restatement

For each fixed pair of integers $k\ge\ell\ge3$, the set of pairs
$(x,y)\in\mathbb Z_{\ge0}^2$ with $x+k\le y$ for which precisely the same
primes divide the products of $x+1,\ldots,x+k$ and $y+1,\ldots,y+\ell$ is
finite. Multiplicities are immaterial, since each radical is squarefree. If
only finitely many second coordinates occur, each bounds the first. The
converse is immediate. This identifies the claim with the question under the
extracted convention. There is no assertion here for a shorter earlier block, a
uniform bound over lengths or an effective list of exceptional pairs.

## Premises and transfer to a curve

I found no native claim consumed in the statement, proof, finite tests or
consequences. There is no pending dependency, batch order or supplied earlier
attack cycle. The problem and claim texts specify the target. I did not use the
linked formal statement or the account of the historical version as
mathematical evidence.

- OpenAI, *Vojta's conjecture and strong Bombieri–Lang*, December 2026, Theorem
  A and height conventions, original `build/main.tex` lines 223–287.
  **Statement checked only.** I rely on this external theorem as stated. Its
  proof is absent. It gives a proper closed exceptional subset and a constant
  with $h_{K_X+D}\le d(F)+N^{(1)}_S+\epsilon h_A+C$ off the subset for field
  degree at most $r$. Here $X=\mathbb P^1\times\mathbb P^1$ is smooth, proper
  and integral over $\mathbb Q$, the reduced coordinate fibres meet
  transversely, $A=\mathcal O(1,1)$ is big, $r=1$, $\epsilon=1/4$, $S$ contains
  infinity and $F=\mathbb Q$ has $d(F)=0$. Monomials of the two bidegrees give
  the projective height presentations. The product model and the union of the
  marked fibres work after omitting finitely many primes. At an integral pair a
  finite reduction touches precisely when a factor vanishes. The source
  explicitly charges even a crossing only once. The two contributions at
  infinity increase the marked bidegree to $(k+1,\ell+1)$ before subtracting
  $(2,2)$.
- Venkat, *Equal prime divisors in disjoint blocks of consecutive integers*,
  2611.00599v1, 18 November 2026, §§3.1, 3.5, 4.8, pp. 6, 8–9, 13–14. **Claims
  checked and proofs checked in the used scope.** §3.5 uses a conditional
  height input. Theorem A above supplies exactly that input here. §3.1 supplies
  the bound of two on poles plus unmatched geometric points. §4.8 gives
  finiteness for a rational curve over $\mathbb Q$ with real conjugate
  coordinate poles, orders $d,e$ at both, exactly matched inverse images and
  $\ell\ge 2d/\gcd(d,e)+1$. I checked its argument through the common quadratic
  in the needed case $e=d$ and give an independent finish below. The general
  criterion, its last two cited results and the other exclusions mentioned in
  §3.5 were not needed or verified.
- I use the standard $S$-unit equation, Siegel's necessary condition for
  infinitely many $S$-integral points and Riemann–Hurwitz in precisely the
  forms given in `subject.md`. They are standard theorem inputs, with no
  underlying proofs inspected. Other basic facts used here include finite
  normalization of curves, a rational parametrization of a smooth genus-zero
  curve with a rational point, the equality of zero and pole degrees on a
  projective curve, and elementary finite-dimensional algebra. There is no
  extra arithmetic hypothesis on the integer pairs.

For positive $x$, equal supports give
$\log\operatorname{rad}(F_kF_\ell)\le\log F_k\le k\log x+O_k(1)$. Thus
$(\ell-5/4)\log y\le(5/4)\log x+O_{k,\ell}(1)$. Replacing $\log x$ on the right
by $\log y$ leaves coefficient $\ell-5/2\ge1/2$ on the left. In the second
version of the argument this coefficient is $\ell-2-2\eta>0$. For fixed $x$,
including zero, take $u=y+2,\ v=-(y+1)$ in $u+v=1$ with primes dividing
$F_k(x)$ and infinity. This also rules out vertical components. The ordering
rules out horizontal ones.

The proper closed set has finitely many geometric components, of dimension at
most one. Infinitely many rational points force a curve stable under
conjugation since otherwise two distinct irreducible curves would meet
infinitely often. Discard finitely many singular points to lift to its smooth
normalization. The two nonconstant maps have poles. Over a splitting field omit
the finitely many places of bad reduction of the curve, maps, sections and
distinct marked images. A lift reducing to a pole is impossible for integral
coordinates. At a first-only mark the first product vanishes modulo the prime
below, so the rational second product also vanishes there. This contradicts
good reduction of the second image away from its grid. The reverse case is
identical. Thus the lifts are integral away from the union of poles and the
symmetric difference. This union is nonempty, so its complement is affine.
Siegel gives genus zero and at most two geometric punctures. A rational lift
identifies the normalization with $\mathbb P^1$.

For two rational poles, a rational parameter sending them to $0,\infty$ and its
inverse are regular on the affine normalization. Both are integral over the
rational affine coordinate ring of the image. In each monic equation take a
common denominator $B$ for the values of the polynomial coefficients at all
integral pairs. A rational root with valuation below $-v_p(B)$ would have its
top term of uniquely lowest valuation. Hence both numerator and denominator of
the parameter are bounded. Two remaining poles must be conjugates, both used by
both functions with equal orders within each pair. Nonreal poles would leave
the functions bounded on the compact real locus. One pole is rational. At a
pole the ratio of growth exponents is $\rho=n/m$, with $m,n$ the orders **per
pole**. An unbounded subsequence approaches a pole and $y\asymp x^\rho$,
forcing $\rho\ge1$. These conclusions hold before translating, centering or
rescaling the grids.

## Weakest steps and independent derivations

### 1. Equal orders and the last exceptional point

For two poles with equal orders $d$ the reduced denominator is one, and the
cited threshold is exactly three. I tried allowing opposite leading ratios at
the two poles. Write $r_1,r_2$ for the nonzero limits of $g/f$ in the original
coordinates. The normalized fibre averages $S$ from the second grid to the
first and $T$ in reverse preserve polynomials of degrees at most two by
finiteness of the traces off infinity and growth there. Each pole receives half
the sheets. On quadratic leading coefficients $ST$ acts by

$$
(r_1^2+r_2^2)(r_1^{-2}+r_2^{-2})/4\ge1.
$$

Restriction is injective on both grids. The stochastic matrix is a contraction
in the maximum norm, hence the quotient eigenvalue is one and
$r_1^2=r_2^2=r^2$. Along an unbounded positive branch $r^2\ge1$. Cesàro
averages of iterates of $X^2$ have bounded values on the grid and thus bounded
coefficients. A limit point is a fixed monic quadratic $U$. Its maximum on each
connected component of the bipartite incidence graph propagates along every
two-step path with positive probability. So $W=TU$ agrees with $U$ across every
edge. Its leading coefficient is $1/r^2$. The difference $U(f)-W(g)$ has pole
degree at most $4d-2$ by cancellation at both poles. It has at least
$2d(k-1)\ge4d$ distinct zeros by ramification, hence vanishes.

Complete squares to get $(g-b)^2=r^2(f-a)^2+C$ for real $a,b,C$. If $C=0$, one
linear factor vanishes identically and the ordered affine case below applies.
Otherwise each fixed grid value of $f$ realizes both possible values of $g$ on
the conic, counting a repeated root once. Indeed the projective image is the
full irreducible conic, and finite points lift off the poles. The reverse holds
too. Matching therefore makes each grid symmetric about its respective centre
$a,b$. The distinct squared distances to the centres correspond in strictly
increasing order. Equal grid lengths give at least two identical distances on
both sides, forcing $C=0$. Unequal lengths require
$\lceil k/2\rceil=\lceil\ell/2\rceil$, hence $k=\ell+1$ even. The first two
squared distances are $1/4,9/4$ versus $0,1$, giving $r^2=1/2$. This
contradicts the ordered branch. This closes the equal-order application without
assuming the unprovided end results of §4.8.

For one pole of degree $d$ on each side the ratio $a$ of the leading
coefficients is real and at least one. After translating to grids starting at
zero the trace of the $j$th power is a polynomial of degree $j$, leading
coefficient $a^j$ or $a^{-j}$ in reverse. This follows by symmetry in the roots
and the common limit on every sheet. At least $k-1$ first levels are fully
matched. The first moment across their extreme levels has variation at least
$a(k-2)$. Equality with $\ell-1$ forces all samples on the two extreme fibres
to attain the respective extremal values. Their union has at least $d+1$
distinct points by the derivative bound. This forces an affine relation.
Otherwise $a(k-2)<\ell-1$, hence $k=\ell$. Both outer first levels cannot be
complete by the same argument. The sole mismatch lies over one of them, which
can be placed at zero by reflecting both grids. Every reverse level is complete
and equality $a=1$ is excluded by the reverse endpoint argument.

Write $L=k-1$. The stochastic reverse operator has trace $\sum_{j=0}^L a^{-j}$
by polynomial interpolation. There are at least $Ld+1$ distinct matched points,
at most $d$ diagonal ones and each off-diagonal one contributes at least $1/d$
to the off-diagonal sum. Consequently the trace is at most $2-1/d$. For $L\ge3$
this contradicts $1/a>(L-1)/L$. For $L=2$ it forces $8/5<(1+\sqrt5)/2<a<2$. The
only off-grid sample is real because the affine first moment is real on the two
complete levels and that sample has positive multiplicity. Substitution in the
weight table of `power.md` gives the three rows
$(27,54,32),(27,32,27),(86,27,27)$ after the diagonal bonus. All contributions
are nonnegative, even the square on the exceptional sample. The second-moment
constant and linear errors cancel by the zero sum and zero first moment of each
quadratic coefficient list. The two sums are $4a^2-33a+58$ and
$36-18/a-18/a^2$. Adding 19 must give more than 54. At $8/5$ it gives
$52.15875$ and its derivative is bounded above by $16-33+18(5/8)^2+36(5/8)^3<0$
throughout.

Finally an affine relation has positive slope at least one. Every finite level
of $f$ occurs, so the two target sets pulled back to its line differ by at most
one value. Equal cardinality forces coincidence. Otherwise the shorter
progression lies in the longer with length deficit one. Its step is a positive
integer at most one. In original coordinates $g-f$ is then zero or one,
contradicting $y-x\ge k$. This proves $\rho>1$. The power-separation
consequence follows by taking a positive exponent increment below the minimum
excess over the finitely many remaining curves, or arbitrary positive if none
remain. Fixed linear bounds eventually fail, and Bertrand's postulate at $x+k$
gives the stated intermediate prime once $y>2(x+k)$. These consequences do not
supply extra hypotheses.

### 2. Strict slope bounds and possible loss of strictness

With $r$ poles, a degree $M$ map has total ramification $M+r-2$ off them.
Counting distinct marked preimages of the first map gives $(k-1)m+1$ for a
polynomial as a lower bound, and $2(k-1)m$ for a Laurent polynomial. Losing one
in the first case and none in the second gives $(k-1)/\ell\le\rho$.

In Appendix A alone take $M,N$ as **total** degrees and use unit-spaced target
grids. Under exact matching equality in $(\ell-1)N+2-r\le|E|\le kM$ forces
simple first preimages and no unmarked critical points of the second map away
from poles. The quotient $H$ of the normalized differentials is regular off the
poles and has values $w_i/(qz_j)$ for second local degree $q$. The order of a
differential $df/P(f)$ at a pole of order $b$ is $(k-1)b-1$. Thus $H$ has pole
order $M-1$ with one pole or $M/2$ at each of two. Its normalized first and
second traces over $f$ have no finite poles. Their degree bounds are $(0,1)$ or
$(1,2)$ respectively. With two real poles the quadratic leading coefficient is
the mean of two positive squares. At every marked first level all trace samples
are real by the residue formula. The endpoint samples have modulus at most one,
so the second trace is at most one throughout, strictly below one in the
interior for two poles.

For a polynomial with one possible mismatch, failure of the desired
$(\ell-1)N<kM$ forces exactly $kM$ common points and one extra second point,
with equality of the two sides. The quotient has a zero there and degree $M$,
so the same convexity works with positive quadratic coefficient. This case
cannot be treated by silently counting an incomplete first fibre. Here every
first fibre on the grid is complete.

For unequal lengths, convexity of $s^{-1/2}$ on the positive second-moment
samples yields $N2^{\ell-1}\ge M2^{k-1}$. It is strict for two poles or an
omitted positive second contribution. But $2^{k-\ell}\ge k/(\ell-1)$, starting
at $k=\ell+1$ and doubling, contradicting the putative boundary. In the exact
single-pole case $N/M$ is already strictly smaller. For equal lengths the only
constant-quotient exception in the exact case has $M=N=1$, already excluded.

For triples, the four expressions in A §3 have minima at least $2,2,7,7$. For
the third, $q=1,\ldots,6$ gives $33,12,25/3,15/2,189/25,8$, and $q\ge7$ is
immediate. The fourth starts at $8,15/2$ and exceeds seven thereafter. For the
first two the $q=1$ values are $2,9/4$ and $q\ge2$ suffices directly. The
second difference of $2M_1-3M_2$ is nonpositive, strictly negative for a
positive quadratic coefficient in $M_2$. At most $M$ points satisfy $H=1$.
Summation gives $11M\le6N+2M$, strict for two poles or one omitted point, which
is inconsistent with the corresponding equality.

For the A §4 weights I tested each ordered pair of levels through $k=12$ and
all $q\le10$. Larger $q$ are covered by $11\min A\ge\max R$. The scaled slacks
in (2) are $0,0,6,4,4,3,2,5,2$. The two zero slacks need strictness elsewhere.
For one exact pole the $A$ term is strict, for two poles a positive interior
$B$ term is strict, and an omitted second point loses a positive $A$ term. The
bonus contributes at most $2MD$ because $H$ is nonconstant of degree at most
$M$ and its marked values are real.

I attacked the passage from $k=13$ to all larger $k$ by allowing the indicator
$W_a=qW_b$ to disappear. For $a>b$ the finite inequalities at $13$ still hold
**with the indicator deleted** for $1\le q\le5$, $a\le4$. When $b\le3$, ratios
with $a\le3$ only grow, and $B_4(W_4/W_b)^2=(5/4)(W_3/W_b)^2$ only grows. A
larger $a$ in the constant part cannot lower the ratio. For $b\ge4$ or $q\ge6$
the $A$ term alone covers $a>b$. The cases $b>a$ and $a=b$ follow from the
lists, retaining the bonus for equality at $q=1$. The sum is
$9/4+75/(4(k-1))-20(k-8)/(k-4)^2>2$ using $(k-4)^2>(k-8)(k-1)$. This proves the
strict upper bound $\rho<k/(\ell-1)$ after converting back to orders per pole.

### 3. Ties in the unequal-length interpolation argument

In Appendix D expand $V^w R(f,g,U/V)$ before locating poles. No zeros of $V$
introduce denominators. The residue ratio at a common point is $eW_i/(dZ_j)$.
Give deviations in $X,Y,T$ weights $e,d,1$. The Taylor conditions are precisely
the sufficient order $w-ex-dy$ for $R$, after the prefactor contributes
$ex+dy$. Multiplying $e,d$ by the same integer leaves the evaluation point
unchanged and weakens each test. Distinct reduced ratios at a fixed grid pair
are different, so their required root multiplicities add until the degree
forces the zero polynomial. Reflection changes a Taylor row by a sign depending
on its two parities and Taylor indices. A fixed centre with odd parity gives a
zero row. This proves the equation bound (5), including saturation at $w+1$.

The differential coefficient of a monomial has leading power $t^{-w-mD}$ at
infinity since $I=Ar-kx-a,\ J=B(w-r)-\ell y-b$. Each leading constant is
nonzero. At zero for Laurent coordinates, changing to $1/t$ contributes
$t^{-2w}$ and gives order $mD-w$. When all slacks are positive, in the
polynomial case there is at worst one finite pole of order $w-1$ and decay
faster than $t^{-w}$. In the Laurent case multiplication by $t^w$ gives an
everywhere regular function vanishing at infinity. Thus the constructed
coefficient vanishes in both cases.

The shift in $X$ multiplies the ratio by $(X-A)/(X+A+2)$, exactly the signed
consecutive binomial ratio. At nonterminal levels this is a unit and
contributes only deviations of weight at least one to $T$. At the last level
the leftover power is at least $h$, and $eh\ge w-ex-dy$. The reciprocal shift
in $Y$ works since $r\le w$ leaves at least $h$ after clearing its denominator.
Highest powers cancel against the subtractions in (7). The next coefficients
are $2(a-kr)+w(A+2)-hA$ and $2(b+\ell r)-(w+h)B$. Repeated shifts raise
exponents by at most $c=w+h-1$ apiece. At the maximal gain their products have
leading terms $2^{i+j}\alpha^i\beta^j$. If one factor vanishes the top
contribution is zero, which still gives the indicated linear equation. The
allowed $(i,j)$ form a lower set, so triangular elimination gives all moments
in that set. No originally larger slack can enter the selected top coefficient.

For fixed slack, $\alpha+\rho\beta=-kx+\rho(wB-\ell y)-D+(\rho-1)r$. The
distinct row values permit annihilating every smaller $r$ by a polynomial of
degree $r_0$, costing at most $\rho r_0$ in weighted degree. An extra $s-1$
powers of $\alpha$ separate $s$ terms in that row. Within a row the equal-slack
$a$ differences in a parity are multiples of $2p$ for $\rho=p/q$ reduced.
Across rows a collision of $\alpha$ implies $p\mid(r-r')$, since
$p(\beta-\beta')=(p-q)(r-r')$. Then $a-a'=k(r-r')$ rules it out for $0\le a<kp$
unless the terms coincide. Thus the two Vandermonde tests work under their
stated **strict** costs.

For (8), the largest $a$ in the top row is at least $2p(s-1)$. The strict cut
therefore pays $3(\rho r_0+s-1)$. Each positive-area open triangle has strictly
fewer units of area than the number of its lower-left lattice squares covering
it, because some square crosses the slanted edge. The mean intercept is
$(k-3+(\ell-12)\rho)/2$. Convexity of the squared positive part and
$(u+v)^2\ge4uv$ for $u=k,\ v=\rho(\ell-12)-3$ give the stated area bound. This
makes equality in (9) sufficient. For $p=2$ inequality (9) requires
$\ell\ge108$, and for $p\ge3$ the bound $q<p$ suffices there. For
$31\le\ell\le107$ I checked all 77 instances at $k=234,q=1$. The inequality
after substituting $p\ge(k-1)q/\ell$ is increasing in $k$ and persists for
larger $q$.

For smaller $\ell$, the two extreme rows of the slack at $a=b=0$ give bounds
$<k$ for $x=w-2$ and $<2k$ for $(w,x)=(5,2)$ using $B\rho<k,\ \ell\rho\ge k-1$.
Hence $a<kp$. For fixed second parity the two first parities together need at
most $kE$ equations. A layer selected with $a<\rho Z_n-x-cn$ pays the shift
cost of every tie because a tie has at most one term in each layer and its
largest index is at least its size minus one. Counting allowed nonnegative
integers gives at least the sum of the real cutoffs, even when a cutoff is
negative. Substituting $\rho=(k-1)/\theta$ gives (10). Positivity at $K$ forces
a positive coefficient of $k-1$ there and persists at larger $k$ for the same
$\theta$. In `bounds.py` I intersected the closed half-lines on which candidate
strict inequalities fail. Their intersection with $[(\ell-1)(K-1)/K,\ell]$ was
empty for each of the 28 tabulated lengths. I generated candidate lists from
cells cut by rational order changes with denominators at most $w$, since the
linear slopes differ by at most $w$. Each list is valid on its entire success
half-line regardless of ordering. This check does not rely on progress of an
endpoint walk.

## Remaining deductions and independent finite checks

### Equal-length cubic and higher differentials

For equal lengths write $\rho=p/q$ reduced and $h=p-q$. Then $q>(k-1)h$. For
the cubic, each logarithmic fraction has at most a simple pole at a mark. The
prefactor has order at least two there, so only two unramified branches can
leave a pole. Their residues reduce to the grid columns because $1/P'(X_i)$ is
a common constant times $(-1)^i\binom{k-1}i$. The common parameter factor
occurs three times. A mismatch costs at most two orders. With $s=\gcd(m,n)$ the
exponent of $t$ at infinity is $-sd-3$ using ordinary derivatives or $-sd$
using Euler derivatives, with order $sd$ at zero in the latter case. Positive
slack and a unique least term therefore contradict the pole count.

Set $A=k-1$. The slack is $(k-3-a-b)q+((2-r)A-1-b)h$. Substituting the largest
allowed $b$ on the outer edge gives positive slack in all four triangles of B
(2). Equal slack in one parity forces the vector in B (1) to be $2z(p,-q)$ by
coprimality. For $p\ge2A$ its first entry has magnitude at most $3A+k-3<2p$.
With $z=0$ the $a$ range forces identical triples. The count is
$2k^2-9k+11>k^2$ for $k\ge8$, and $18>16$ in even-even parity at seven.
Otherwise $h=1,\ k\le q\le2k-4$. For $k\ge17$ the row gaps zero and one cannot
collide since the first entry has magnitude below $2p$. Gap two forces $z=-1$
and $b\ge2(q-A)$ in the later row. This excludes ties with $b\le3$ when
$q\ge k+1$ and with $b\le1$ when $q=k$. In the latter case gap three forces
$z=-1$ and $a\ge k-5$, excluded by $a\le k-6$. The extra layer has slack
$k-3-b$. The counts are respectively $k^2+k-16$ and $k^2+2k-18$, both
sufficient. For the remaining 85 cases `bounds.py` counted 80 strict dimension
excesses. In each of the other five, integer elimination on the full grid,
performed with and without the specified column, gave the same ranks
$15,15,15,15,24$ using only strictly larger slack in the comparison set.

In B §5 the Wronskian changes with weight three because the two
second-derivative chain-rule terms cancel. Integrating the regular part after
removing the residue at a simple target root gives the asserted analytic unit
and an invertible coordinate. Extract a local root of the unit on the first
branch to write $u=z^p$. The formulas for the second branch give $T=O(z)$ and
$S=zT'-T=O(z^2)$, hence the Wronskian numerator is $rps\,zT'$. Instead of
computing inverse series, I stripped $P(f)P(g)$ of order $p+q$ and took
$f-\xi,g-\eta$ as formal variables of weights $p,q$. Substitution of invertible
series preserves the weighted filtration. With $D=(-2)^{k-1}(k-1)!$,
multiplication by $D^w$ clears residues and leaves the factor $D^e$ in each
term. I checked the ordinary binomial coefficients in these variables, $T,S$,
through every order below the required cutoff for all ordered marks and
$p+q<w$. All vanished. The endpoint inequalities and the sole pair
$(-\beta,\beta)$ held on the 916, 176 and 143 records, with the three indicated
leading tuples. Linearity makes the minimum strict inside. At infinity
$Z/(UV_1/t)$ tends to $(k-1)(m-n)\ne0$, so no leading term is lost. The
unmatched pole has order at most $w-1$ since $Z$ costs at most two. The
reciprocal variable at the Laurent pole gives order $Im+Ln-w$. Both
configurations contradict the decay at infinity.

### Invariant jets in C and D

The Taylor series of a primitive has $i$th coefficient $F_i/i$. Substituting
$z+\epsilon z^h$ to first order gives exactly $D_h F_i=i F_{i-h+1}$ for
$i\ge h$. Each flow changes its own coefficient first, so successive
elimination of nonlinear coefficients generates all changes tangent to identity
up to order $o$. Homogeneity then accounts for the linear scale. These are
pointwise identities away from singularities and extend meromorphically. The
log derivatives in C have residues $1,-2,1$ on the three levels. The simple
target residues in D are the signed binomial coefficients. In either case one
can absorb the regular part of the first primitive by exponentiating and
rescaling a source parameter. The remaining analytic derivative of order $i$ on
the second side has, after multiplication by $z^i$, order at least $i$.

I used exponent vectors and direct binomial expansion of each second jet as a
signed multiple of $q+T_i$, absorbing the derivative sign in $T_i$. This tests
all monomials independently even if actual jets satisfy further relations.
After grouping by Taylor powers on each side, every coefficient with
$pX+qY+\sum i\,h_i<w$ vanished, with $h_i$ the multiplicity of $T_i$. In C the
outer expansion uses $f^2-1$ and the centre uses powers of $f^2$ with the
separate factor $f^s$, and likewise for $g$. This handles both signs at the
outer levels. In D the Taylor variables are the two translated coordinates,
using the actual order of the prefactor at each centre. All required orders are
positive. At an unmatched mark the derivatives cost at most their total weight
and the prefactor saves at least one.

At infinity use $d/d\xi=t\,d/dt$. In C the leading log is
$-\lambda^{-2}t^{-2m}$. In D the leading first derivative in $\xi$ is
$(-2)^A A!m\lambda^{-A}t^{-Am}$. Each subsequent derivative brings a factor
$-Am$ before factorial normalization, with the corresponding $B,n$ on the other
side. These give the displayed exponent pairs and constants, including the
$(-1)^{u+v}$ in C. For every record I checked the affine comparisons at both
ends. At included endpoints I evaluated each tied pair separately, so
cancellation cannot depend on an accidental value of $\lambda/\mu$. At interior
slopes only the specified pair can tie by linearity.

`jets.py` checked homogeneity and every infinitesimal identity for 829
polynomials in C and 678 in D. It checked 4,267, 3,956 and 2,626 terms for the
three ranges in C. After exact division by external rational roots from the
constant end and removal of content, the leading polynomials have no affine or
infinite root modulo $7,19,19$ respectively. Reducing a coprime
numerator-denominator pair therefore excludes rational roots, even with
denominator divisible by the prime. The middle record also works at $5/4$ and
$4/3$. For D all 144 identities on 21 length pairs passed, with 18,240 terms,
75 singleton records and 103 included left ends. On the 69 open interiors a
homogeneous substitution $(L_n+H_n z)/(L_d+H_d z)$ yielded one-sign
coefficients in 62 cases. The other seven passed the finite-field root test.
The substitution covers the entire interior for $z>0$. The leading coefficient
thus survives at every required slope. As in the weight calculation above the
reciprocal change yields decay for $t^w J$ at zero in the Laurent case. The
polynomial case has at most one finite pole of order $w-1$. Neither allows the
nonzero leading term.

### Strongest attack — interval endpoints and ranks

I tried to manufacture a gap at $(k,\ell)=(6,4)$. The admissible lower end
$5/4$ is closed. The first two rank intervals are $(5/4,4/3)$ and
$(4/3,19/14)$, hence neither handles $4/3$. In particular the first selected
slack $-5+4\rho$ would be zero at the lower end. The small-identity data
independently cover each of $5/4,4/3,19/14$ by singletons with respective
slacks $4-3\rho,\ 27-20\rho,\ 11-8\rho$, giving $1/4,1/3,1/7$. I checked their
leading sums including every tie. A union sweep tracking open and closed right
ends, without midpoint sampling, found no gap on any of the 410 length pairs.
It requires coverage of the left end unless it equals one. The right end $k/B$
is always excluded.

For every rank interval I generated comparison columns by total degree. The
left inequality gives a finite bound since $L\ge1$. I required nonnegative
differences at both endpoints, positive sum and strictness at any included left
end. I recomputed the selected term, parity and slack. I used the nonnegative
half of each grid and ordinary divided derivatives in $T$. Removing common
nonzero factors leaves $\binom rs e^{r-s}d^{w-r}$ in place of the Euler row's
$\binom rs e^r d^{w-r}$. Saturated constraints used coefficient rows.
Independent elimination over $\mathbb F_{100003}$ gave full row rank for all
1,624 matrices, 355,341 rows in total and largest dimension 882 rows. An
integral minor invertible in that field is nonzero over $\mathbb Q$. Full row
rank of **strictly better** columns suffices. A modular dependence alone would
be insufficient.

For the remaining lengths, $q\ge2B$ gives a same-parity tie only when
$2q\mid J-J'$. The range with $0\le b<B$ has width $4B-1<2q$. Equality of $J$
fixes $r,b$ and then $a$. Exact endpoint counts exceeded the parity dimension
on 13,259 length pairs. For $q<2B$ I swept numerators first using $2\le p<2k$
and $(\ell-1)p/k<q\le\ell p/(k-1)$, also imposing $q<p$, coprimality and the
test (9). Binning by $J\bmod 2q$ is sufficient because all ties in a parity lie
in a single bin. Counting both possible $a$ parities after the layer cost
succeeded 564,107 times.

The remaining 2,428 slopes were tested by projection. Dividing by $W_i Z_j^2$
changes first parity to $u-A$ and leaves second parity $v$. I directly
orthogonalized the monomials over the field with masses $1$ and $Z_j^2$. I
checked nonzero norms, both triangular supports and all leading pivots. For
$r=1$ the projections start from ordinary monomials and only decrease degrees.
For $r=2$ the signed-binomial sums vanish below degree $A$ or $B$ and are
nonzero at those degrees by finite differences. Thus the new lowest indices are
$A-a,B-b$, and all other indices are at least those. The respective two regions
are closed under just these directions, so they are spanned even after imposing
the strict slack cutoff. The test constructs an actual positive-slack witness
by subtracting multiples of $2q$ from its row slack. Only the comparison basis
is truncated to grid degrees. Projecting strictly better $r=0,3$ columns gave
full rank on the complement in each case. The largest residual dimension was
267. This proves the required span without treating an equal-slack term as
better.

The elimination in `interpolation.cjs` uses no packages. The prime is checked
by trial division. Pivots and multipliers are reduced before multiplication, so
unreduced entries stay below $(1+\text{rows})100003^2<2^{53}$. Inner products
use fewer than 234 reduced products, and the recurrence for binomial
coefficients is modular. Counts and rational endpoint tests use small integers
and cross-products. The large jet coefficients are handled solely as
arbitrary-precision integers in Python. The source's signed 64-bit products are
also within range in the used matrices, including the norm sums bounded by
$233\cdot100003^3$. My calculations used neither the author's matrix library
nor a tolerance or a stored summary.

## Checklist verdicts

### Problem-specific checklist

| Item | Finding |
|---|---|
| Quantifiers and scope | Satisfied. Each ordered fixed pair is covered, including the lower coordinate zero, the least gap $k$, length three and both degree endpoints with the correct inclusions. |
| Circularity | Clear. Height, integral points, ramification and explicit differential identities precede the contradiction. No equal-support finiteness claim is an input. |
| Model and convention changes | Satisfied. Normalization, geometric sets, affine grid changes, and total versus per-pole degrees are accounted for. The arithmetic argument precedes the complex obstruction. |
| Finite and statistical overreach | Clear. The finite tests cover explicitly bounded cases and certificates for full intervals. No sampling inference is used. |
| Uniformity | Satisfied. Constants in the height step may depend on both lengths, and the finite bad set on the curve. The unbounded length ranges have symbolic inequalities. |
| Extremal conclusions | Satisfied. I checked strictness in the slope itself, including the zero-slack cases of A, excluded upper bound, included lower bound when greater than one and closed middle endpoints in C. No sharp constant or attained optimum is asserted. |
| Consequences and composition | Satisfied. The three differential cases exhaust $k=\ell=3$, $k=\ell\ge4$ and $k>\ell$. Each excludes an infinite component, leaving finitely many pairs. The prime and separation consequences use only their stated ordered assumptions. |
| Computation | Satisfied for the mathematical checks. Exact integer and rational tests, a proved prime and reduction bounds protect the rank arguments. The full candidate inequalities and certificate rows were tested. |
| Reproduction | Mathematical results reproduced from the frozen data by the accompanying independent code. The source's literal invocation and installation instructions were excluded from execution and remain untested. |
| Source and verdict fidelity | Satisfied in the commissioned scope. The theorem and source extracts support the indicated specializations. There was no verifier ruling in the subject. No claim is made about the linked repositories beyond the supplied copies. |

### Canonical failure modes

- **Almost all upgraded to all — clear.** Exceptional positive points are kept
  in the closed set until its curves have been excluded. Bounded exceptions are
  retained.
- **Induction presupposing termination — clear.** Jet truncation, degree
  elimination and finite enumerations have explicit bounds. The independent
  large-length test intersects finitely many half-lines.
- **Averages or probability as proof — clear.** The traces use exact
  multiplicities, positivity and interpolation. The stochastic fixed point
  follows by finite-dimensional compactness.
- **Circular equivalent statement — clear.** The source height theorem is a
  separate external input. The trace and degree obstructions are proved without
  invoking the target.
- **Dropped exceptional sets in density arguments — inapplicable.** There is no
  density argument. The actual algebraic exceptional locus is included.
- **Finite verification beyond coverage — clear.** Counts, monotonicity, open
  and closed intervals and the bound on remaining denominators provide the
  infinite-to-finite transfer.
- **Relaxed or averaged convergence replacing actual objects — clear.** Trace
  identities transfer through actual marked fibres to rational functions by the
  zero count. A sufficient set of Taylor tests yields actual regularity.

### Named patterns

- **Model-class transport instead of entailment — no classification claim.**
  The proved implication from integral pairs to actual grid configurations and
  then nonexistence suffices. A converse is unnecessary.
- **Uniformity from finite samples — clear.** The $a>b$ tail in A is controlled
  without its equality bonus, the large equal-length construction by a column
  count and the two unequal-length tails by (9)–(10).
- **Extremal claims in their own units — clear.** Slopes, left inclusion and
  strict slack comparisons use the original rational units. No numerical
  near-equality is relied on.
- **Consequence sentences — clear.** Finiteness of pairs is equivalent to the
  requested finiteness of second coordinates under the ordering. The analytic
  reductions do not imply the other order of lengths.
- **Hypotheses actually used — satisfied.** Reality is available where the
  leading squares require it, pole orders agree across conjugates, and the
  weight arguments use precisely the permitted number of unmatched points.
- **Composition inherits its premises — satisfied subject to the stated
  external reliance.** Theorem A supplies the otherwise conditional height
  step. Its correctness was not independently established here.
- **Reproducibility notes — limited.** The counts and mathematical coverage
  were independently reproduced. The assignment limited the source commands to
  static inspection. This is a limitation on software reproduction, separate
  from the mathematics.
- **Verifier quotations — inapplicable.** No standing or earlier disposition
  was supplied for comparison.
- **Verdict words — satisfied.** The verdict is given in full below.
- **Certified brackets — inapplicable.** There are no numerical enclosures,
  phases or iteration caps. A failed search for a root exclusion raises an
  error.
- **Failing inputs for harness legs — satisfied.** In `bounds.py` dropping the
  $(6,4,4/3)$ singleton leaves a gap, deleting a designated leading
  equal-length term fails uniqueness and increasing a boundary requirement past
  its bound fails a rational comparison. In `jets.py` an all-zero proposed
  leading sum fails the nonzero test, and a surviving coefficient of negative
  order fails the local test. In `interpolation.cjs` changing the first
  selected $I$ breaks the monomial identity, duplicate proportional rows fail
  the included singular-matrix test, and a missed slope or rank fails a
  coverage assertion. Failed assertions exit nonzero.
- **Cached gates — clear.** The independent checks rebuild every matrix,
  projected basis, identity and coverage test they use. The input certificates
  are tested as witnesses. Their discovery process is unnecessary.

No correlated observations were treated as statistical evidence. These checks
concern the given argument and data exclusively.

## Verdict and limits

**refutation-failed** for the written proof of the ordered-block claim, relying
on the identified external height theorem and standard arithmetic and geometric
results. I found no unproved essential deduction within that scope and no
counterexample. Theorem A was checked at statement level only. This review does
not certify its proof, the source programs' literal execution, a formalization
or the shorter-first version. A distinct grader must assess this report and its
independence.
