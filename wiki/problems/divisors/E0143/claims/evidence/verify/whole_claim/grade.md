---
name: problems/divisors/E0143/claims/evidence/verify/whole_claim/grade
title: "Grade of the independent mathematical review of Problem 143"
desc: |
  PASS on 22 December 2026 for both parts of the review, with the maximality
  qualification on Proposition 7.14 in the second proof.
created: 2026-12-22T04:42:27Z
updated: 2026-12-22T04:42:27Z
---

# Grade of the independent mathematical review of Problem 143

***

**A — PASS.** The verdict **refutation-failed** is warranted for the rational
counterexample, including periodic selection and the common nested
construction.

**B — PASS.** The verdict **refutation-failed** is warranted for Theorem 1
and its application with the explicit derivations in `report.md`. The printed
proof has false intermediate assertions. In particular the page 38 product
bound with the printed right scale is **refuted-as-stated**. This grade
accepts the corrected argument for the theorem. It does not certify the
literal displays or an unrestricted deduction of Proposition 7.14 from Lemma
11.1. The latter distinction and its resolution are given below.

## Record, independence and contract

Graded on 2026-12-22 at 04:34:36 UTC by a fresh GPT-6 mathematical grader.

I graded the sibling `report.md` of 2026-12-22 UTC against `subject.md` and
`verification.md` in this packet. The freeze was 2026-12-22 at 04:21:45 UTC.
The subjects are:

- `wiki/problems/divisors/E0143/_index.md` lines 25–42, both displayed
  questions.
- `wiki/problems/divisors/E0143/claims/2026_10_02_apicella.md` lines 33–61
  and the 2 October 2026 manuscript `paper/erdos143-candidate.pdf` at the
  version pinned in the extraction, Definition 1.1, Theorems 1.2 and 2.1,
  §§1–7 and the order of choices in §§8.1–2.
- `wiki/problems/divisors/E0143/claims/2025_02_13_koukoulopoulos_lamzouri_lichtman.md` lines
  32–50 and *Erdős's integer dilation approximation problem and GCD graphs*,
  arXiv 2502.09539v1, Theorem 1 on p. 2 and proof through §11,
  under `library/divisors/koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem/`.

The reviewer records a fresh, isolated GPT-6 assignment, no authorship or
prior construction or use, the allowed and actual reading, and no excluded
exposure or communications. I find no contrary indication in the packet. The
attacks, including counterexamples to intermediate statements, demonstrate a
genuine attempt to refute. I am a separate fresh GPT-6 grader with no part in
authorship, review or prior development of either argument. I read only the
grading assignment and the packet, including the supplied extracts `ap.pdf`,
`kll.pdf` and the relevant source interfaces in `primes.pdf`, `km.pdf`,
`kmy.pdf`. I had no private mathematical context or outside communication.
This independence judgment relies on the supplied record and the content of
the review. It makes no claim about unseen process records.

Both parts supply independent restatements, the ten applicable checklist
headings with explicit findings, three groups of weakest steps, attempted
refutations, premise boundaries and scoped verdicts. The checklist addresses
universal versus exceptional assertions, termination and circularity, actual
objects, finite evidence, dependence of constants, extrema, consequences and
source fidelity. Neither part relies on an executable check, certified
numerical enclosure, statistical extrapolation, earlier ruling or rerun
claim. The finite counts and witnesses are mathematical. There are no native
ledger premises and neither source theorem depends on the other. No batch
order or disjoint computational reproduction is needed. The conclusions can
be composed only after checking each theorem.

## A. Checks of the selection and construction

I checked the classical interfaces against the supplied preliminary edition
of *The Distribution of Prime Numbers*, Theorem 4.6, (10.5), (11.1)–(11.2)
and Theorem 11.1. The products are used only at real $1+t>1$. Absolute
convergence follows by comparison with $\zeta(1+t)$. Orthogonality on the
unit group uses the conjugate at the selected residue. The trivial modulus
causes no exception. Complete periods of a nonprincipal character sum to
zero, so summation by parts bounds its tail after $N$ by $2L/N$ uniformly for
$1\le s\le2$. This suffices without nonvanishing at 1 or a proof of the full
analytic continuation.

1. For $|z|\le1/2$, the loss in replacing $(1-u)+u|1-z|^2$ by $|1-uz|^2$ is
   $u(1-u)|z|^2$, at most the former quantity times $|z|^2$. Weighted AM–GM
   gives the required power of $|1-z|$. The inverse quadratic losses multiply
   to less than 2 by telescoping over integers. On the principal side
   $(1+x)^u\le1+ux\le(1-ux)^{-1}$ supplies the opposite inequality with loss
   $2^u$. Hence the principal integrand before subtracting 1 is at least
   $(\varphi(L)/(4Lt))^u$ near 0. The bounds $O(t^{-u})$ near 0 and
   $O(2^{-t})$ for the tail after 1 justify integration for $u<1$. The extra
   factor $t$ at $u=1$ gives the finite log-squared error sum. Integration
   followed by multiplication by $1-u$ gives lower limit $\varphi(L)/(4L)$
   for the principal integral. All other normalized integrals vanish.
2. Division by $\varphi(L)$ gives $1/(4L)$ for a unit class. For $g=(b,L)$,
   the class $b/g\bmod L/g$ is a unit class even at $b=0$ with modulus 1. The
   map $m\mapsto gm$ costs the factor $u^{\Omega(g)}/g$ and an additive
   bounded log-squared error before normalization. This recovers $1/(4L)$
   without assuming $(g,m)=1$. The sum over a fixed filter exceeds $1/6$ in
   normalized lower limit. A finite initial segment of levels contributes
   zero in that limit. If every later level had weight at most $1/6$, its
   normalized geometric average could not exceed $1/6$. The resulting
   arbitrarily high levels allow both the minimum label and a finite
   truncation of weight strictly above $1/6$. Proper division strictly
   changes $\Omega$.
3. With all stored $N$'s avoiding all private primes, a common multiple
   $D\ge48$ can retain that avoidance. For $D=tN,\ a=HN/q$, the difference
   has magnitude $(a/H)|kH-tq\ell|$. Since $tq$ is a unit modulo $H$,
   avoidance of $H\mid\ell$ gives a gap greater than 4 for every multiplier.
   On the current grid the residue test with $p=HG$ excludes at most
   $2\lfloor(p-1)/D\rfloor+1$ classes modulo $p$ for the entire block.
   Lifting to a common period and charging each private prime once leaves
   density greater than $99/100-3s/D\ge37/50$. No independence of the moduli
   is used.
4. The new private prime exceeds all past $N$'s and fits the positive
   remaining budget. It precedes the fixed filter and label selection. The
   auxiliary prime follows selection, so one can simultaneously impose
   $q\ge2U^{13}$ and $U/q<1/B_a$ for every old denominator. This ordering
   preserves the avoidance invariant both ways. The half-open test puts
   $ka-m$ either at most $-1$ or at least $1+1/B_a$. The positive shift
   cannot spoil either bound. Ordering handles reversed pairs, and
   primitivity handles both orders within a block. Also $m/q\le m^{-12}/2$
   and $cD\le n$ gives $w(cDn)\ge w(n)/(4D)$. The gain exceeds $1/(24D)$ per
   block, giving at least $1/576$ per round. Disjoint finite blocks escape
   bounded intervals, and every pair belongs to a finite prefix satisfying
   all multipliers. This verifies all clauses for one countably infinite
   rational set, with weight at least $R/576$ on its $R$-th prefix.

## B. Checks of the analytic and overlap estimates

I checked [20] Theorems 1.10 and 14.2, Exercise 14.5(a)–(b), Axioms 1–2 and
Theorem 18.11(a) against the cited preliminary edition. I checked the integer
graph comparisons against [21], arXiv 1907.04593v3, §§6, 10–11, and [22],
arXiv 2404.14628v2, §8, §11, §§13–14 and the Case 2 inequalities of §15.
These checks concern statements and relevant proof steps. The report
independently supplies the needed estimates. In particular the extra Euler
factors in [21] and [22] cannot simply be omitted from conclusions proved for
those qualities.

- The dyadic binomial bound gives $\sum_{p\le t}\log p\ll t$. In the
  factorial identity the floor errors sum to $O(t)$ over prime powers and the
  main higher powers cost $O(t)$ by convergence of $\sum_p\log p/(p(p-1))$.
  Partial summation gives the stated Mertens error $O(1/\log t)$. For
  $0\le f\le\tau_k$, the harmonic upper bound follows by summable prime-power
  errors. For the lower estimate, the square-free product restricted to
  $p\le x^{1/(4k)}$ loses at most $1/4+O_k(1/\log x)$ of its mass above $x$
  by the weighted mean of $\log n/\log x$. The omitted prime interval costs a
  bounded factor. The ordinary sum follows from the split of $\log x$ in the
  report, since the sum of $j f(p^j)\log p$ over $p^j\le t$ is $O_k(t)$.
  These bounds hold uniformly in the chosen function.
- In §4, square-free complementary divisors form an antichain. The
  permutation count gives the central binomial bound, including dimension
  zero. Both multiplicative majorants are bounded by $\tau_{2k^2}$ by
  comparing prime-power factors. Partial summation on $[z/y,zy]$ gives the
  factor $\log y/\log z$ for $y\le\sqrt z$, and for larger $y$ the full
  harmonic estimate suffices. With $L=\sum_{p\le y}f(p)/p$, the
  smaller-dimension term is absorbed since $(2/e)^L\sqrt{1+L}$ is bounded.
  The final Mertens identity on p. 23 needs $O(1)$ in the exponent. For
  $Q\le y^C$, excluded primes above $y$ have bounded reciprocal mass, and
  those dividing $Q$ in total have mass at most $\log\log\log y+O_C(1)$ for
  large $y$. This gives both the totient factor and the remaining square-root
  saving. It proves the needed version of (1.7) independently of Theorem 1.
- For irrational ratios the torus frequencies are nonzero except at the
  constant character. Approximation of interval indicators yields the product
  measure, and finite divisor inversion is exact on the disjoint interval
  families. At $(\alpha,\beta,T)=(\sqrt5,2,2)$ the true overlap has length
  $5/2-\sqrt5>0$ while the truncated sum is empty. Radius $1/2$ and an
  endpoint error $O(1/T)$ are needed in (2.15). The indicator proof gives
  (2.16) directly. The analogous endpoint problem in (2.12) cannot change a
  limiting estimate.
- For reduced $s/t=\alpha/\beta$ the bracket is $R=s/\alpha=t/\beta$. A
  diagonal forces $t\mid m$ and $t>\alpha$ by roughness and nonintegrality.
  Other distances are at least $1/R$. With $ut-vs=1$, writing $n=ks+uj$ gives
  $m=kt+vj$ on positive overlaps, since $|j|<R<s/2$. The interval for $k$ has
  length $T/(\alpha\beta R)$. The diagonal divided by the marginal product
  costs $O(\log(2\beta)/R)$ when possible.
- Off the diagonal the determinant forces two distinct roots below or at
  $\beta$ except where the roots coincide or one form is constant. The latter
  cases have one forbidden root after excluding $(j,Q_1Q_2)>1$. Parity
  requires $2\mid jQ_1$. Above $\beta$ only the second form matters, giving
  zero roots for $p\mid t$ and one otherwise. The local counts satisfy the
  sieve hypotheses, and finite-period counting already gives the limit for
  each fixed pair. At $(s,t,\beta,j)=(12,11,2,3)$, only 2 is sifted, with one
  allowed residue. The factor 2 at prime 3 in the last line of (3.10) is
  spurious. The product restricted to $2<p\le\beta$ gives exactly the
  report's $2CS/R$ times its two correction products.
- The exact triangular sum follows by summing to $\lfloor t\rfloor$. For
  $t<1$ an empty sum differs from the main term $t$ by at most 1. Möbius
  inversion therefore works at every rescaled cutoff. For (3.2), primes
  through $R$ cancel up to summable quadratic losses. For (3.1), the divisor
  expansion leaves the parity factor $1/2$ in either case and the local main
  factor $1+1/(p(p-2))$. The harmonic error is $O(2^{\omega(Q)}\log(2R))$
  before pulling out the product. Its inverse factors are at most $3/2$ apart
  from 3. For $p>y\ge100$, $p/(p-2)<\log 3$, giving the multiplier
  $3^{L(\alpha/\beta;y)}$. The bounds $\omega(Q)\le\omega(st;y)$ and
  $\omega(Q)\le\beta/2+0.4\log(R\beta)+O(1)$ give both errors, since
  $0.4\log3<1/2$ and $\sqrt3<2$. With $R\ge\alpha^2$ use
  $\omega(st)!\le st\le R^3$. With $R\ge10^\beta$ use $(2/\sqrt{10})^\beta$.
  These give the needed large-bracket estimate. For $L(\alpha/\beta;R)>1$ the
  last bad dyadic $z$ has $R<2z$, and Mertens up to $2z$ gives Lemma 2.12(b).

## B. Checks of graph restrictions and iteration

For $t>1$ use $m_t=\mu(E)^t/(\mu(V)\mu(W))^{t-1}$ on nonempty graphs. In a
maximizing graph the fraction of edges in a rectangle of relative masses
$a,b$ is at most $(ab)^{1-1/t}$. Taking a complement gives the minimum degree
fraction $(1-1/t)\delta$. Restricting to the neighbors of a fixed right
vertex retains that fraction of the left mass and that much density. Dropping
isolated right vertices gives the required $m_{t-1}$ bound for $t>2$ and
retains all edges to the chosen vertex. This directly repairs the unsupported
inference from containment on p. 27.

Taking a global 4-weight maximum, the least vertex $\gamma$ gives rational
rescalings of heights at most $x^3$ and $x^6$ by one and two edges
respectively. At a fixed reduced denominator, proper divisibility would give
a forbidden integral ratio. Dividing by $\gamma$ multiplies the bracket by
$\gamma$ and 3-weight by $\gamma^2$, so the factors cancel in the estimate
with parameters $(x^6,\gamma y,z)$. Taking fourth roots and using
$\lambda(B)\ll\log x$ gives the stronger $\sqrt y e^{-z}(\log x)^2$,
sufficient for $y\ge1$.

I checked the following steps with the quality in KLL Definition 7.5, with no
extra factors.

1. At an unassigned prime, exact restriction to signed valuations $i,j$ has
   quality ratio $D=e_{ij}^t(\alpha_i\beta_j)^{1-t}p^{|i-j|}$. The positive
   and negative parts control the two gcds separately. In the far-row
   estimate the sum of the two-sided geometric weights is below 60, so excess
   mass yields the claimed cell with denominator 300. Inserting
   $\beta_j\le C_2/p$ leaves exponent $-1-\tau/2-\tau^2/4$ on $p$ outside the
   distance factor. Since $d\ge .99r+1.01$, that factor pays this loss and
   leaves at least $p^{.88r}/2^{1.01/9}$. Then
   $C_4^{.88}>2^{1.01/9}300^{2.01}C_2^{1.01}M$. The transpose is identical.
   The p. 41 footnote reverses the vacuous range.
2. With $a=(t-1)/t$ and $b=\max_i\alpha_i\beta_i$, the diagonal cell
   thresholds sum to at most $b^{\tau/(2t)}$. The off-diagonal thresholds sum
   to at most $(\tau/25)(1-b)$, so concavity gives total at most 1. For an
   off-diagonal cell satisfying its threshold, put $S=T_i+T_j$ as in the
   report. Then $S\ge\alpha_i\beta_j$, and
   $S^2/(\alpha_i\beta_j)\ge4(1-\max(\alpha_j,\beta_i))^2$. The cell bound
   forces $S\le S^2/(\alpha_i\beta_j)\le C_2/(10p)$ if $p>C_2,\ D<M$, or at
   most $10^{-3}$ if $D<1/C_3$. These inequalities give both common
   heavy-class alternatives. They use no sign restriction or residual
   witness.
3. After maximizing at fixed data an unassigned prime may cease to be
   residual. The preceding bounds still apply. For the small-prime step the
   common class has mass at least $0.9$ and $1-C_2/p$ unless an exact cell
   already suffices. Degree and tail bounds leave at least $0.9/2-1/4=1/5$ of
   the edges among at most $10\log C_4$ cells. The best gives quality at
   least $q/C_5$. Iteration costs at most $C_7$. The large-prime alternative
   gains $M$ for unequal exponents and at least 1 otherwise. Residual primes
   only disappear. Maximizing before testing the stopping criterion covers
   the case of zero iterations.
4. For sharp primes $p>C_6$ the mass outside both centers is at most
   $(C_2/p)^{1+\tau/t}\le p^{-1-\tau/4}/2$. The two far tails supply the
   other half. The integral bound needed after (10.7) is
   $(1+4/\tau)C_6^{-\tau/4}<.01$, which suffices despite the printed
   exponent. Each neighboring cell has mass fraction at most
   $(MC_2^{1+\tau})^{1/t}/p$. Four cells relative to retained mass give at
   most $C_8/(20p)$. Markov and a union bound lose at most a further $1/20$,
   with zero-threshold coordinates identically zero. This retains more than
   half the quality at fixed data. A surviving residual witness excludes
   center zero and fixes the sign.
5. In Lemma 11.1 normalize both masses in Case 1b. For a sharp prime and
   different centers the two five-cell patterns intersect in two off-diagonal
   cells, one of mass fraction at least $1/4$, giving $D\ge p/4^t$. At equal
   negative center $k$, grouping exponents $k-1,k$ leaves numerator exponents
   zero and fixes the denominator gcd at exponent $-k$. This holds also for
   $k=-1$. If the omitted vertex masses are $A/p,B/p$, the other two exact
   cells need thresholds at most $A^a/p,B^a/p$ before the common factor
   $(1-u)^{1/t}$, $u=p^{-1-\tau/4}$. The grouped threshold is at most
   $\exp(-(a(A+B)+2/t)/p)$ before that factor. Since $x^a\le ax+1/t$, the
   linear terms cancel. The quadratic remainder is at most $2C_2^2/p^2<u/3$,
   and $(1-u)^{1/t}\le1-u/t$ makes the total strictly below 1. Thus an
   admissible choice exists with precisely the stated loss. A subsequent
   maximum preserves the data.

**Qualification on Proposition 7.14.** On p. 33 this proposition permits a
nonmaximal input. Lemma 11.1 on p. 44 requires a maximal input. The report's
sentence that the lemma proves 7.14 needs this qualification. All uses in §8
have maximal input, starting at $G_2$ and continuing after each step. No
missing case enters Theorem 1. For the broader proposition there is a short
additional argument. Fix a negative residual prime $p$ of the original graph
and maximize at fixed data. If $p$ remains residual, apply 11.1. If it
disappears, the original negative center must have been $-1$, since a center
at most $-2$ forces a common denominator factor on every edge. Only
$(-1,0),(0,-1)$ survive. One has at least half the edge mass, so assign $p$
exactly there, with gain at least $p/2^t>1$, and maximize again. The
resulting subgraph adds $p$, has the required sign and exactness, and leaves
a strict subset of the old negative residual primes. This extra argument is
the grader's. Proposition 7.15 is unused.

## B. Checks of §8 and the counterexamples

Write $l=d^-D^-$, $r_*=e^-E^-$, $j=j^+j^-J^-$ as in the report. The quality
multiplier is $d^+e^+lr_*/j^2$. The only nonsummable loss in the denominator
iteration occurs at equal negative new exponents, hence at divisors of $J^-$.
At each unassigned residual prime at most one endpoint shifts away from the
positive center. Consequently the numerator gcd is $j^+N/(A^-B^-)$, the
denominator gcd is $j^-J^-$, and $N\mid ab$ for the reduced numerators. The
latter gives $N\le x^2$. In particular

$$
 (q'A^-)(r'B^-)\asymp yjN/(lr_*).
$$

The common-neighbor restriction fixes the first factor within an absolute
factor of $X$ and the second within an absolute factor of $Y$. It gives
$E_4\subseteq E_3$, reversing the inclusion in one line on p. 38.

The two witnesses work. With $30\mid r$, the pair $30,(r+1)/r$ has bracket
$r$, numerator gcd 1 and denominator gcd 1. The reduced ratio retains $2,3,5$
with reciprocal sum $31/30$. At $x=r+1,\ y=r/2,\ z=1$ the singleton has
trivial data and $X=1,\ Y=r$. Every representation on the right has
denominator divisible by $r$, so the printed sum is zero for large $r$
despite positive edge weight. On reversal with the extra isolated vertices at
$x=2r$, fixed-denominator numerators lie within a factor less than 2. The
stated box has $\gg r^2$ coprime pairs, since the relative union bound over
common divisors is at most $\sum_{d\ge2}d^{-2}+O((\log r)/r)<1$ for large
$r$. The wrong scale includes these pairs even after maximization removes the
isolates, since the printed membership test uses the original set. Their
contribution is $\gg r$ against $O(\log r)$. The correction to $Y$ follows
from (8.15).

For $z>C_6$ old assigned ratio primes cost at most $U/z$ by exactness, new
assignments cost $O(1/z)$ by the retained bound from 7.13, and the remaining
primes divide the shifts or the four free factors. Exponentiation therefore
gives the report's $e^{4z}$ inequality with $e^{4U}$ on the right. The case
$z\le C_6$ costs an absolute constant. Convexity gives
$\sum_p(h(p)-1)/p\ll z\sum_{n>z}n^{-2}\ll1$. Combining the quality
inequalities with the two separate vertex weights leaves the required
estimate

$$
 \mu(E_4)\ll y^2\frac{j^2}{d^+e^+lr_*}\frac{S_1 S_2}{XY}.
$$

It follows by multiplying the two factors $lX/(d^+N),r_*Y/(e^+N)$ and
substituting the product relation above. Each tuple determines one vertex on
the relevant side.

The first resolution of the primitivity issue suffices. Keep actual reduced
tuples at fixed $A^\pm,q'$. Their free numerators are primitive, since the
reduced denominator and the multiplier of $a'$ are fixed. They avoid
$K=(NA^+/A^-)J^-\le x^2$. Corollary 4.2 with $h\le\tau_{55}$ therefore gives
the stated saving. For the enlarged sum the example $\{3/2,3\}$ shows the
need to justify reduction. I also checked the alternative repair. After
cancellation of the fixed fraction to $C_0/D_0$, fixing $d=(a',D_0)$ makes
the reduced numerator $C_0m$ with $m=a'/d$ and fixed denominator $D_0/d$.
Then $m$ is primitive in that class and avoids $KD_0/d$. This modulus is
$O(x^6)$ since $q'\ll X\le xN$, so a fixed exponent in the corollary
suffices. At $p^b\Vert D_0,\ p\nmid K$ the sum of the positive-power
coefficients is
$h(p)((1-1/p)\sum_{i=1}^{b-1}p^{-i}+p^{-b})=h(p)/p$.
Adding $1-1/p$ gives the claimed bounded correction product. Primes of $K$
give just $\varphi(K)/K$ collectively. This proof works on either side.

Finally put $P(n)=\varphi(n)/n,\ D_*=NA^+/A^-$. In the range
$q'>Z=\exp\sqrt{\log\log x}$ the actual upper cutoff reaches $Z$. Summing
coprime $q'$ recovers a second $P(D_*)$ at cost $O(\sqrt{\log\log x})$, by
the prime product from $Z$ through $\log x$ and the bounded inverse product
above $\log x$ for $D_*\le x$. Since $N/(A^-A^+)\mid D_*$, the relaxed Euler
factor at $p^b\Vert N$ is
$(1-1/p)^2+2h(p)P(p^{b-1})^2/p=1+2(h(p)-1)/p+O(p^{-2})$.
Its product is bounded. For $q'\le Z$, $P(D_*)\le P(N)/P(A^-)$. Summing
$h(A^-)/P(A^-)$ costs $O(X/q')$ by the ordinary divisor bound. The remaining
harmonic and divisor sums cost $O(\log Z)$ and $O(1/P(N))$. Bounded $x\ge3$
only changes absolute constants. Thus both ranges pay at most the square-root
factor saved in the primitive estimate. The two sides give $X\log x\,P(J^-)$
and $Y\log x\,P(J^-)$ up to constants. This cancels the denominator loss and
proves the uniform $q(G)\ll(y\log x)^2e^{-4z}$ required for Proposition 6.2.

## B. Quantifiers, coverage and application

Failure at a fixed tolerance gives spacing already at multiplier 1. Removing
points below 2 costs bounded mass, and scaling by the reciprocal of a
tolerance at most 1 preserves a positive limsup. Thus there is no reliance on
local finiteness from a weak reading of discreteness alone. A fixed $4c$
below that limsup leaves at least $2c\log x$ on $[x^c,x]$ along arbitrarily
large integer cutoffs. For finitely many earlier representatives and bounded
denominators the primitive estimate costs $o(\log x)$. Only after fixing
those inventories is the next block chosen. A cross-block rational ratio has
reduced denominator at least $q/r$ in the notation of §2.5, giving bracket
greater than $10^\beta$.

For $J$ fixed blocks the limiting marginal mass $K\asymp_c J$ follows by
spacing and the lower reciprocal mass. The two sums for $E_1$ follow by
comparison with the tails of $1/(u^2\log u)$. Internality bounds $E_2$ by the
sum of squared block masses. For $E_3$, the last bad dyadic is included and
the bracket dyadic index is between 0 and that index. Applying Proposition
2.15 to the full block cancels $(\log x_j)^2$ against the two marginal
factors. The remaining series is bounded by
$\sum_{i\ge0}(i+1)2^{i+1}e^{-2^i}<\infty$. Thus each error is $O_c(J)$.
Doubling unordered pairs and adding the diagonal gives a second moment at
most $K^2+O_c(J)$ in the limit. Cauchy–Schwarz gives lower coverage tending
to 1 as $J$ grows. Choose $J$ first with slack and then take $T$ sufficiently
large for that finite family. The untouched unit intervals are disjoint from
the selected multiple intervals. Endpoint clipping costs $O(1)$, so the
counting function is $o(T)$. Partial summation contradicts the assumed
positive limsup.

At tolerance 1 the native hypothesis forbids the theorem's strict conclusion.
Nonnegativity therefore gives zero normalized limit, and the strict-cutoff
sum is bounded by the inclusive sum. This proves the second assertion and
applies to A's same rational set. I find no remaining unsupported deduction
needed for either displayed answer.

## Limits

The two PASS grades apply to this mathematical review and its specified
subject. They confer no native claim tier, clean-gate result or certification
of an ordinary-clone evidence location. The exact reading copies and source
versions are those identified in the packet. I did not inspect a live
repository, excluded manuscript pages, formalizations, full proofs of the
external literature or any other review. The complete manuscript's page count
is outside the cut. The grades give no rate, further density claim or
approval of later revisions. Any account of B should keep the printed errors,
the report's corrections and the scope of the maximality argument explicit.
