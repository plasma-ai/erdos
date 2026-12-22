---
name: problems/distance_problems/E0956/claims/evidence/verify/whole_claim/report
title: "Problem 956 — Unit distances between disjoint convex translates"
desc: |
  Review for Problem 956. The construction gives the lower bound for disjoint
  convex translates with distance measured between sets.
created: 2026-12-22T01:06:28Z
updated: 2026-12-22T01:06:28Z
---

# Problem 956 — Unit distances between disjoint convex translates

***

## Subject and independence

An independent mathematical reviewer (GPT-6) examined the complete written
argument for the order of growth of $h(n)$, counting unordered pairs at
Euclidean set distance one. The supplied Problem 956 `subject.md` was frozen
on 2026-12-22 at 00:54:37 UTC and examined on 2026-12-22 at 00:55:19 UTC.
The question occupies lines 5–24, the claim and scope lines 26–35, the upper
bound premise lines 37–44 and the proof lines 46–78. The independent checks
are given below. No code, data files or numerical tests enter the argument.

The reviewer worked in a fresh context, had no part in constructing either
proof and had not used either result in prior work on this assignment. The
entire allowed and actual reading consisted of `subject.md` and
`verification.md` in each of the two supplied collections, 956 and 1201w.
These are extraction labels and filenames. No repository path for the
reviewed text or separate source edition was supplied. Only the unchanged
956 extraction contributes mathematics here. There was no exposure to
author deliberations, prior judgments, other reviews, outside searches or
substantive communications about the proof.

## Restatement

For each positive integer $n$, maximize over choices of a compact convex
$C\subset\mathbb R^2$ and $n$ distinct translation vectors such that the
translates are pairwise disjoint. Count unordered pairs for which the
infimum of Euclidean distances between points of the two translates equals
one. The body can depend on $n$. The claim is that some absolute $A,B>0$
satisfy
$$
A n^{4/3}\le h(n)\le B n^{4/3}
$$
for every sufficiently large $n$. In particular, for each fixed
$0<c<1/3$ there exists $N(c)$ such that $h(n)>n^{1+c}$ for every
$n\ge N(c)$. This answers the requested existence question and determines
the growth order. The exact function, optimal constant and least threshold
are outside the claim.

## Weakest steps

### 1. The same body must realize every required distance

Fix an integer $m\ge2$. Write $W=m^{-2}$, $a=m^{-3}$, $b=m^{-6}/2$ and
$H=1+m^{-8}$. For $0\le s\le W$ take
$\gamma(s)=(s,H-s^2/2)$, $\nu(s)=(s,1)/\sqrt{1+s^2}$ and
$d(s)=\gamma(s)-\nu(s)$. The symmetric convex hull $D$ of the curve and
its negative is compact. Indeed, every convex combination in the plane
reduces to at most three points by eliminating coefficients along affine
dependences, so this hull is the continuous image of a compact parameter
space. For $C=D/2$, symmetry and convexity give $C-C=(D+D)/2=D$.
Even a requirement of interior would be met, since $d(0)$ and $d(W)$
are independent.

Set $q(s)=1-(1+s^2)^{-3/2}$. Differentiation gives $d'(s)=q(s)(1,-s)$.
Integration of $(3/2)(1+u)^{-5/2}$ from $0$ to $s^2$ bounds $q(s)$
between $0$ and $3s^2/2$, strictly positive for $s>0$. Starting at
$d(0)=(0,W^4)$ gives
$$
0\le d_x(s)\le s^3/2,\qquad W^4-3s^4/8\le d_y(s)\le W^4.
$$
In particular $d_y(s)\ge5W^4/8>0$. The two upper bounds relative to the
grid spacings are at most $1/(2m^3)$ and $2/m^2$, both strictly below
one even at $m=2$. The same absolute bounds hold on the whole hull.

For fixed $t\in[0,W]$ the projected derivative is
$q(s)(t-s)/\sqrt{1+t^2}$. Its sign gives the maximum on the curve at
$t$, including the one-sided cases $t=0,W$. The vanishing derivative at
zero causes no reversal. The original projections are positive, so
reflection and convexification cannot increase the maximum. Consequently
for every $z\in D$,
$$
\|\gamma(t)-z\|^2
=1+2\nu(t)\cdot(d(t)-z)+\|d(t)-z\|^2\ge1,
$$
with equality at $z=d(t)$. Thus the entire hull, including every chord,
stays outside the open unit ball about $\gamma(t)$.

### 2. Disjointness and counting

For $v=y-x$, the distance of $C+x$ and $C+y$ is
$\inf_{u\in C-C}\|v-u\|$, by subtracting their points. Intersection is
equivalent to $v\in C-C$. A nonzero same-layer difference has an absolute
coordinate at least $a$ or $b$ in its respective direction, outside $D$.
For layers separated by $H$, the least vertical gap is
$H-(2m^2-1)b=b+1+m^{-8}-m^{-4}>b$. Thus the two grids each have
$(2m)(2m^2)=4m^3$ different centers and all translates are disjoint.

Choose lower indices $0\le i<m$, $m^2\le j<2m^2$ and an integer
$1\le l\le m$. The upper indices satisfy
$1\le i+l\le2m-1$ and $0\le j-l^2\le2m^2-2$. In particular the corner
$j=m^2,l=m$ reaches row zero. The displacement is
$(la,H-l^2b)=\gamma(la)$ since $b=a^2/2$ and $la\le ma=W$.
An unordered pair recovers its lower point by height and then $l$ by
horizontal separation. The $m\cdot m^2\cdot m=m^4$ choices are distinct
pairs, even when they repeat a displacement.

### 3. From the grid sizes to every large integer

At $n\ge64$, $x=(n/8)^{1/3}\ge2$ and $m=\lfloor x\rfloor$ satisfies
$2\le m$, $x/2\le m\le x$. This leaves room for all $8m^3$ translates.
Outside any finite union of closed disks of radius $2+\operatorname{diam}C$
there is another center. Each added translate has distance greater than
two from all earlier ones by the triangle inequality. Therefore
$$
h(n)\ge m^4\ge x^4/16=n^{4/3}/256.
$$
The quotient by $n^{1+c}$ is at least $n^{1/3-c}/256$, tending to
infinity for every fixed $c<1/3$. This yields the strict inequality with
a threshold that can depend on $c$.

## Strongest attack — dependence of the upper bound on the body

A bound with a constant or starting index depending on $C$ could fail
after maximization over $C$. The stated upper premise has to be read
uniformly. I checked this possible failure independently by the following
plane drawing argument, including the case of flat sides.

For arbitrary nonempty compact convex $C$ put $D=C-C$ and
$K=D+\overline B(0,1)$. Distinct centers have differences outside $D$.
A unit pair corresponds exactly to $y\in x+\partial K$. Indeed a point
of distance less than one from $D$ is interior to $K$, and at distance
one the vector from a nearest point of $D$ is a supporting unit normal,
by minimizing the squared distance along each segment in $D$.
Also $K=-K$.

**Common incidences.** Each straight segment on $\partial K$ is contained
in an exposed face, a translate of a face of $D$ because the disk has
singleton faces. Such a segment contains at most two centers. Among three,
an adjacent gap would be at most half the segment length. Its vector lies
in $D$ since half the difference of the two face endpoints lies in $D$
by central symmetry and convexity.

Two distinct translates of $\partial K$ have at most six centers in
common. Rotate their displacement horizontal, of length $v>0$. At each
of the two extreme heights the common set is a segment, a point or empty.
At intermediate heights write the horizontal slice of $K$ as
$[a(s),b(s)]$. Its left endpoint is convex and its right endpoint concave
as functions of height. A common point requires $b(s)-a(s)=v$, and is
then unique at that height. This level of a concave width function is at
most two isolated heights or an interval of maxima. In the interval case
both endpoints are affine there because their difference is constant, so
the common points lie on a single boundary segment. This gives at most
two more centers. By symmetry the same bound limits the number of curves
$x+\partial K$ through any fixed pair of centers.

**Drawing the incidences.** Let $T$ be the total incidence count, twice
the number of unit pairs. On each curve join its incident centers in
boundary order as a path. There are at least $T-n$ edges with
multiplicity. Keeping one copy per pair leaves a simple graph with at
least $(T-n)/6$ edges.

To bound crossings despite coincident boundary segments, surround the
centers with disjoint small disks. On each curve choose disjoint open
arcs about its incident centers. By compactness the disks can be made
so small that a curve visits a disk only in the designated arc and misses
disks for nonincidences. These exclusions persist under sufficiently small
translations of the curves, which still enter the disks of half the radii.

Translate each curve by such a small amount so that no pair displacement
is parallel to a flat side or belongs to $\partial(2K)$. This is possible
successively. Flat sides have only countably many directions since their
relative interiors are disjoint open arcs. Along a line in another
direction each forbidden parallel line excludes at most one choice and
each forbidden translated boundary at most two. Now each pair of curves
meets at most twice by the slice argument. The extreme slices have zero
width and the maximum width is the central chord length by symmetry, so
a level at the maximum would put the displacement on $\partial(2K)$.

Choose each disk radius between half and full size to miss all the finitely
many curve intersections on its circumference. Replace each curve from
first entrance to last exit in its designated arc by the two radii to the
original center. Visits remain in the correct order, and distinct radii
meet only at their common vertex. Outside the disks at most $2\binom n2$
pairwise intersections remain. Local separation of ties costs at most one
crossing per pair at each meeting, by reconnecting the strands as chords
in a small neighborhood. Thus this same graph has crossing number at most
$n^2$.

**Uniform count.** In a drawing with fewest crossings adjacent edges do
not cross. Swapping their portions from the common endpoint to a crossing
and smoothing there removes that crossing without adding any, erasing
loops if necessary. Keep each vertex independently with probability $p$
and retain the induced edges. If there are $E$ edges originally, deleting
at most one edge per surviving crossing and applying the planar bound of
three times the vertex count gives
$p^2 E\le 3pn+p^4 n^2$ in expectation. The fourth power uses four
distinct endpoints. Taking $p=n^{-1/3}$ gives $E\le4n^{4/3}$ and hence
$T\le n+24n^{4/3}$. This bound has no shape parameter. It also covers
point and segment bodies. Empty translates contribute no unit distances
if admitted with distance $+\infty$.

## Premises and ledger

- The sole external mathematical premise in the supplied proof is an
  absolute $O(n^{4/3})$ upper bound for the number of distance-one pairs
  among $n$ pairwise disjoint translates of one compact convex planar set.
  The source given is Erdős and Pach, *Variations on the theme of repeated
  distances*, Combinatorica 10 (1990), no. 3, pp. 261–269. No narrower
  primary locator was supplied. The stated secondary locators are Valtr's
  2005 Oberwolfach abstract, Theorem 1, and Chojecki's *Unit distances
  between disjoint convex translates*, 27 April 2026, Theorem 2. The
  hypothesis is exactly the admissibility condition in the maximum.
  I checked the supplied statement and independently derived the needed
  uniform estimate above. The original publications and their proofs were
  unread, so the attributions and exact source wording remain unverified.
- The last note's Theorem 1 and Corollary 1 identify the construction,
  and Remark 1 credits the grid. I checked the complete reconstruction
  directly. Neither this attribution nor any result about the grid is
  needed as an assumption.
- Reading the formulation, construction, padding and consequences yields
  no consumed native claim or ledger row. There is no pending dependency,
  stale standing to resolve, or order of acceptance between the two
  subjects. No live ledger was supplied or needed for a native premise.

## Checklist

- **Quantifiers and scope — satisfied.** Padding covers every $n\ge64$.
  There is no almost-all step, exceptional set or density inference.
- **Circularity — absent.** The construction assumes neither bound.
  The independent upper estimate uses only geometric and planar counting
  facts. No induction assumes termination.
- **Model and conventions — satisfied.** The difference set exactly tests
  intersection and gives the Euclidean infimum. The drawing counts actual
  incidences. Its perturbation preserves the graph. No unproved transfer
  from an averaged model or classification of axiom systems occurs.
- **Finite and statistical overreach — absent.** All parameter estimates
  are symbolic. Independent vertex sampling is an exact expectation
  argument using linearity, with no independence assumed between crossing
  events or between repeated grid distances.
- **Uniformity — satisfied.** The lower constant and the independent
  upper estimate are absolute across bodies and sizes. Only the strict
  power comparison uses $c$ in the threshold.
- **Extremal conclusions — satisfied.** The attainable counts form a
  nonempty subset of the integers from zero to $\binom n2$ since widely
  spaced points are admissible. A maximum therefore exists. The unit
  infimum has an explicit witness at $d(t)$ and the estimate counts
  unordered pairs. No sharp constant is inferred.
- **Consequences and composition — satisfied.** Compactness, realizable
  grid sizes, disjointness, actual unit distance and pair injectivity all
  hold simultaneously for one $C$ per $n$. The strict growth assertion
  follows from the displayed ratio. Both bounds are uniform.
- **Computation — inapplicable.** There are no numerical enclosures,
  stopping caps, periodic windows, test programs or failure exits.
- **Reproduction — inapplicable to software.** No rerun claim, cached
  gate, computational batch or test harness is used. The derivations
  above give the checks in full.
- **Source and verdict fidelity — limited to the extracts.** The precise
  upper estimate required was checked independently. Comparison to the
  publications remains outside this review. There is no prior verifier
  quotation or ruling to assess.

## Verdict

**refutation-failed** for the stated order of growth and the eventual
strict inequality. The uniformity attack failed even allowing flat sides
and variation of the body with $n$. The review establishes no exact formula
for $h(n)$ and does not authenticate the bibliographic claims.
