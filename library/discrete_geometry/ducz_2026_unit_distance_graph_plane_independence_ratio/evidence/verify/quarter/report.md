---
name: discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/evidence/verify/quarter/report
title: "Whole-proof review of Problem 1070, quarter question"
desc: |
  The independent reviewer found no refutation of the quarter result on 22
  December 2026. All three verdicts were refutation-failed.
created: 2026-12-22T03:58:19Z
updated: 2026-12-22T03:58:19Z
---

# Whole-proof review of Problem 1070, quarter question

***

## Subject and independence

**Reviewer.** GPT-6, independent adversarial mathematical reviewer. Frozen
2026-12-22 03:43:54 UTC. Examined 2026-12-22 UTC. This was a fresh assignment
to find a counterexample, error, missing implication or audit failure. I had
no part in authorship, development or earlier verification of the subject.
I received no author discussion, previous verdicts, attack notes or standing
information. There was no excluded search or communication exposure.

**Scope.** I examined the negative answer for finite sets of distinct points
in the Euclidean plane with edges at exactly distance one. This includes
Dúcz and Varga's Lemma 1 and Theorem 1, the blow-up assertion, the claim's
consequences for all sufficiently large orders and its limsup, and the
finite calculation. The scope excludes the open-ended estimate, other
corollaries, an optimal-face computation and every formal proof.

**Frozen material.** I used only the supplied extraction `subject.md`, its
contract `verification.md`, `quarter.py` and its two text inputs. I read all
of the written subject, contract and checker. The subject identifies these
original sections and paths.

- `wiki/problems/discrete_geometry/E1070/_index.md`, Statement and Formulation.
- `wiki/problems/discrete_geometry/E1070/claims/2026_06_26_ducz_varga.md`,
  Claim excerpt and Covers.
- Under `library/discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/`,
  `lemma_1.md`, `theorem_1.md` and Dúcz and Varga, arXiv:2606.28157v1,
  p. 1 and §§3–4. The packet also contains the [17] selections,
  external statements and numerical conventions listed below.

The [subject record](../../assets/quarter/subject.md) gives the
excerpts and source locators. The contract is
[verification.md](../../../../../../docs/verification.md).
The supplied checker and data paths are relative to
`../../assets/quarter/`. The independent check is
[util/independent.py](util/independent.py).
I read `data/G29Vertices.lean.txt` for `vtx`,
including the 27 `baseVert` entries, and inspected the named declaration
prefixes in `data/CertificateData.lean.txt`. Both calculations read all
entries of `congLStr`, `congRStr`, `amatStr`, `bmatStr`, `yStr`, `certNum`
and `certDen`. The long lists were checked programmatically. I treated
the outside files as text only. I did not inspect the other source
declarations as proof, consult live pages, retrieve the upstream versions
or compare to the original supplementary site. I worked from the unchanged
frozen extraction throughout. I added only this report and `independent.py`.
I have no independent observation of the live tree or the archive process.

**Independent evidence and rerun.** The derivations below and
`independent.py` use the supplied mathematical inputs. Run the following
lines individually from this directory with Python 3.11 or later. I used
3.13.12. The supplied commands were run with absolute script paths and
`-B` to suppress bytecode writes, as required for this examination. The
checker, arguments and data were unchanged. I did not test the literal
relative-path command spellings without `-B` or time a performance guarantee.

~~~sh
P="$PWD/../../assets/quarter"
Q="$PWD/util"
nice -n 19 python3 -I -B "$P/quarter.py"
nice -n 19 python3 -I -B -O "$P/quarter.py" --fail-mask
nice -n 19 python3 -I -B -O "$P/quarter.py" --fail-objective
nice -n 19 python3 -I -B "$Q/independent.py"
nice -n 19 python3 -I -B -O "$Q/independent.py" --mode mask
nice -n 19 python3 -I -B -O "$Q/independent.py" --mode map
nice -n 19 python3 -I -B -O "$Q/independent.py" --raise-by 13
nice -n 19 python3 -I -B -O "$Q/independent.py" --raise-by 14
nice -n 19 python3 -I -B -O "$Q/independent.py" --raise-by 1000000018
nice -n 19 python3 -I -B -O "$Q/independent.py" --raise-by -16235
~~~

## Restatement

1. Let $H$ be the unit-distance graph on the 27 ordered columns of
   [17], Definition 2, together with the exact $p,q$ of Dúcz and Varga §4.
   For independent sets $I$, allow nonnegative real weights $x_I$ with
   $\sum_{I\ni v}x_I\ge1$ for each vertex. Require
   $a(Y)=\sum_{I\supseteq Y}x_I$ to agree for every isometric pair of
   subsets, including reflections. Then the minimum total weight
   $g=\chi_{gf}(H)$ satisfies $g>40007/10000$. The frozen rational dual
   witness, with 16,860 variables and 498,168 inequalities, is feasible.
   There is no claim that it attains the optimum.
2. For every $\delta>0$ there is a nonempty finite planar unit-distance
   graph whose independence ratio differs from $1/g$ by less than
   $\delta$. One can take finite unions of isometric copies of $H$ with
   all unit edges included. In particular some finite graph $G$ has
   $\alpha(G)/|G|<1/4$. No small or explicit such $G$ is asserted.
3. For each positive integer $n$, $f(n)$ is the largest integer guaranteed
   as the size of a unit-distance-avoiding subset of any $n$ planar points.
   Thus $f(|G|)<|G|/4$. For $r=\alpha(G)/|G|$ one has
   $f(n)\le rn+O_G(1)$ and $f(n)<n/4$ for every sufficiently large $n$.
   Also $\limsup_{n\to\infty} f(n)/n\le 1/g<10000/40007$.

## Weakest steps and independent derivations

### 1. Lemma 1, from point coordinates to a valid inequality

**Geometry.** Put $r_0=\sqrt{33}$, $s=\sqrt5$, and
$h=\sqrt{(415+79r_0)/24}$. In coordinates $x+i\sqrt3\,y$ the Moser
quadruple $(a,b,c,d)$ gives

$$
x=(12a+6b+10c+5d-dr_0)/12,\qquad
y=(6b+5d)/12+(2c+d)r_0/36 .
$$

Indeed $\omega_1\omega_3=(5-r_0)/12+
i\sqrt3(5/12+r_0/36)$. Thus the last argument $v$ of `baseVert`
contributes $vr_0/3$ to $y$. In `quarter.py` the two quadruples for
$8p$ are $(24,17,-7,16)$ and $(-2,1,-1,2)$ with multiplier $s$ on
the second. Those for $8q$ are $(22,13,-1,16)$ and $(0,-1,1,1)$,
where multiplying the latter by $\eta=i\sqrt3 h$ sends $(x,y)$ to
$(-3hy,hx)$. I matched these against the frozen formulas. The squared
distance is $(\Delta x)^2+3(\Delta y)^2$. In `square` the two factors
of $h$ give $415/24+79r_0/24$. The extra $33$ applies precisely
when the remaining term already contains $r_0$.

The eight coefficients in this check distinguish actual real numbers.
In $K=\mathbb Q(r_0)$, 5 is nonsquare by squaring $a+br_0$ with rational
$a,b$ and comparing coefficients. The norm to $\mathbb Q$ of $h^2$ is
$(415^2-33\cdot79^2)/24^2<0$. A square in $K(s)$ lying in $K$ is a
square or 5 times a square in $K$, by comparing the $s$ coefficient.
Both have nonnegative norm. Hence $h$ doubles the degree again.
This rules out hidden zero distances or extra equalities from a
dependent basis.

I reconstructed the graph independently from the 27 columns of the
TeX matrix and the complex formulas, using $t=\eta$, $u=i\sqrt3$ and
$s=\sqrt5$. Now $r_0=(-8t^2-415)/79$,
$t^4=527-415t^2/4$, $u^2=-3$, $s^2=5$ and conjugation changes the
signs of $t,u$. This is an exact alternative calculation of $z\bar z$.
Indeed $\mathbb Q(t,u,s)=\mathbb Q(r_0,s,h,u)$ since $t=uh$.
Adjoining $u$ doubles the real field's degree. The 16 spanning monomials
$t^i u^j s^k$ with $i<4$ and $j,k<2$ therefore form a basis. Each base
column matched its corresponding `vtx` entry. Both checks use the paper's
$p,q$ directly, so no separate unexamined definition of a radical in the
outside source is needed.

The 406 pairs gave 91 squared-distance classes, no coincidences and 51
unit edges. With positions $0,1,2,\ldots,28$ for $p,q,v_1,\ldots,v_{27}$
the new edges are $(0,4),(1,4)$. The repeated nonunit classes involving
a new point have pairs

- $(0,12),(7,14),(9,19),(22,27)$,
- $(1,25),(4,7)$.

These match §4. I also checked every three-point distance multiset
involving a new vertex occurs just once among all triples. The source's
“only” for new congruences must concern nontrivial coloring conditions.
The two unit pairs are also congruent, but both aggregates are always
zero.

**LP and row inventory.** Singleton weights one form a feasible geometric
coloring on every nonempty finite graph here. Minimization can be restricted
to the compact nonnegative simplex of total weight at most the number of
vertices. All singleton aggregates of a geometric coloring agree, so dividing
by their common value $\ge1$ gives the regular convention of [17] without
increasing weight. This also explains $\chi_f\le\chi_{gf}$ by inclusion.
Let $e_I=[0\in I]$ and $C_{jI}=[L_j\subseteq I]-[R_j\subseteq I]$.
The primal minimizes $\sum x_I$ subject to $x\ge0$, $ex=1$ and $Cx=0$.

Each side has 16,859 masks and 202,308 positional entries, 12 per row.
In `quarter.py` positional indices are bounded, masks are recomputed
from distinct positions and every pair of slots must match distances.
The diagonal sentinel occurs exactly for repeated vertices, so equality
of the padded matrices induces a bijection of the supports. Independently
I removed repeated ordered pairs, checked both projections and their
cardinalities, independence and every distance on the resulting bijection.
A finite distance-preserving bijection extends to a planar isometry.
Translate a matched pair of origins to zero, polarize squared distances
to recover the Gram matrix, map the resulting spans isometrically, then
extend orthogonally on the complements. This covers collinear shapes.

Feasibility of a lower bound needs only genuine comparisons. To test that
this LP actually defines $g$, I also checked completeness. Join each row's
two supports in a forest, rejecting an already connected pair. Enumerate
all possible partial isometries of independent supports by choosing the
next source position in increasing order and any target with matching
distances to the chosen pairs. Distance labels 0 and 1 denote coincidence
and unit length. Excluding those labels enforces injectivity and
independence. The only pruning is when supports are equal and every
remaining option is the identity. No continuation then needs a comparison.
Every unequal support pair reached had the same forest root. The counts
of directed maps with unequal supports by size 1 through 12 were
812, 8596, 13110, 12482, 11526, 9302, 6034, 2914, 1030, 264, 46 and 2,
with none larger. Dependent subsets have zero aggregate, and isometry
preserves dependence. These rows therefore impose all required equalities.
The singleton normalization adds one more multiplier. This checks the
reported dual dimensions, including the empty-set inequality.

**Certificate.** For $D=1000000018$, $N=4000716307$ and the signed
integer list $y$, define $s_I=D-Ne_I+\sum_j y_j C_{jI}$. Nonnegative
$s_I$ give

$$
0\le\sum_I s_I x_I=D\sum_I x_I-N
$$

under regular normalization. Thus the equality multipliers in the
dual convention $e^\top z+C^\top w\le\mathbf1$ are $z=N/D$ and
$w=-y/D$. Even before normalization the subtracted term is $N a(\{p\})$
with $a(\{p\})\ge1$. No optimality or strong duality is needed.

The supplied checker grows all independent sets by adjoining or omitting
one vertex, starting with the empty set. Each nonempty set has a unique
largest vertex. For each nonzero combined coefficient it deletes the
support and its neighbors from the free vertices, then appends extra
vertices in strictly decreasing order, excluding neighbors at each step.
This visits each independent extension exactly once. The mask check
includes combined coefficients that cancel.

My route split the vertices into 14 and 15, tested every half-mask against
the internal edges and joined halves exactly when no edge crosses between
the selected vertices. The resulting counts by size 0 through 15 were
1, 29, 355, 2447, 10685, 31510, 65335, 97938, 108268, 89429, 55476,
25685, 8670, 2026, 294 and 20. I placed signed coefficients at their
support masks and applied the subset zeta transform one bit at a time.
For each mask containing the bit, add the value at the mask without it.
The latter exists by downward closure and is unchanged during this bit
pass. After each pass the sum permits omissions in exactly the processed
bits. This accounts for every contained support once without the supplied
recursion. A missed neighbor deletion or repeated extension in that
recursion cannot propagate through this calculation.

Both routes checked 498,168 inequalities, with one zero at mask 287928988,
and least slack 13 among masks containing $p$, at 71905413. A separate
direct dot product over the rows gave signed sums $0$, $4000716303$,
$-1000000018$ and $3000716302$ at masks $0,1,287928988,71905413$,
respectively. In particular

$$
g\ge \frac{4000716307}{1000000018}
=\frac{40007}{10000}+\frac{81174937}{5000000090000}
>\frac{40007}{10000}.
$$

### 2. Theorem 1, transfer from geometric to ordinary fractional colorings

Fix the finite configuration $H$ and $g=\chi_{gf}(H)$. To obtain a
finite unit-distance graph $X$ with $\chi_f(X)>g-\varepsilon$, use
[17], Theorem 1's construction. For ordinary finite fractional colorings,
regularity costs nothing. For a vertex with excess coverage, transfer
exactly the excess from sets containing it to those same sets with that
vertex removed. This preserves other coverages and total weight. Iterating
over the vertices ends in a regular coloring. For fixed $H$, approximate
congruence on regular colorings suffices. Otherwise a sequence with
congruence errors tending to zero and weights at most $g-\varepsilon$
has a convergent subsequence in a bounded closed finite-dimensional simplex,
giving an impossible geometric coloring in the limit.

Let $T$ consist of the planar isometries carrying some subset of $H$
of size at least two onto another. There are finitely many. Two distinct
ordered points and their images allow at most two such maps. Identity and
inverses belong. The generated group, taken with the discrete topology,
is countable and solvable.
Its translation kernel is abelian, and its image in $O(2)$ has an abelian
rotation subgroup of index at most two. The left Følner condition quoted
in the packet applies to this group. Use the inverses of the elements
of $T$, invert the finite sets obtained and sum the finitely many defects
to get nonempty finite $R$ with $|RT\setminus R|/|R|$ arbitrarily small.

Here is a direct check requiring no group theorem from outside the packet.
For finite $T$ containing identity in an abelian group, symmetric word
balls $B_m$ for $T$ have at most $(2m+1)^{|T|}$ elements by collecting
exponents. Some successive ratio is at most $1+\lambda$ for any
$\lambda>0$, since otherwise growth would be exponential. This supplies
the desired finite right sets. The property passes through an extension.
For the quotient map $\pi$, choose a finite nonempty $A$ with
$|A\pi(T)|\le(1+\lambda)|A|$ and lifts $r_a$ for $a\in A\pi(T)$.
The kernel contains the finite set $C$ of
$r_a t r_{a\pi(t)}^{-1}$ for $a\in A,t\in T$. Choose finite nonempty
$F$ in the kernel with $|FC|\le(1+\lambda)|F|$. For
$R=\bigcup_{a\in A} F r_a$ disjoint cosets give
$|RT|\le |FC||A\pi(T)|\le(1+\lambda)^2|R|$.
Applying this to the two extensions above proves the required assertion.

Let $X=\bigcup_{\sigma\in R}\sigma H$, with all unit edges, allowing
overlaps. Restrict a minimum regular coloring on $X$ to each copy by
sending $I$ to $\sigma^{-1}(I\cap\sigma H)$, summing weights with the
same image, including empty. This preserves total weight, coverage and
the corresponding aggregates. The average of the pullbacks is regular
on $H$ and has weight $\chi_f(X)$. If $Y'=\tau Y$ with $\tau\in T$, its
two aggregates are sums over $R$ and $R\tau$ divided by $|R|$. Every
term is defined, since $\sigma\tau Y=\sigma Y'\subset X$ for
$\sigma\in R$. Cancel the common indices. Both sides have exactly
$|R\tau\setminus R|$ leftover terms. Each is between zero and one by
regularity and $Y\ne\varnothing$. The absolute difference is bounded by
$|RT\setminus R|/|R|$. This is uniform over all such pairs. Empty sets
and singletons are already exact. Compactness now gives the claimed
$\chi_f(X)$ for a finite $R$. No measurable coloring or limit graph enters.

### 3. Theorem 1 and the application, transfer to actual independence ratios

For fixed finite nonempty $X$ take a basis of its rational span, dividing
basis vectors by a common denominator so the coordinates of $X$ become
integers of magnitude at most $k$. Let $A_m$ consist of points of this
integer span with coordinates in $[-m,m]$. Rational linear independence
gives $|A_m|=(2m+1)^d$ even when the span has rational dimension $d>2$
and the integer subgroup is not discrete in the plane.

For any nonempty finite independent $B$ in this subgroup, use just the
translations $t\in X-B$. Give $X\cap(B+t)$ weight $1/|B|$ for each $t$,
adding weights on repetitions. Every such intersection is independent.
Each $x$ occurs for exactly the $|B|$ distinct translations $x-b$. Thus
$\chi_f(X)\le |X-B|/|B|$. For a maximum independent $B$ in $A_m$ this
gives the bound in [17], Theorem 2, using $X-B\subseteq A_{m+k}$.
For explicit unions of copies use a maximum independent $B$ in
$U_m=A_m+X$. Then $|U_m|\ge|A_m|$, since it contains a translate of
$A_m$, and $X-B\subseteq A_{m+2k}$. Therefore

$$
\frac{\alpha(U_m)}{|U_m|}
\le \frac{1}{\chi_f(X)}
\left(\frac{2m+4k+1}{2m+1}\right)^d.
$$

This counts actual vertices, even with coincidences between copies or
extra unit edges. Given $\delta>0$, first choose $0<\varepsilon<g$
with $1/(g-\varepsilon)<1/g+\delta/2$, then $X$, then $m$ sufficiently
large for that fixed $k,d$. This produces a ratio $r<1/g+\delta$.

**Absolute closeness needs a further observation.** The two suprema in
[17] do not identify $g$ with the supremum. In particular the one-sided
bound alone would allow $r$ far below $c=1/g$. If $r\ge c$ we are done.
Otherwise take $a$ separated copies of $U_m$ and then add separated
copies of $H$, whose ratio $15/29$ exceeds $c$. All cross distances can
be made greater than one. The new ratio is the vertex-weighted mean of
the two ratios and tends to $15/29$ as copies of $H$ are added. Each
increase is at most $29/(a|U_m|)$. Choose $a$ to make that less than
$\delta$ and stop at the first crossing of $c$. This proves absolute
approximation by unions of isometric copies. It requires no claim that
ratios strictly below $c$ exist. Choosing $\delta<1/4-c$ proves
Theorem 1. In particular, $H$ itself is not the desired small-ratio graph.

For every $n\ge1$, the attainable independence numbers form a nonempty
subset of $\{1,\ldots,n\}$, so their minimum equals the guarantee $f(n)$.
A graph $G$ of order $M$ and ratio $r<1/4$ has
$f(M)\le\alpha(G)<M/4$, even when $M/4$ is nonintegral. For
$n=jM+b$ with $0\le b<M$, take $j$ separated copies and $b$ additional
isolated points. Their independence number is
$j\alpha(G)+b=rn+(1-r)b$. Therefore $f(n)\le rn+(1-r)(M-1)$, giving
strict failure for every $n>(1-r)(M-1)/(1/4-r)$. For each fixed graph
the same copy bound gives $\limsup f(n)/n\le r$. Only after taking this
limsup do we vary the graph and send $\delta$ to zero. This proves
$\limsup f(n)/n\le1/g<10000/40007<1/4$ without a uniform bound on $M$.

## Strongest attacks and source qualifications

- **Lemma 1.** I tried to invalidate the LP by a mismatch between the
  ordered numerical vertices and the published configuration, by an
  isometry of padded tuples failing to be a bijection, and by a missing
  independent atom or comparison. The matrix reconstruction, bijection
  test, forest completion and alternative enumeration above address these
  separately. The near-boundary test below also distinguishes the tight
  inequality from the inequality controlling an increase in the objective.
- **Theorem 1.** The strongest literal defect is in [17], Theorem 2,
  display `count`. If $t$ ranges over the whole integer span for every
  $S$, the empty set gets infinite mass in positive rank. For example
  take $X=\{(1,0)\}$ and any nonempty $B\subset A_m$ in the usual
  rank-one lattice. Every translation $(j,0)$ with $j>m+1$ has empty
  intersection. The displayed formula cannot be used literally. The
  surrounding text identifies $X-B$ as exactly the useful translations
  and the next weight calculation counts precisely those. Restricting to
  them, equivalently giving the empty set zero weight here, proves the
  stated bound as shown above. This qualification matters even though
  empty colors do not affect vertex coverage.
- **Other [17] details.** In §2 display `weight` the last sum should count
  restricted color weights. It sums aggregates instead. With a single vertex of
  weight one the aggregate sum is two, while the weight is one. Only the
  equality of totals at the empty argument is needed, proved by the
  restriction map above. In Theorem 1 the exceptional original indices
  belong to $R$, so they cannot themselves lie in $RT\setminus R$.
  It is their translated indices that give the bound. The cancellation
  proof also handles zero boundary, for which a strict bound by zero
  would fail. These slips do not invalidate the theorem interfaces.
- **Application.** I tested whether the construction could overshoot the
  target downwards and whether a sequence of orders could leave all other
  orders uncovered. Separated copies yield absolute approximation and
  bounded remainders, respectively. Neither a supremum attained at $H$
  nor an exact quarter-sized subset is assumed.

## Computation and controls

All checks generated their mathematical objects from the supplied text.
The unmodified runs exited 0. The following changes were in memory and
used optimized Python with explicit failures.

| Calculation and change | Observed result | Exit |
| --- | --- | --- |
| `quarter.py --fail-mask` | first left mask changed from 1 to 0, mismatch in row 0 | 1 |
| `quarter.py --fail-objective` | slack $-1000000005$ at 71905413 | 1 |
| Independent `--mode mask` | row 0 mask mismatch | 1 |
| Independent `--mode map` | both masks preserved, wrong metric in row 33 | 1 |
| Independent `--raise-by 13` | zero at 71905413 and two zeros in total | 0 |
| Independent `--raise-by 14` | slack $-1$ at 71905413 | 1 |
| Independent `--raise-by 1000000018` | slack $-1000000005$ at 71905413 | 1 |
| Independent `--raise-by -16235` | objective below the required threshold | 1 |

These behaviors follow algebraically. Raising $N$ by $b$ changes just the
slacks at $p$ by $-b$. The original tight mask is even and cannot detect
the change. The odd minimum of 13 explains both adjacent tests. The
strict threshold test uses $10000N-40007D=162349874$, which becomes
$-126$ in the last control. These are tests with the row vector fixed,
without any search over optimal faces.

## Premises and source fidelity

**Order and assumptions.** I derived no native L-claim dependency from
the statement, calculation, proof or consequences. There is no local
standing, pending promotion or stale mark on which this reasoning relies.
The logical order is the numerical certificate and Lemma 1, the independent
finite transfer arguments of [17], Theorem 1 of Dúcz and Varga, then the
quarter application and consequences. No step assumes a positive answer
to another open question. The conventions are the usual real Euclidean
plane, finite nonempty vertex sets for ratios, exact real weights on all
independent sets and unrestricted planar isometries.

- **Dúcz and Varga, arXiv:2606.28157v1**, p. 1 and §§3–4, pp. 4–6.
  I checked the problem formulation, definitions, coordinates, Lemma 1 and
  Theorem 1 against the supplied excerpts and verified the proof of the
  scoped results including their omitted computational and transfer details
  above. The result pages agree on the strict inequality, finite existence,
  dual dimensions and lack of an optimality claim. The word “astronomical”
  reports the authors' description, with no numerical size or minimal-order
  guarantee. [7] and the original Erdős list [9] were unread. The numerical
  data are the declarations of the pinned Varga distribution identified in
  `subject.md`, “Offline numerical inputs”. I verified that those declarations
  supply a certificate for the actual formulas. I do not certify byte
  identity with the supplement or the upstream distribution, the history of
  the implementation, or a formalization. The original [9] is unnecessary
  for the formulation frozen here.
- **Matolcsi, Ruzsa, Varga and Zsámboki [17], arXiv:2311.10069v4**,
  §2, §3 Theorems 1 and 2 (pp. 5–7), §4 Definitions 1 and 2 (p. 8)
  and the LP excerpt. I checked the definitions, matrix and row convention
  and verified the proof for the consumed interfaces with the qualifications
  above. For finite planar unit-distance graphs, the stated equalities are
  $\sup\chi_{gf}=\sup\chi_f$ and $\sup\chi_f=1/\inf \alpha_1$, with
  $\alpha_1(X)=\alpha(X)/|X|$. The first proof supplies the fixed-$H$
  lower bound $\chi_f(X)>g-\varepsilon$, and the second the finite cube
  bound for fixed $X$. I checked the deductions directly instead of assuming
  a two-sided approximation from the equalities. For completeness the
  reverse inequalities follow from inclusion of feasible sets and
  $|X|\le\sum_I |I|x_I\le\alpha(X)\sum_I x_I$. The infimum is positive.
  Half-open squares of side $1/2$ colored by both indices modulo four
  partition the plane into 16 independent classes, since each square has
  diameter less than one and distinct squares of the same color have a
  coordinate separation greater than one. Some class contains at least
  $1/16$ of any finite set. For a singleton the transfer is immediate.
  The Croft bound in equation (1) was read as a statement only and is
  unnecessary. I did not verify its proof or any claims on measurable
  independence.
- **Garrido, An introduction to amenable groups**, Michaelmas 2013,
  Corollary 2.4, Definitions 3.1 and 3.3, Lemma 3.4 and Theorem 3.6,
  pp. 7–9. Claims checked from the packet summary only, proofs unread.
  Virtually solvable groups are amenable and for discrete groups amenability
  gives finite nonempty left Følner sets for every finite test set and
  positive tolerance. Countability allows the sequence formulation.
  I checked the group, direction of multiplication and finite union bound
  and independently proved the needed finite property in step 2.
- **Ambrus, Csiszárik, Matolcsi, Varga and Zsámboki,
  arXiv:2207.14179v3**, Definition 1 and Lemma 2, p. 7. Claims checked
  from the excerpt, source proof unread. For a finite graph, replacing
  each coverage lower bound one by equality preserves the ordinary
  fractional chromatic minimum. Step 2 proves this for the finite unions
  used here. The geometric equality convention needs the separate common
  scaling in step 1.
- **Dúcz, arXiv:2606.12325v1**, Lemma 2.1 and Theorem 3.1, pp. 2–3.
  Claims checked from the packet summary only, source proof unread.
  The stated four-coloring applies to the Moser lattice. It is context
  for the base graph and supplies no bound on the augmented graph.
  As a cross-check, for a difference $(a,b,c,d)$ put
  $X=a+b+d$, $Y=a+c+d$ modulo two. Its squared length has the form
  $(A+B\sqrt{33})/6$, where
  $A=6(a^2+b^2+c^2+d^2+ab+cd)+10(ac+bd)+5(ad+bc)$
  and $B=bc-ad$. Expansion gives $(A+5B)/2=X+Y+XY$ modulo two.
  Thus the colors in the stated formula agree exactly when that residue
  vanishes, which depends only on distance and fails at unit length.
  This gives proper independent classes. The aggregate of a nonempty
  subset under unit weights on the four classes is one precisely when
  all its pairs have equal colors, hence is geometric. This verifies the
  contextual upper bound on finite lattice subsets.

## Checklist verdicts

The columns distinguish the finite lemma and checker, the existence and
approximation theorem, and the application. Each judgment concerns only
the frozen subject. Source qualifications above apply throughout.

| Canonical failure mode | Lemma 1 | Theorem 1 | Quarter and consequences |
| --- | --- | --- | --- |
| Almost all upgraded to all | Clear. Every atom and required congruence checked. | Clear. For each tolerance some finite union exists. | Clear. Every sufficiently large order is covered, with no all-order claim of strict failure. |
| Induction presupposes termination | Clear. Finite masks, strictly decreasing free sets, increasing domain positions and a forest. | Clear. Finite regularization, and the mixing ratio tends to a value strictly above the target. | Inapplicable. Euclidean division only. |
| Heuristic averages or probability | Inapplicable. Exact sums. | Clear. Finite pushforwards, cancellations and counts with explicit errors. | Clear. Exact disjoint unions. |
| Circularity or an equivalent assumption | Clear. Witness tested against definitions. | Clear. No assumption of a low-ratio graph, attainment or equality at this configuration. | Clear. Uses the proved finite witness and the definition of the minimum. |
| Dropped exceptional sets | Inapplicable. Exhaustive enumeration. | Clear. Boundary terms bounded and empty intersections accounted for. | Clear. Every remainder included. |
| Finite checks extrapolated | Clear. Fixed finite LP only. | Clear. General transfer proved for arbitrary tolerances. | Clear. The order bound follows by construction. |
| Relaxed or averaged convergence substituted for actual objects | Clear. Exact geometric constraints and weak duality. | Clear. Compactness on fixed $H$ gives a finite choice of $R$, then a finite cube. | Clear. Actual point sets realize each upper bound. |

| Named pattern | Lemma 1 | Theorem 1 | Quarter and consequences |
| --- | --- | --- | --- |
| Model-class transport and entailment | Clear. Scaling and complete comparisons recover the defining LP. | Clear. Restriction, averaging and translations act on true colorings. | Clear. Unit-distance avoidance is exactly independence. No new axiom system is claimed. |
| Uniformity over infinite families | Inapplicable beyond the fixed graph. | Clear. One bound for finite $T$, then fixed $d,k$ before the cube grows. | Clear. Remainder depends on the fixed graph. Limsup precedes graph variation. |
| Extremal claims in their own units | Clear. Exact rational objective and strict gap, finite minimum exists. | Clear. Ratio controlled directly, no supremum assumed attained. | Clear. Attained integer minimum for fixed order and a limsup inequality only. |
| Consequence sentences | Clear. Bound exceeds four and both degrees checked. | Clear. Absolute approximation and the strict quarter gap follow separately. | Clear. One counterexample, all large orders, additive constant and reciprocal limsup proved separately. |
| Quantified hypotheses and inventory | Clear. Ordered coordinates, distinctness, masks, padding and full ranges checked. | Clear. Finite planar sets, isometry extensions, nonempty averaging sets and rational rank justified. | Clear. Positive orders and finite separated copies with isolated leftovers. |
| Composition inherits premises | Clear. Signed inequality consumes only genuine equalities. | Clear. Both finite interfaces verified with explicit source qualifications. | Clear. No unproved size, optimality or common graph for every tolerance is required. |
| Reproduction claims | Confirmed for the identified scripts and options with the path and bytecode qualifications above. | No separate computational assertion. Its numerical input was rerun. | No additional executable assertion. |
| Verifier quotations | Inapplicable. No other verdict supplied. | Inapplicable for the same reason. | Inapplicable. Standing text excluded. |
| Verdict names spelled out | Observed below. | Observed below. | Observed below. |
| Certified brackets and period-safe windows | Inapplicable. Integer and field arithmetic without iteration caps. | Inapplicable. Analytical limits. | Inapplicable. Exact bounds. |
| Harness with no failing input | Clear. Mask, metric, objective and strict-boundary failures observed. Altering a base entry would also fail the matrix check. | Inapplicable to the analytic transfer. | Inapplicable to the copy argument. |
| Cached gate | Clear. All distances, masks, maps and slacks regenerated from text. | No additional gate. | No additional gate. |

### Erdos-specific checklist

| Item | Finding across the chain |
| --- | --- |
| Quantifiers and scope | Clear. Absolute approximation is existential at each tolerance. The integer and remainder arguments give eventual failure and a limsup bound. |
| Circularity | Clear. The finite inequality precedes both transfer steps and the application. No target is assumed. |
| Model and convention changes | Clear. Common scaling, regularization, isometry extension and actual induced unions supply the transfers. |
| Finite and statistical overreach | Clear. Exhaustive finite checks support one graph. There is no statistical inference or pooling of correlated samples. |
| Uniformity | Clear. The boundary estimate covers all congruences on the fixed graph. The order of limits keeps graph-dependent constants fixed when needed. |
| Extremal conclusions | Clear. The finite minima exist, ratios are positive and the exact rational gap suffices. |
| Consequences and composition | Clear. The qualified counting argument and separated unions supply the links that the LP alone could not prove. |
| Computation | Clear. Exact field and integer arithmetic, complete ranges and nonzero control exits are documented above. |
| Reproduction | Confirmed with the stated invocation adjustments. Neither implementation used cached summaries. |
| Source and verdict fidelity | Confirmed within the frozen excerpts, with the literal source slips specified above. Upstream identity and prior verdicts were outside the read set. |

## Verdict and limits

**Lemma 1 and the finite calculation — refutation-failed.** The retained
certificate proves the strict geometric fractional lower bound on the
specified graph. It does not determine the optimum.

**Theorem 1 — refutation-failed.** The cited arguments give the requisite
finite constructions with the restrictions justified above. The absolute
approximation follows with the separated-copy step. The verdict does not
endorse the erroneous literal displays in [17].

**Quarter question and stated consequences — refutation-failed.** The
universal lower bound fails and the eventual strict failure and limsup
bound follow. No claim about a complete estimate, the smallest witness,
formal verification, grading or a tier is made.
