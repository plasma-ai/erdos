---
name: problems/primes/E1212/claims/evidence/verify/whole_claim/report
title: "Problem 1212 — independent review of the written proof"
desc: |
  Review for Problem 1212. The assessment covers Theorem 1.1 and its
  application to the question.
created: 2026-12-22T05:06:36Z
updated: 2026-12-22T05:06:36Z
---

# Problem 1212 — independent review of the written proof

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6), in a fresh context
separate from authorship, construction and grading. I had no part in producing
the argument or applying it before this review. The charge was to refute the
full claim, including the assertion about directions and the implication for
the stated problem.

**Subject.** Frozen 2026-12-22 04:56:46 UTC. Examined 2026-12-22 at
05:01:12 UTC. I checked the Statement and Formulation in
`wiki/problems/primes/E1212/_index.md` and the Claim in
`wiki/problems/primes/E1212/claims/2026_09_06_li.md` against Theorem 1.1 of
*Infinite paths in the composite-restricted visible lattice*, 6 September 2026,
and its proof through §7. The proof source is
[the specified edition of `paper/erdos1212_algebraic_corridors.tex`](https://github.com/crabsatellite/erdos-1212-visible-lattice-path/blob/400001f0847afe36a26c588d34445210dbdc116e/paper/erdos1212_algebraic_corridors.tex),
lines 1–21, 23–28, 47–58, 68–75, 97–519 and the mathematical references.
The scope is an infinite simple path of safe nearest neighbours with a
specified limit of $x_t/y_t$ for almost every
direction in the given interval, and hence existence without the direction
constraint. The independent derivations and witnesses are below. This is a
written proof with no computational inputs, code or rerun requirement.

**Reading boundary.** I read the allowed frozen extracts in `subject.md`,
the whole supplied `li.tex.txt` and the contract in `verification.md`. These
were the only review materials available to me and remained unchanged during
my examination. My source citations identify that edition as given in the
extract. I did not retrieve another copy. I saw no research plans, advocacy,
standing, other verdicts or substantive communications about the proof.
There was no outside search, live repository inspection or code execution
for the mathematics. No primary paper behind the §2 estimates was supplied.
I distinguish the statements read from the underlying sources below.

## Restatement

For a set of real numbers $\alpha$ of full Lebesgue measure in
$(4/3,5/3)$, each $\alpha$ admits its own sequence $(x_t,y_t)_{t\ge0}$
of pairwise distinct integer pairs. At every index both coordinates exceed
one, their greatest common divisor is one and at least one coordinate is
composite. Adjacent terms differ by $1$ in absolute value in exactly one
coordinate and agree in the other. The whole sequence satisfies
$x_t/y_t\to\alpha$. In particular there exists a path in the problem's graph
escaping every bounded region under the stated restrictions. There is no
specified start, universal direction, monotonicity or bound on run lengths.

## Checklist

1. **Quantifiers and scope — survives.** The only discarded directions lie in
   a null limsup. No upgrade from almost all to all occurs. The eventual
   starting scale can depend on $\alpha$. All vertices of the resulting ray
   satisfy the graph conditions and convergence holds along all its indices.
2. **Circularity — survives.** Neither a ray nor an equivalent extension
   condition is assumed. There is no induction presupposing termination.
   The finite crossing argument gives paths of unbounded reach before the
   branch argument.
3. **Model and convention changes — survives.** Bad diagonal steps occur only
   in the obstruction. All used graph edges are axial unit steps. Congruences
   imply an actual zero on the crossing. The limit concerns actual vertices,
   with no relaxed or averaged substitute. Model-class classification is
   inapplicable. The entailment of the problem's statement is checked below.
4. **Finite and statistical overreach — survives.** Neither finite testing nor
   a heuristic frequency argument is used. Block averaging is a deterministic
   count. Countable subadditivity needs no independence across directions,
   roots or scales. Exceptional sets are retained.
5. **Uniformity — survives.** The prime and integer-count estimates used
   below are uniform in interval location, selected rows and paths. The
   arbitrary-prime hypothesis in §2 matters. A finite count at *each* scale
   covers its entire polynomial family. The summable bound is independent of
   the chosen crossing. No uniformity is inferred from finite samples.
6. **Extremal conclusions — inapplicable.** No optimal range, rate, infimum,
   supremum or sharp constant is claimed. The asserted limiting ratio is
   checked directly in its own coordinates.
7. **Consequences and composition — survives for the theorem.** The needed
   bounds on the inventory of prime divisors, degree, height and bridge
   width are verified below. Both crossing orientations, the ray, the
   existence consequence and the additional component corollary follow.
   Two literal qualifications to §3 are recorded with witnesses below.
   Neither supplies a false premise to a subsequent inference.
8. **Computation — inapplicable.** There is no numerical enclosure, capped
   iteration, phase window, executable certificate or test harness. The
   certified-bracket and failing-input checks therefore have no object.
9. **Reproduction — inapplicable.** There are no rerun instructions, coverage
   counts, cached success records or computational gates in the proof.
10. **Source and verdict fidelity — survives within the supplied scope.**
    The Claim matches §1, including the measure qualifier. The problem's
    extra questions are excluded. The §2 literature statements are used as
    supplied, with the limits below. No verifier quotation was in the blind
    subject. The verdict is written in full.

## Weakest steps

### 1. Uniform supply of rough rows and safe columns (§§3–4)

Write $\ell=\log N$, $L=\log\ell$, $u=1000L$, $z=N^{1/u}$,
$d=\lceil4u\rceil$, $r=d(d+3)/2$. Consider a length-$T$ interval in
$[N/2,4N]$, $T\ge N^{9/10}$. Put $P=\prod_{p\le z}p$ and
$V=\prod_{p\le z}(1-1/p)$. For a **positive** $h$ coprime to $P$,
consider multiples of $h$ having no prime factor in $P$.

I tested whether the errors could exceed the main term in the shortest
interval. On a multiple having $b>0$ prohibited prime divisors, the
alternating count through order $m$ is $(-1)^m\binom{b-1}{m}$, by Pascal's
identity. For $b=0$ it is one. Thus odd $m=100L+O(1)$ and even $m+1$
bracket the indicator. The corresponding main coefficients bracket $V$ by
the same argument averaged over residues modulo $P$. Their difference is
bounded by

$$
\frac{(\sum_{p\le z}1/p)^{m+1}}{(m+1)!}
\le (2eL/(m+1))^{m+1}\le\ell^{-200},
$$

since $100\log(50/e)>200$. There are at most $(m+2)z^{m+1}$ divisors in
either truncation. Counting multiples of each $ha$ introduces error at most
one, regardless of the location or the size of $ha$.

Take $h=q$ and $h=qq'$ for distinct primes in $(z,2z]$. An integer
meeting $b$ of these prime events contributes $b-\binom b2\le1$ for
$b\ge1$ and zero for $b=0$. With $S=\sum_{z<q\le2z}1/q$, the resulting
lower bound is

$$
TV(S-S^2/2)-T\ell^{-200}(S+S^2/2)-4(m+2)z^{m+3}.
$$

The final error is $N^{1/10+o(1)}$. Dividing by $T/(\log z)^2$ makes
both errors tend to zero uniformly. The first term in those units tends
to $e^{-\gamma}\log 2>1/100$. Every integer counted is at least $N/2>2z$
and has a proper prime divisor $q$, so is composite.

Discarding fewer than $B=\lceil10^4\ell^2\rceil$ sites costs
$o(T/(\log z)^2)$. There are at most $T/B$ full blocks, so one supplies
at least $B/(200(\log z)^2)\ge50u^2>r$ eligible rows eventually.
Two different such rows sharing a prime would have a nonzero difference
less than $B<z$ divisible by a prime greater than $z$.

For the *entire* selected block, even the unselected rows, the union of
prime divisors has size $k\le B\log(4N)/\log 2=O(\ell^3)$. A prime $q$
outside this union can be taken among the first $k+1$, hence
$q=O((k+1)\log(k+2))$. On either strict side of $x$, an interval of
length $D=\lceil\ell^{11}\rceil$ scaled by $1/q$ contains at least
$\lfloor D/q\rfloor-1$ consecutive integers. The required gap times
$q$ is $O(\ell^9(\log\ell)^5)=o(D)$ by the stated uniform bound.
Consequently each side supplies $v=qa$ with $a$ avoiding every block
prime. Even at $x=N/2$, $a\ge(N/2-D)/q>1$. Thus $v$ is composite and
coprime to every row in the block. The columns need not be inside the
original rectangle.

**Two wording issues in §3.** In the count for “an integer $h$”, the
display with $T/h$ requires $h>0$. For $h=-1$ the asserted upper bound
is eventually negative while the count is nonnegative. The actual
substitutions are all positive. Also “exceeds $N/2$” should allow equality
for general $N$. For a large prime $q$ choose real $M$ with
$z(M)=2q/3$, possible by eventual continuous increase to infinity.
Choose a prime $p\in[M/(2q),M/q]$ by the prime number theorem and let
$N=2pq$. Then $N\in[M,2M]$ and $z(N)/z(M)\to1$ since the change in
$\log z$ on that interval is $O(1/\log\log M)$. Hence $z(N)<q<2z(N)$
and $p>z(N)$. In $[N/2,N]_{\mathbb Z}$ the left endpoint $pq$ is
counted. The needed strict comparison is with $2z$, which still holds.

### 2. Confinement, interpolation and the size comparison (§§4–5)

I tried to bypass a support at a corner or by repeated departures from the
band. Orient a bad star crossing upwards. Between the last visit to the
bottom row of the band preceding its first visit to the top, and that top
visit, the path cannot leave the closed band. A downward exit requires
a new bottom visit and an upward exit an earlier top visit. Take the
initial site of this segment as $(x_0,y_0)$. Even a diagonal step cannot
skip a whole integer column. Supports on either side of $x_0$ trap the
segment, and a support outside the rectangle causes no problem since a
path inside cannot pass beyond it.

Each selected row occurs on this segment. At its chosen site badness must
come from a nontrivial gcd, since the row is composite and both coordinates
exceed one. Select a common prime $q_i>z$ there. Pairwise coprimality of the
rows gives distinct primes. The offsets from $(x_0,y_0)$ have both absolute
values bounded by $R=2D+B$.

There are $r+1$ monomials of total degree at most $d$. Rank deficiency
could annul *all* maximal minors of the full $r$-row matrix. Instead take
a row basis of size $t$, select $t$ independent columns on it and append
one unused column. Alternating deletion minors give a kernel vector by
expanding a determinant with a repeated row. The entry deleting the extra
column is nonzero. Extending by zeros annihilates every original row by
linear dependence. Each determinant has at most $t!$ terms of absolute value
at most $R^{dt}$. This gives an integral nonzero $H$ vanishing at the offsets,
with height at most $r!R^{dr}$.

Modulo $q_i$, the offset equals $(-x_0,-y_0)$ in both coordinates.
Thus their prime product divides the single value $H(-x_0,-y_0)$. Its
absolute value is at most $(r+1)r!R^{dr}(4N)^d$. Here
$\log(r!R^{dr})\le r\log r+dr\log R=O(L^4)<L^6$ eventually, and

$$
\frac r u-d=d\left(\frac{d+3}{2u}-1\right)\ge d.
$$

The logarithm of the product exceeds $(r/u)\ell$, beating
$d\ell+O(L^4)$ even after all coefficient costs. Hence the value is zero.
Changing signs of the variables makes a polynomial vanishing at the actual
crossing site without translating by the possibly large base point. The
height remains at most $\mathcal H_N=\lceil\exp(L^6)\rceil$.
Swapping coordinates in the construction and back in the polynomial
covers horizontal bad crossings with the same bounds.

### 3. Four/eight-neighbour duality and joining finite crossings (§§2, 6–7)

To check the boundary-tracing argument, regard sites as square cells.
If no safe left-right crossing exists, adjoin one fully reachable column
on the left. Mark that column and every safe cell reachable from it by
side adjacency through safe cells.
The rightmost column is entirely unmarked. Draw each internal cell edge
separating marked from unmarked. Interior edge-graph vertices have even
degree by cyclic colour changes. The two outer vertical sides have no
endpoints since their columns are constant. The top has an odd number
of endpoints since its row changes from marked to unmarked.
The same holds at the bottom. Each component has even total endpoint
count, so one joins top to bottom. The unmarked cell along every drawn
edge must be bad, else it too would be reachable. Consecutive such cells
coincide or meet at least at a corner, yielding the bad star crossing.

For the converse, extend the horizontal path one step beyond each side,
and the vertical path one step beyond top and bottom. A diagonal unit
segment cannot meet a horizontal or vertical unit lattice edge without a
common vertex. Thus if the vertex sets were disjoint the two polygonal
paths would be disjoint. Here is a parity check of separation. Shift the
vertical path by a sufficiently small positive horizontal amount, preserving
disjointness and moving its vertices off every integer vertical line.
Count intersections of the horizontal path with the upward vertical ray
from each shifted vertex, with multiplicity. This parity is unchanged along
a vertical step by disjointness. For any other step truncate both rays above
the paths and join their tops. The resulting trapezoid has both ends of
the horizontal path outside it. Only its vertical sides can be crossed,
transversely, hence their counts have the same parity. Yet the top ray
counts zero and the bottom ray counts odd since the horizontal path
starts and ends on opposite sides of its line. This also proves the
intersection assertion for two axial crossings. A single row or column
has the same alternatives directly, with a one-site path allowed.

Take the corridor to be the lattice sites of $[N/2,4N]^2$ satisfying
$|x/y-\alpha|\le\rho_N$, with $\rho_N$ as in the attack below.
The avoidance argument there precludes a bad top-bottom crossing of
any rectangle in this corridor with at least $N^{9/10}$ rows. The
alternative gives a safe left-right crossing. With at least $N^{9/10}$
columns the swapped argument gives a safe vertical crossing.
At $N=2^j$ put $h=h_j=\lfloor N\rho_N/100\rfloor$. We have
$h/N^{9/10}\to\infty$. The derivative of $t/(20000\log t)$ at
$t=\log N$ is $(\log t-1)/(20000(\log t)^2)\in(0,1/2)$ eventually.
Before flooring, the growth factor is between $\sqrt2$ and $2$.
Thus $h_j\le h_{j+1}\le2h_j+1\le3h_j$ eventually.

For $N\le t\le2N$ each square with centre $(\lfloor\alpha t\rfloor,t)$
and half-side $h$ has coordinates in $[N/2,4N]$ since $4/3<\alpha<5/3$
and $h=o(N)$. The ratio error is at most
$(1+(1+\alpha)h)/(N-h)<\rho_N/10$ eventually. Steps between successive
heights, including a short final step, are at most $h/10$, with
$\lfloor h/10\rfloor\ge1$. The horizontal displacement is at most
$h/6+1\le h/4$. The vertical intervals overlap. The bridge with common
horizontal interval and combined vertical interval is therefore contained
in the union of the squares. Its width in sites is at least $7h/4+1$,
its height at most $21h/10+1$. Hence both the required square crossings
and the vertical bridge crossing exist.

A crossing need not be monotone. In each overlap take the vertical path
from its last visit to the lower required height before its first visit
to the upper one, and apply the same rule horizontally to the required
columns. These are opposite crossings of the same rectangle and must
intersect. At the change of scale, the centres at height $2N$ coincide,
so the bridge lies in the larger square and its width
$2h_j+1>(2N)^{9/10}$ suffices **at the next scale**. The identical
subpath rule joins those crossings too.

The union is connected and reaches unbounded first coordinates. Paths
from a fixed first crossing to these sites can have loops erased and
still have length at least the horizontal displacement. Their finite
simple prefixes form a tree of degree bounded by the lattice branching
bound, with unbounded depth. An infinite branch gives a ray. Each early
scale has finitely many finite pieces. A simple ray eventually avoids
their union for every finite cutoff, regardless of returns to lower
scales along the way. On later pieces both coordinates are at least
half their scale and the ratio errors tend uniformly to zero. This
proves escape and the full limit. The interval has positive measure, so
at least one such path exists. The exclusion of $1$ and the composite
condition agree exactly with the problem. Also a tail lies in $x>y$,
and transposition supplies one in $x<y$. Since a unit step cannot skip
the excluded diagonal and a finite deletion misses a tail of each ray,
the final component corollary holds as well.

## Strongest attack

I tried to let the obstruction choose a polynomial *after* seeing the
direction, with lower-degree coefficients cancelling an arbitrarily small
leading form. A pointwise estimate for any fixed polynomial would leave
this attack open.

At each sufficiently large dyadic scale put $\rho_N=\exp(-\ell/(20000L))$.
The real parts of all roots of all nonzero integral univariate polynomials
of degree at most $d$ and height at most $\mathcal H_N$ require at most
$d(2\mathcal H_N+1)^{d+1}$ intervals of radius $4\rho_N$. The logarithm
of the measure bound is at most $-\ell/(20000L)+O(L^7)$. With
$\ell=j\log 2$ this is eventually below $-2\log j$. The limsup has
measure zero by the vanishing sum of the tails. Outside it, for every
sufficiently large scale, **all** these roots have real part at least
$4\rho_N$ away from $\alpha$.

Independently bound the leading form from below. For a proposed zero
$(x,y)$ write $w=x/y$, $|w-\alpha|\le\rho_N$. If $F$ has positive
total degree $m$, its degree-$m$ part at $(T,1)$ gives a nonzero
$f(T)$ since the exponents of $T$ are distinct. Its height is unchanged
or smaller. Every complex root has distance at least $3\rho_N$ from
$w$. The absolute leading coefficient is at least one, so factorization
gives, for $s=\deg f$,

$$
|f(w)|\ge(3\rho_N)^s\ge\rho_N^d\ge N^{-1/4}
$$

using $d\le5000L$. This includes $s=0$, with the empty product one.
But $1<w<2$, $y\ge N/2$ and division of $F(x,y)=0$ by $y^m$ gives
$|f(w)|\le2(r+1)2^d\mathcal H_N/N\le N^{-1/2}$, since the numerator
has logarithm $O(L^6)$. A constant nonzero $F$ cannot vanish either.
Equivalently the manuscript's upper bound on the product of the $s>0$
root distances forces one distance to be at most
$N^{-1/(2s)}\le N^{-1/(2d)}\le\rho_N^2$, also contradicting separation.
Thus even a direction-dependent crossing cannot choose an equation
escaping the exclusion. No union bound over lattice sites or paths is
required.

## Premises

I found no native claim consumed anywhere in the statement, proof or
consequences. There is no pending standing, ledger dependency or batch
order to check. The historical route with pairs of primes plays no role.
I checked the following external interfaces as specified in the frozen
subject. The statement in §2 is my source for the gap theorem.

* **Prime estimates.** The frozen external premises and §2, display
  `eq:prime-estimates` and the following sentence, give the prime number
  theorem $\pi(x)\sim x/\log x$ and Mertens' product
  $\prod_{p\le z}(1-1/p)\sim e^{-\gamma}/\log z$ for real arguments
  tending to infinity, together with the other estimates used above.
  Their statements were read and assumed. §2 cites *Approximate formulas
  for some functions of prime numbers*, Illinois J. Math. 6 (1962),
  64–94, DOI 10.1215/ijm/1255631807. The original article and proofs
  were unread. I checked the remaining interfaces directly. Taking logs
  in the product gives $\sum_{p\le z}1/p=\log\log z+O(1)$ since
  $\sum_p p^{-2}<\infty$. On $[z,2z]$ the prime number theorem error
  is uniformly $o(t/\log t)$. Partial summation gives
  $\pi(2z)/(2z)-\pi(z)/z+\int_z^{2z}\pi(t)t^{-2}\,dt$ for the reciprocal
  sum, hence $(\log 2+o(1))/\log z$. Evaluating $\pi$ at
  $2k\log(k+1)$ gives more than $k$ primes eventually, yielding
  $p_k=O(k\log(k+1))$ with an absolute enlargement for small $k$.
  These uses require no short-interval prime number theorem.
* **Uniform gap bound.** In §2, display `eq:jacobsthal` and its defining
  sentences, Vaughan, *On the order of magnitude of Jacobsthal's function*,
  Proc. Edinburgh Math. Soc. 20 (1977), p. 329, DOI
  10.1017/S0013091500026560, is invoked for every set of $k$ distinct
  primes. An interval of at least
  $\lceil C(k+1)^2\log^4(k+2)\rceil$ consecutive integers contains an
  integer coprime to their product, where $C$ is absolute. I read and used this
  exact supplied external statement. The 1977 paper itself was unavailable
  within the read set, so its wording and proof remain unchecked here.
  Uniformity for arbitrary sets, including all prime divisors of a block,
  is an explicit premise. A bound only for the first $k$ primes would
  leave §4 unsupported.
* **Measure and paths.** The two final facts of the frozen external
  premises apply to the measurable finite unions in §6 and the rooted
  simple-path tree in §7. Their needed forms can also be proved directly.
  The measure of the limsup is bounded by every tail sum. At each tree
  vertex having descendants at unbounded depth, some child has this
  property since a finite union of bounded depths is bounded. Iteration
  from the root yields the branch.
* **Elementary tools.** The determinant, counting and finite crossing
  arguments above require no further special literature. For the complex
  factorization step, a nonconstant polynomial attains a minimum of its
  modulus since the modulus grows at infinity. At a nonzero minimum value
  divide the local expansion by that value to obtain
  $1+aw^k+O(w^{k+1})$ with $a\ne0$, $k\ge1$. Taking $aw^k$ negative
  real and arbitrarily small decreases the modulus, a contradiction.
  Division by each root then gives the stated factorization.

## Verdict and grading

**refutation-failed** for Theorem 1.1 in full, including its
almost-everywhere assertion, and **refutation-failed** for its affirmative
application to the exact Statement of Problem 1212. Both findings use the
specified external prime estimates and arbitrary-set gap bound. They do
not certify the original literature or the two overbroad incidental
phrases in §3. Neither monotonicity nor bounded runs were part of the
claim. This is the reviewer's mathematical verdict only. Independent
grading remains separate.
