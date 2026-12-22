---
name: problems/additive_bases/E0336/claims/evidence/verify/whole_claim/report
title: "Problem 336 — independent review of the written proof"
desc: |
  Independent review of the compact group argument and its application.
created: 2026-12-22T06:05:09Z
updated: 2026-12-22T06:05:09Z
---

# Problem 336 — independent review of the written proof

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6), in a fresh isolated
context, with no role in constructing the argument or prior work using it.
I tried to refute the whole claim. The freeze was 2026-12-22 at 05:31:34 UTC.
I examined the frozen proof on 2026-12-22 at 05:35:05 UTC.

**Subject.** I read the following frozen material.

- `wiki/problems/additive_bases/E0336/_index.md`, Statement, lines 24–33.
- `wiki/problems/additive_bases/E0336/claims/2026_07_15_snyder.md`, Claim,
  lines 31–40.
- The entire proposed snapshot
  `wiki/problems/additive_bases/E0336/claims/evidence/assets/whole_claim/derivation.md`,
  lines 1–369. Section line numbers refer to this proof. Its opening
  fixes repetitions, variable order at most $r$ and least fixed exact order.
  I checked both existence of the maximum for every $r\ge2$ and its
  asymptotic ratio to $r^2$.

The allowed and actual reading set was the frozen statement extraction
(`subject.md`, including its standard analysis inputs), the proof copy
(`derivation.md`) and the supplied contract (`verification.md`).
I used the copies as supplied throughout, with no change of subject or
observed revision. The path for the proof identifies the proposed location
of those bytes. I did not inspect a repository checkout or verify filing.
I received no excluded mathematical communication, advocacy, earlier
verdict or author working context and made no outside search. I did not
open the links. No code, archived proof, formal check or outside data enter
the review. The independent deductions and tests are in this report.

## Restatement

For each integer $r\ge2$, take all $A\subseteq\mathbb N$ for which every
integer above some threshold belongs to $\bigcup_{j=0}^r jA$. Repetitions
are allowed and $0A=\{0\}$. Keep the sets for which some $kA$ contains
all sufficiently large integers and assign each the **least** such positive
$k$. The resulting set of orders has a largest member $h(r)$, realized by
some $A$, and $h(r)/r^2$ tends to $1/3$ along the integers.

The minimum matters. If any successful length counted as the exact order,
all positive integers as a basis would give arbitrarily large orders for
fixed $r$. The claim uses the minimum and does not require the minimum
variable order to equal $r$. The argument also works if zero is an allowed
natural number. The eventual thresholds can depend on the basis.

## Strongest attack — a character that loses a factor of two

I tested the step from a narrow character to exact coverage against finite
cyclic examples where the character forgets half the group. A bound using
$1/W+O(r)$ directly would fail, and a measure argument ignoring atoms at
the two ends of a strip could count a class twice.

Take large odd $u$, $r=3u$, $M=(u+1)(3u+1)$ and $d=3u+2$.
In $K=\mathbb Z/M\mathbb Z$ take $D=\{0,1\}$ and $a=d^{-1}$.
The inverse exists as checked below. Multiplication by $d$ takes $a+D$
to $\{1,3u+3\}$, giving the required variable cover by the residue
calculation below. But $mD$ first fills $K$ at $m=M-1$.

For $n=\lfloor r^2/20\rfloor$, $4n+1<M$, and at every candidate $j$
the measure gain is $1/M\le 2/n$. The character $\chi(k)=2k/M\bmod1$
really can be selected. On $S=\{0,\ldots,j\}$ the phases, rotated about
their midpoint, have arguments of magnitude at most $2\pi j/M<\pi/3$.
Thus the Fourier magnitude is at least $\sigma/2>\sigma^{3/2}$ since
$\sigma=(j+1)/M<1/6$ for large $u$. Yet $W=2/M$ gives $1/W=M/2$.
The shortfall grows quadratically in $r$.

In the actual proof $T=\{0,e\}$ with $e=(2/M,1)$ and $L=\mathbb Ze$.
One must take $M$ steps to return to zero in $K$, so $\ell=2$ and
$w=1/M$. The quotient $J$ is a point. All $r+1$ points of $rT$ have the
same image, and the first lower bound in (3) is exactly
$2((r+1)/M)/((r+1)2/M)=1$. Thus both the kernel factor and the full
multiplicity occur. The proof retains both and the attack fails.

## Weakest steps

### 1. Growth in disconnected groups (34–81)

An obstruction is a generating element of measure zero outside a large
subgroup. For example, in $\mathbb T\times\mathbb Z/3\mathbb Z$ take
$B=(\mathbb T\times\{0\})\cup\{(0,1)\}$. Passing throughout to equality
modulo null sets could lose the generator.

Suppose $C=A+B$ is proper and $|C|<|A|+b/2$. If $|A|=0$, one translate
of $B$ already contradicts this. In the pair replacement any new first
summand $v+t$ combines with a second summand $u-t$ to give $v+u$ in the
old sum. The increase of the first measure equals the decrease of the
second, namely $|V|-|(V+t)\cap U|$. Nonempty second sets bound the first
measure by $|C|$. Hence every retained second set has measure at least
$|A|+b-|C|>b/2$. The nested limits $U,V$ satisfy $U+V\subset C$
pointwise and $|U|=|A|+b-v$, $v=|V|$.

For fixed $t$ the error in the overlap is bounded by
$|U\setminus A_i|+|B_i\setminus V|$, tending to zero. An interior limit
would keep that translation admissible with positive gain bounded away
from zero, impossible for the half-supremum choices. For each $t$,
$1_U(t+y)$ is therefore constant for almost every $y\in V$. Integrating
the absolute difference for two such variables over $t,y,z$ gives zero.
Fix $y\in V$ with $z-y$ in the $L^1$ stabilizer $H$ for almost all
$z\in V$. Translation continuity makes $H$ closed and $|H|\ge v>0$
makes its index finite by disjointness of cosets. Thus it is open.
Averaging over $H$ gives a coset-constant function equal almost everywhere
to $1_U$, so $U$ agrees in measure with a nonempty union $P$ of cosets.

Closedness of $C$ upgrades $U+y\subset C$ to $P+y\subset C$ since
nonempty open patches have positive measure. If $P+z\subset P+y$ for
all $z\in B$, these finite unions of cosets coincide by equal size.
Then $-y$ and every $z-y$ stabilize $P$, hence so does the dense subgroup
generated by $B$, contradicting $P+y\subset C\ne K$. This uses the
**original** $B$, including any exceptional generator. An outside coset
of $P+z$ consequently contributes to $C$ at least
$|H|-|U\setminus A|=|H|-(b-v)$ through $A+z$. Adding $|P|$ gives
$|C|\ge |A|+|H|>|A|+b/2$. Repeated proper sums starting at $\{0\}$
would exceed measure one after $\lceil2/b\rceil+1$ steps. This proves
actual filling for use both on $K$ and on the later quotient.

### 2. Kernel, quotient volume and signs of lifts (178–238)

I checked the projection argument without presuming a closed subgroup
projects onto a closed set. The open local projection at the outset is
$E\to K$, using real branches of $\chi$. Each $x$ near zero is in
$rD-rD$ by $|rD|>0$ and $L^1$ continuity. Subtract the corresponding
lifts in $rT$. Their real difference has modulus at most $rW<1/2$ and
is the unique lift on the central branch there. This puts an open
neighborhood of the identity of $E$ in $L$. Thus $L$ is open, and its
image is an open and therefore closed subgroup containing $D$, hence $K$.
If the kernel were zero the projection would be an open bijection and
$L$ compact, whereas multiples of $e$ have unbounded first coordinate.
The kernel is therefore $\ell\mathbb Z\times\{0\}$ with $\ell\ge1$.
The local definitions $t/\ell\bmod1$ agree, yielding a continuous
character $\psi$ with $\ell\psi=\chi$. The endpoints $0,w=W/\ell$
belong to $\psi(D)$, so the arc lemma applies even when $\psi(K)$ is
finite.

Let $q:L\to J$ be reduction by $\mathbb Ze$. This subgroup is closed
since $W>0$. A compatible metric on $J$ is obtained from a translation
invariant product metric (sum of real and torus distances) by minimizing
over translates by $ie$. The real coordinate makes the minimum attained
and balls are images of balls. The image of the compact closed strip
$0\le t\le W$ in $L$ is all of $J$.

For the counting measure over fibres integrated against Haar on $K$,
write $\nu$ for the result and $F_h$ for $0\le t<h$ in $L$. Counts
are Borel by partition into countably many local projection charts,
and bounded on strips of bounded width by the fibre spacing $\ell$.
Translation permutes the fibres over a translation of $K$, preserving
$\nu$. Each fibre meets $F_\ell$ once. With $p=\lfloor N\ell/W\rfloor$,
disjoint translates of $F_W$ by multiples of $e$ give
$$
p\nu(F_W)\le \nu(F_{N\ell})=N\le (p+1)\nu(F_W).
$$
Thus $\nu(F_W)=W/\ell$, valid also for atoms. Translating $F_W$ in $L$
and reducing the pieces back by multiples of $e$ partitions $F_W$ again.
The pushforward of its normalized restriction is translation invariant,
hence Haar on $J$.

For $B=q(rT)$, inclusion of $rT$ in
$\bigcup_{i=0}^r(ie+(F_W\cap q^{-1}B))$ gives
$$
|rD|=\nu(rT)\le (r+1)(W/\ell)|B|_J .
$$
Here $rW<1$ gives injectivity and the term $i=r$ includes the endpoint.
As $W\le C/r^2$ with absolute $C$ below, $|B|_J\ge 1/(4C)$.
It contains zero and generates densely because $T\subset rT$ and
$\overline{\langle T\rangle}=L$. We may take $c=\lceil8C\rceil+1$
in (1), padding with zero. With $s=cr$, $q(sT)=J$.

Filling $J$ alone could require negative multiples of $e$. To rule this
out, for each $x\in K$ first take the unique lift with
$t\in[sW,sW+\ell)$. Its class has a representative in $sT$ with
$t'\in[0,sW]$. The difference is $ie$ with
$0\le i=(t-t')/W<s+1/w$. These are allowed summands, and padding at
zero gives the common length $2s+\lceil1/w\rceil$. The extra
term uses the adjusted ratio $\ell/W$ controlled by (2).

### 3. Exact inclusion from a weak limit (240–311)

I tried to produce holes in the asserted open patch by exploiting the
lack of pointwise convergence and the possibility of a nonergodic orbit
measure. Even for positive odd integers $S$, a positive mean alone would
miss a parity obstruction. On the two limiting alternating configurations,
$g$ is $1/2$ on the one supported on odd positions and zero on the
other. The phase $-1$ contributes $1/4$ at the positive point and cannot
be discarded under the stated tail test.

In general the bilateral orbit closure is compact metrizable by diagonal
subsequence extraction and the shift is invertible. Along a density
subsequence with limit $\delta>0$, pass to a weak probability limit.
The two endpoints of the shifted orbit average give an error at most
$2\|h\|_\infty/N$ for each continuous $h$. This gives invariance,
$\int f=\delta$ and unitary $V$. Thus $\int g_N\to\delta^2$.

Only countably many orthogonal $f_\lambda$ are nonzero by their summed
squared norms. Pass to a common subsequence for their coefficients. For
any finite selection $F$ of these eigenvalues the normalized squared
error in approximating $1_S(s)$ by $\sum_F c_\lambda\lambda^s$ tends to
$\delta-2\sum_F|c_\lambda|^2+\sum_F|c_\lambda|^2$ by the geometric sum
formula. This gives $\sum|c_\lambda|^2\le\delta$ without a uniform
separation assumption on the frequencies.

For the orthogonal remainder $u$ and any test $v$, let $\rho$ be the
matrix spectral measure. Every singleton has zero total variation since
its spectral projection sends $u$ to zero. The mean squared coefficient is
$$
\iint \frac1N\sum_{s=1}^N(z'/z)^s\,d\rho(z)\,d\overline{\rho}(z').
$$
The product of variation measures gives the diagonal zero mass by
Fubini. Elsewhere the integrand tends to zero and has modulus at most
one. Cauchy–Schwarz now makes the weighted mean coefficient vanish even
for the bounded weights $1_S(s)$, regardless of correlation. In the eigenpart the squared
norm of any tail is bounded by the corresponding sum of
$\|f_\lambda\|_2^2$ uniformly in $N$. This proves weak convergence to
$g=\sum c_\lambda f_\lambda$. Testing against indicators gives $g\ge0$
almost everywhere and $\int g=\delta^2$. Moreover
$\sum |c_\lambda|\|f_\lambda\|_1\le\sqrt\delta\|f\|_2$, so the series
agrees almost everywhere with the norm limit and converges absolutely
there.

For each integer $n$ define the Borel event
$E_n=\bigcap_{s\in S}\{x:x(n-s)=0\}$. The minus sign comes from
$V^{-s}f$. The integral of $1_{E_n}V^ng_N$ is zero for every $N$,
hence also that of $1_{E_n}V^ng$. By positivity, $g(T^nx)$ vanishes
almost everywhere on $E_n$. Intersect the conull sets for these tests,
the series identities and the eigenfunction identities under all integer
shifts. There are countably many. Choose $x$ there with $g(x)>0$.
Then $g(T^nx)$ has the same absolutely summable coefficients
$c_\lambda f_\lambda(x)$ for all $n$, multiplied by $\lambda^n$.
Choose a finite set of phases with absolute tail less than $g(x)/4$.
Let $\phi(n)$ be the tuple of their $n$th powers. Its image is dense
in its closure $K$, a compact subgroup of a finite-dimensional torus.
There is an open neighborhood $U$ of the identity in $K$ where the
finite sum changes by less than $g(x)/4$ from its value at the identity.
The two tails cost less than $g(x)/2$ together. Thus every
$n\in\phi^{-1}(U)$ satisfies $g(T^nx)>0$ and $x\notin E_n$,
giving $n=s+p$ with $s\in S$ and $p\in P=\{j:x(j)=1\}$.
The cylinder requiring ones at any finite list of these $p$ meets the
original orbit. Its shift moves the whole list into $S$ at once.
This proves both required properties of the **same** $P$.

## Remaining deductions and composition

### The sharp area constant and arcs (83–132)

I tested the possibility of a staircase with several cuts or a tie on
$x+y$. Each lattice coset has a finite nonempty intersection with the
covering triangle, and candidates in the quadrant outside it have larger
sum. Lexicographic minimization of $(x+y,x)$ gives exactly one point per
coset. The rejected region in the quadrant is the union over positive
lattice vectors of the places where subtraction stays in the quadrant.
This makes the selected set measurable and downward closed. Partitioning
by translates of a half-open fundamental parallelogram and moving pieces
back tiles it once, giving area equal to covolume.

Far enough along either axis a point must be rejected. A horizontal
witness $(a,-u)$ has $0\le u\le a$, so bounding $a$ by that point's
coordinate leaves finitely many candidates by discreteness. The vertical
witness $(-v,b)$ has $0\le v<b$. Thus least positive cutoffs exist.
In their open interior two incomparable positive vectors have a mixed
difference with both absolute coordinates strictly below the cutoffs.
One orientation comes earlier under subtraction, even for equal sums
when the positive first coordinate breaks the tie. This contradicts a
cutoff. Hence at most one corner is lost.

In the rectangle case $ab\le (a+b)^2/4\le H^2/4$ by approaching the
upper corner. If the least positive interior vector is $(p,q)$,
approaching $(a,q)$ and $(p,b)$ from below gives $a+q,b+p\le H$.
With $z=p+q$ the remaining area is at most
$$
aq+bp-pq\le Hz-\tfrac34z^2-\tfrac14(p-q)^2
=H^2/3-\tfrac34(z-2H/3)^2-\tfrac14(p-q)^2 .
$$

An infinite closed circle subgroup has arbitrarily small positive steps
by taking differences and hence is the circle. In a finite one the least
positive step divides one and is at most $w$ since $0<w<1$ is attained.
Right extension by $w$ therefore covers every gap, including the wrap.
The linear map $(x,y)\mapsto(t,\alpha t+wy)$, $t=x+y$, has determinant
$w$ and inverse image lattice of covolume $1/w$ over $\mathbb Z^2$.
Writing $f=t\bmod1$ in $[0,1)$, subtract $\alpha(f+1)$ from the second
output modulo one before using the extended arcs. The result gives $k$
and $y'\in[0,k+1]$ with the same two outputs modulo one for
$(f+1+k-y',y')$. Both coordinates are nonnegative even at the extended
right end, and their sum is less than $r+2$. This proves (2) with the
claimed additive loss.

### Producing a narrow character uniformly (134–176)

The $r+1$ translates of the nested powers force $|rD|\ge1/(r+1)$.
The compact set $rD$ contains $D$ and zero, so (1) already gives
$m\le r(2r+3)$ at any $r$. In the large-$r$ branch $4nD=K$ costs
at most $r^2/5$. Otherwise $2nD$ and a translate of its negative are
disjoint for a missing target. This gives $|2nD|\le1/2$. There are at
least $n/2$ increments in the indicated range with total at most one.
For the resulting $j$, each full block of $r$ up to $j$ ends in a
proper sum and gains at least $1/(2(r+1))$. For instance for $r\ge100$,
$j\ge r^2/40-1$ implies $\lfloor j/r\rfloor\ge r/80$. Thus
$\sigma\ge1/320$ and $|S+S|\le1/2$.

The torus characters restricted to the closed subgroup separate points,
are closed under products and conjugation, and include the constant.
Distinct ones are orthogonal by translating their ratio. Their span is
dense in $L^2$ by the stated density results. Fubini gives the Fourier
coefficients of $1_S*1_S$ as squares. Its integral $\sigma^2$ on a set
of measure at most $1/2$ forces squared norm at least $2\sigma^4$.
Removing the constant leaves fourth powers summing to at least
$\sigma^4$, while the remaining squares sum to $\sigma-\sigma^2$.
If all magnitudes were at most $\sigma^{3/2}$ this would give strictly
less than $\sigma^4$. A single nontrivial character thus works.

For **every** $d\in D$ both translates lie in the enlarged sumset, so
the symmetric difference costs at most twice the selected increment.
Taking the Fourier difference and using
$|1-e^{2\pi it}|\ge4\operatorname{dist}(t,\mathbb Z)$ gives distances
at most $1/(n\sigma^{3/2})$. Since $n\ge r^2/40$ for large $r$,
one may take $C=80\cdot320^{3/2}$ in $W\le C/r^2$, independent of
torus dimension, group or basis. In particular $rW<1/2$ for all
sufficiently large $r$. Compactness supplies actual endpoints, and
$W=0$ would make $\chi$ zero on a dense generating set. Subtraction of a left endpoint
element $d_0$ leaves zero in $D-d_0$, preserves all differences and
replaces each exact sum by a translate. Adding $d_0$ to $a$ preserves
the variable cover. Thus the lifting argument above returns full
coverage at the same length for the original compact set.

### From compact coverage to a maximum (313–344)

Finite exact order is used to subtract two consecutive large integers
as sums of equal length. This puts $1$ in the group generated by
$D-D$ for $D=A-a$, $a=\min A$. The hypothesis cannot simply be dropped.
Positive odd integers have variable order at most two and a parity
obstruction at every fixed length. For the admitted bases $0\in D$
and every sufficiently large $n$ has $n-ka\in S=rD$ for some
$0\le k\le r$. Thus every sufficiently far interval of $ra+1$ integers
meets $S$, giving lower density at least $1/(ra+1)$ by disjoint blocks,
including when $a=0$.

Apply the patch result. The closure $D'$ of $\phi(D)$ generates densely
since the differences generate $\mathbb Z$. For an increasing subsequence
$b_i$ with convergent images, $b_{2i}-b_i\to\infty$ with images tending
to zero. Adding any fixed integer proves every positive tail dense.
The finite union of compact translated powers therefore covers $K$.
Once $mD'=K$, approximation of each summand gives density of $\phi(mD)$.
Each $x-U$ meets this dense image, hence the translates of $U$ cover
and admit a finite subcover.

A dense image alone could leave infinitely many integer holes. For each
$n$ in a single interval of size $ra+1$, however, the subcover gives
$n=d+s+p$ by the exact patch inclusion. A common shift of the chosen
$p$ places this entire interval, shifted, in $(m+2r)D$. Fix that
interval $I_0$. For all sufficiently large $N$, $N-I_0$ meets $S$.
Thus $N\in(m+3r)D$, and translation by $(m+3r)a$ gives eventual
coverage for $A$. This only bounds the minimum exact order from above.
The possibly huge shift, interval size and threshold do not enter the
length. Each finite order is at most $r(2r+3)+3r$, including at $r=2$.
Order one occurs for all positive integers as a basis. A nonempty
bounded set of positive integers contains its maximum.

### Lower construction and the ratio (346–369)

For integer $u\ge1$, $x=3u+3$, $g=(u+1)(3u+1)=ux+u+1$.
Residue zero uses $2u+1\le3u$ terms, important because one term must
absorb multiples of $g$. For $0<n<g$, division by $x$ gives $q\le u$
and $q=u$ implies $t\le u$. If $q+t>3u$, then $q\le u-1$ and
$2u+2\le t\le3u+2$. Adding $g$ and carrying one $x$ gives
$q+u+1\le2u$ copies of $x$ and $t-2u-2\in[0,u]$ ones. This includes
$u=1$ and the zero remainder. Otherwise the ordinary quotient and
remainder suffice.

For the basis of all positive integers congruent to $1$ or $x$ modulo
$g$, the residues at exactly $k$ terms are precisely $k+j(3u+2)$,
$0\le j\le k$. The step is $-1$ modulo $u+1$ and $1$ modulo $3u+1$,
hence coprime to their product even when the factors share a divisor.
Below $g-1$ at least one residue, hence arbitrarily large integers, is
missed. At $g-1$ every residue occurs. In both positive-length covers,
beyond the largest chosen representative one can add any necessary
nonnegative multiple of $g$ to a term. This realizes exact order
$g-1=3u^2+4u$.

For $r=3u+b$ with $b\in\{0,1,2\}$ and $r$ sufficiently large, the
bounds in the requested units are
$$
\frac13+\frac{(4-2b)u-b^2/3}{r^2}
\le \frac{h(r)}{r^2}
\le \frac{(r+2)^2}{3r^2}+\frac{2c+3}{r}+\frac1{r^2}.
$$
The upper bound includes the ceiling and also dominates the $4n$ branch.
Both sides tend to $1/3$, including the potentially weaker lower bound
when $b=2$. This proves the limit through all integer orders.

## Premises and reading depth

I traced the proof and its consequence back to the supplied definitions,
elementary mathematics, ordinary analysis and the following explicit
inputs. No native claim row is consumed, so there is no pending or stale
dependency to resolve, no live standing needed and no batch order.
The problem statement identifies the target. Neither it nor the
description of the source supplies a theorem used in the proof.

The version and locator for all three groups of allowed facts are the
2026-12-22 05:31:34 UTC extraction, **Standard analysis inputs**, lines
51–64. For each I checked the supplied statement and application at
statement depth. Their proofs were assumed as authorized.

- **Lines 51–54.** Compact metrizable groups have unique translation
  invariant regular Borel probability positive on nonempty open sets,
  and translations are continuous in $L^1$. This gives the stabilizer,
  the closed-set upgrade, the overlap neighborhood and identification of
  the quotient measure. The groups in (1) are assumed compact metrizable
  abelian, the torus subgroups are closed, and the argument above checks
  these conditions for $J$. The measure on noncompact $L$ is constructed
  directly. Sequential compactness of probabilities on compact metric
  spaces for continuous-function tests applies to the orbit closure $X$.
- **Lines 55–59.** A conjugation-closed point-separating complex algebra
  containing constants is uniformly dense on a compact Hausdorff space.
  Continuous functions are dense in $L^2$ for finite regular measures on
  compact metric spaces. Parseval for an orthonormal basis applies to the
  restricted character system after duplicate removal as proved above,
  for both the indicator and its bounded convolution.
- **Lines 60–64.** The unitary spectral theorem on complex Hilbert space
  gives the projection measure on the circle, all integer powers by
  integration, finite complex matrix measures and singleton projections
  onto eigenspaces. The invariant probability and invertible shift give
  the required unitary on complex $L^2(\mu)$. Negative powers, removal
  of all singleton components and the remaining double integral were
  checked in step 3.

I used ordinary integration results including Fubini, dominated
convergence, monotone measure limits and Cauchy–Schwarz. No external
additive theorem, endpoint classification or prior lower bound is needed.
The report, forum, archive, historical credits and literature mentioned
in lines 16–28 were outside the mathematical remit and unread. I give
no judgment on their contents or attribution.

## Checklist

### Whole-claim checks

| Item | Verdict and reason |
| --- | --- |
| Quantifiers and scope | Satisfied. The exact length is eventual for each basis. The maximum exists for each integer $r\ge2$ and both limit bounds hold for all sufficiently large $r$. |
| Circularity | Satisfied. Finiteness for an individual admissible basis only establishes generation. The uniform bound and existence of a maximum are derived separately. |
| Model and convention changes | Satisfied. The dense orbit gives a closed compact cover. Exact inclusion and a common finite translation return to the integers. The least fixed length and at-most variable convention are preserved. |
| Finite and statistical overreach | Absent. Residues are covered algebraically for every $u$. Orbit averages use exact measure identities, with no independent sample premise. |
| Uniformity | Satisfied. The displayed $C,c$ are absolute. Dependence on $A$ in the density, patch and threshold does not affect the bound. The spectral exchanges use finite truncations, norm control and domination. |
| Extremal conclusions | Satisfied. An attained maximum follows from nonempty bounded integer values. The ratio inequalities include every residue class of $r$ modulo three and both limiting directions. |
| Consequences and composition | Satisfied. Growth gives both finite bounds, the arc estimate controls the adjusted width, the quotient gives a common nonnegative length, and the return costs $3r$. The lower example proves minimality by missing residues. This answers the stated limit question. |
| Computation | Inapplicable. There is no executable certificate, numerical search or bounded approximation. The arithmetic is symbolic above. |
| Reproduction | Inapplicable. No run, coverage assertion, generated input or cached result supports any step. |
| Source and verdict fidelity | Satisfied within scope. The mathematical claim agrees with the supplied statement under the explicit order convention. Only the supplied analysis inputs are assumed. No earlier verdict is used. Provenance claims are outside scope. |

### Individual failure modes and named patterns

- **Almost all upgraded to all.** Absent. A single chosen point meets
  all countably many shifted tests. The final interval argument works for
  each integer past the threshold.
- **Induction presupposing termination.** Absent. The pair sequence may
  be infinite. Measure limits suffice, and proper iterated sums have a
  separate finite step bound.
- **Probabilistic or averaging heuristics.** Absent. Telescoping,
  geometric averages, positivity tests and orthogonality give identities
  or inequalities without a randomness assumption.
- **Circular equivalent statement.** Absent. Neither a sharp filling
  bound nor any equivalent basis estimate is imported.
- **Exceptional sets dropped.** Absent. The proof keeps actual elements
  of $B$ at the growth step and removes only a countable union of null
  sets at the spectral step.
- **Finite verification overreach.** Absent. The cyclic and parity tests
  probe possible failures. General arguments prove the bounds.
- **Relaxed or averaged convergence substituted for actual objects.**
  Absent. Weak convergence is used on fixed events before choosing the
  point, and cylinder membership supplies genuine translates.
- **Model-class transport instead of entailment.** No classification
  of axiom extensions is involved. The applicable transport check is
  satisfied by the two directional arguments in the integer section.
- **Uniformity over an infinite family from finitely many instances.**
  Absent. The constants use only the inequalities in $r$, regardless of
  subgroup sizes, dimension, spectral gaps or density.
- **Extremal claims in their own units.** Satisfied by the exact
  two-sided bound on $h(r)/r^2$ and the attainment argument.
- **Consequence sentences.** Satisfied. A successful exact length gives
  an upper bound on the minimum. Missing residues separately give a lower
  bound. Together they yield the stated answer under the given convention.
- **Carry hypotheses actually used.** Satisfied. Dense generation,
  positivity, zero for padding, the occupied endpoints and finite
  translate property are proved or given at each use. No uniform bound
  on the number of phases or the threshold is needed.
- **Composition inherits unproved premises.** No unsupported link found.
  Each input above is authorized or derived, including the quotient
  normalization, the adjusted character and the common shift.
- **Reproducibility notes.** Inapplicable. The subject makes no rerun
  claim for this proof.
- **Verifier quotations.** Inapplicable. No earlier ruling enters the
  subject, and standing text was excluded.
- **Verdict words spelled in full.** Satisfied below.
- **Certified brackets and cap exhaustion.** Inapplicable. No numerical
  enclosure or capped routine enters.
- **Harness legs with no failing input.** Inapplicable. There is no
  computational harness.
- **Cache-only gate.** Inapplicable. No computational gate is relied on.

## Verdict and grading

**refutation-failed** for the complete frozen written argument under
the stated conventions and analysis inputs. I found no counterexample
or unsupported essential deduction. This concerns only the mathematical
claim in the identified extraction and the proposed proof, with no
finding on external proofs, code, publication history or formal
verification. Independent grading is separate.
