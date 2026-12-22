---
name: problems/additive_combinatorics/E0197/claims/evidence/verify/whole_claim/report
title: "Adversarial review of the written negative answer to Problem 197"
desc: |
  The reviewer reported refutation-failed for the written negative answer,
  including the finite-part case on 22 December 2026.
created: 2026-12-22T05:17:08Z
updated: 2026-12-22T05:17:08Z
---

# Adversarial review of the written negative answer to Problem 197

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer, GPT-6. Examination on
2026-12-22 UTC, with the full read set examined by 05:05:55 UTC. The local
statement freeze is 2026-12-22 04:52:30 UTC. The subject is the Statement in
`wiki/problems/additive_combinatorics/E0197/_index.md` and the mathematical
assertion in the Claim in
`wiki/problems/additive_combinatorics/E0197/claims/2026_12_03_humanfia.md`, as
extracted in `subject.md`. It includes the transfer to positive integers and
the finite-part case. I tested the opening argument and §§1–11 of
[the written proof](https://github.com/humanfia/math/blob/439eca295b9a8da3349bdc804287835b93d629f2/erdos/erdos_197/reference/proof.md)
together with the
[mathematical corrections](https://github.com/humanfia/math/blob/439eca295b9a8da3349bdc804287835b93d629f2/erdos/erdos_197/reference/corrections.md)
in the fixed 3 December 2026 edition. Section and equation references below use
that edition.

**Isolation and coverage.** I had a fresh review assignment to find an error,
unsupported deduction or counterexample. I had no role in producing the
argument and no author working context, other assessments, suggestions outside
the assigned text or outside search exposure. The allowed and actual
mathematical read set was the unchanged frozen extraction in `subject.md`,
`proof.md` and `corrections.md`, with `verification.md` as the review contract.
I read the supplied text, including the mathematical notes, directly. The links
identify the edition. I did not consult the live project, build or inspect
formal code, or rely on a report of its success. The independent derivations
and tests are in this report. There are no computational inputs, independent
programs or rerun steps.

## Restatement

For every partition of the nonnegative integers into two infinite sets and
every pair of bijections from the nonnegative integers onto the respective
parts, at least one sequence has indices $i<j<k$ with $a_i+a_k=2a_j$ in that
sequence. The three entries are distinct, so this includes both increasing and
decreasing order and imposes no spacing condition on the indices. Translating
every entry by one gives the equivalent positive-integer version. If a finite
part is permitted with any finite ordering, the other part alone still forces
the same conclusion. There is no density or regularity hypothesis on either
input sequence.

## Checklist

- **Quantifiers and scope.** Satisfied. All enumerations are covered. The
  uniform proportions used below are lower limits, with a common positive lower
  bound. The proof needs no simultaneous starting scale for all enumerations or
  moduli. Null sets stay within the laws in which they were proved, with the
  transfers detailed below. No almost-everywhere conclusion was substituted for
  an assertion about each integer.
- **Circularity and termination.** Satisfied. The first-record argument uses a
  well-ordered enumeration. The odd-radius induction descends by two. The
  interval transfers in §6 either reach zero or decrease the positive fraction
  by a fixed amount on the specified steps. The maximal-model construction uses
  a diagonal limit, without assuming that an improving chain stops. I found no
  use of the conclusion as a premise.
- **Model and convention changes, including model-class transport.** Satisfied.
  There is no axiom-system classification. I checked entailment from the actual
  sequences to a full limit, to the selected factors and back to actual entries
  where needed. An arbitrary conditional law over a smaller phase group need
  not satisfy the full progression rule. The proof uses full realizations
  there.
- **Finite and statistical overreach.** Satisfied. No sampling inference or
  assumption of independence of correlated observations is used. The four-point
  argument is a positive-measure argument. The grid alternative integrates an
  exact inequality. The invariant average is an identity for a probability law.
  The finite tests in §4 are applied to arbitrarily long intervals by an
  explicit count.
- **Uniformity, exceptional sets and density.** Satisfied. The approximation in
  (1) controls the entire frequency supremum. The congruence estimates
  differentiate along a countable filtration. The nonuniform sizes of the
  offsets and the starts of cofinite sets do not enter the error constant. All
  necessary field selections can be made countably. I checked changes of
  variables for the diagonal tests, including finite-index images.
- **Extremal claims in their own units.** Satisfied. The supremum in §6 is a
  ratio and is only approached. The maximum in §7 concerns the sum of four Haar
  measures and is realized by an upper bound for the countable chain. The
  half-arc and logarithmic equalities are audited in support measure and
  logarithmic measure respectively. The invariant probability is selected by
  nested compact faces. There is no asserted optimal numerical density.
- **Consequences and composition, including carried hypotheses.** Satisfied. I
  checked the finite-part consequence, both sign patterns and both starting
  colours in §4, the positive joint stability used in §§9 and 11, and all three
  terminal residue cases. The proof requires a fixed enumeration for
  descendants and a varying array only for the uniform lower bound. It supplies
  both. The notes do not by themselves provide the marked tests or the final
  obstruction.
- **Computation and reproduction.** Inapplicable. There is no numerical
  enclosure, iteration cap, phase window in numerical data, testing harness,
  claimed check count, cached gate or reproducibility claim in the written
  subject. The finite constants and coverage inequalities are derived below.
- **Source and verdict fidelity.** Satisfied for the mathematical claim and
  written argument. Neither formal verification nor a characterization of a
  previous verifier's ruling is in scope. No such ruling is used. Verdict words
  are given in full.

## Weakest steps and strongest attack

I selected three steps where a false inference could persist even if each
individual bound looked plausible.

### 1. The two-rank obstruction and the integer error budget (§4)

**Strongest attack.** A joint identity for independent phases need not hold on
the graph of a fixed reflection. A rank-bin failure could also be concentrated
in a fine subcell. Finally, walking backwards could silently change the sample
denominator. I tried to make the marked positions exhaust a sparse transition
region by exploiting all three possibilities.

First choose the type sets from the two rank laws. Each law on the hypothesized
positive-measure residue domain is atomless, since every such residue
contributes positive integrated colour mass by §3. A positive mass of agreeing
strict comparisons gives a pair increasing in both colours after swapping if
necessary. Otherwise almost every independent triple, sorted by the first rank,
is strictly reversed in the second. Countably many separated rational bins
isolate one positive-measure configuration. For an endpoint $s$ of any role,
both reference signs between $l$ and $2l-s$ occur on positive measure within
the type, almost surely. Indeed, four equally spaced points in a
positive-measure exceptional set exist on positive product measure by small
translations. The two outside points used as anchors force contradictory weak
orders on the inner pair unless it ties. The maps to each outside point and its
neighbouring midpoint and to the middle pair have determinant $\pm1$. Ties have
product measure zero. Finitely many choices of references and smaller bins may
therefore be made at density points. The same is true of finite intersections
of the constraints at any repeated point.

Take $L$ compactly inside $(a,b/4)$ with endpoint ratio greater than two,
possible because $b>8a$. Fix a tolerance before taking a factorial modulus $M$
with bad fraction at most that tolerance in each specified cell. At each
required moving coset, restricting to good residues leaves positive conditional
Haar measure. For agreeing types the two instances of (3) force complementary
colour-0 weights. For reversed types let $u,z$ be the first and last weights,
$h,k$ the two intermediate ones. The four tests give

$$
u\le1-h\le z\le1-k\le u.
$$

With independent samples conditional on $x,q$, these equalities imply that each
weight is a constant on its corresponding good set almost surely. For example,
the variance of the sum of two independent weights is the sum of their
variances. This removes the possible dependence on the choice within each such
set. For the second edge the middle coset is $2q$, with Haar law. One can
condition on that coset, or lift a graph sample by a Haar conditional preimage
$q$. Each single affine marginal is absolutely continuous in the relevant layer
and coset law. This is what permits the graph substitution.

Here is a direct way to see the smaller bound in the written argument. Keep the
original input in $L$ and in its entire residue cell. Take any subsequential
joint limit of the input coordinates and both actual output colours and ranks.
Each output map of slope $s=2^k$ is invertible from the input space onto its
image, with real Jacobian $s$ and phase image of index $s$. Thus its
conditional law **given the input** is the label kernel at the image, by
pushforward and inversion. The output has uniform ordinary residue in a cell
modulo $sM$. Its bad proportion is at most $s\eta$, even if all the bad mass of
the original coarse cell lies in this subcell. On both good outputs the tested
colour cannot occur twice, by fixed-anchor avoidance and the strict type gap.
Since the two marginal probabilities of that colour sum to one, the other
colour cannot occur twice either. The same-colour event is a discrete colour
event, so its limiting probability is at most $3s\eta\le6\eta$ for an edge of
slopes $s,2s$, $s\le2$. This argument tests goodness in the limit only. A
specified-colour bin miss on a single output has limiting upper bound $s\eta$
by the same marginal calculation. Rank-bin boundaries have measure zero even
after these restrictions.

The notes' separate accounting also suffices. Charge the two Haar losses
$s\eta+2s\eta$ and twice the two separate empirical bin losses
$2(s\eta+2s\eta)$. This gives $9s\eta\le18\eta$. I use this larger allowance
below. If an edge is traversed backwards, its equality-of-colours failure is
literally the same subset of the original inputs. A comparison of two paths
meeting at a common image uses each edge with its own forward slopes on this
original sample. There is no division by the density of a set reached on the
outward path.

I checked the construction of the paths as follows.

- Put $c>0$ equal to a common lower bound from §3 for the annulus of ratio
  three, and $D=\lceil3/c\rceil$. Every allowed progression-coordinate anchor
  set has lower density at least $2c/3$ by using $[Y/3,Y]$, and it meets every
  residue class. Its differences generate the integers, since a proper nonzero
  generated subgroup would confine the original set to a single residue. In a
  shortest difference path of length $d$, translates of that set by the even
  vertices are disjoint. Any intersection would shorten the path. Thus
  $(\lfloor d/2\rfloor+1)2c/3\le1$, giving the asserted bound $D$.
- For agreeing orders, anchors $f,f+2h$ give a common image of inputs $n,n+h$.
  Both colours are allowed and $f$ may be taken sufficiently large in the
  required progression. For reversed orders, two-step outputs are $4n-2f-g$. In
  one initial cell, varying $g,g'$ in a fixed progression modulo $4M$ yields
  every required within-cell displacement as a sum of at most $D$ displacements
  $(g'-g)/4$. Each uses four edges. Between cells choose $f,f'$ leading to
  $w_*$, then $g$ leading to $r_*$. For desired shift $h$, the congruence
  $g'\equiv2f+g+4h-2f'\pmod{4M}$ forces the correct final cell and gives a
  shift congruent to $h\bmod M$. Four edges suffice before the within-cell
  adjustment.
- For output $2n+\beta$, choose $f\equiv-\beta\bmod 2M$. For $4n+\beta$ choose
  the first anchor via $w_*$ and $g\equiv-\beta-2f\bmod 4M$. The starting
  corrections $(\beta+f)/2$ and $(\beta+2f+g)/4$ respectively are multiples of
  $M$. The final cells follow from those output equations. In the reversed case
  the four directed edges $r\to w,w\to r,r\to v,v\to r$ require colours
  $0,1,1,0$. Every required anchor exists by the fixed progression result, even
  after specifying these congruences. A safe cost per affine identity is
  $F\eta$ with $F=18(4D+6)$.
- Actual tested endpoints can themselves be exceptional. For an endpoint
  $2^k n+\alpha$, the auxiliary midpoint $2^k l+\beta$ and other endpoint
  $2^k(2l-n)+2\beta-\alpha$ form the exact progression. At a source the
  midpoint is later than the other reference, hence later than the tested
  endpoint if all are the tested colour. At a target it is earlier. The ordered
  midpoint bins across the edge then force the exact strict order between its
  endpoints. Coincident reference entries would violate the disjoint bins. The
  indices $l,2l-n$ here are in the original cell, and in divided coordinates
  the pair is $l',2l'-m$. It needs the reference colour for even $k$ and its
  opposite for odd $k$. A pair of each colour outside the marks therefore
  supplies all roles using the same base $m$, including displaced tests.
- Starting at colour $C$ and supposing a change after $Md$, in the agreeing
  case use coincident images with last anchor $f+2Md$ of colour $1-C$. The
  common target cannot take either colour. In the reversed case the input
  supposed to be 0 uses $w$ and then $r$, the one supposed to be 1 uses $v$ and
  then $r$. A same-colour target on a tested edge violates the exact comparison
  against its fixed anchor. Thus both steps flip and the common output inherits
  both starting colours. The last anchor is $2f+g-2f'+4Md$ with its required
  colour. This works for **each** assignment of 0 and 1 to the earlier and
  later inputs. The resulting $B_C$ in the positive $d$-coordinate contains the
  allowed colour on a whole progression tail. A fixed initial truncation or
  translation changes no lower bound. The opening argument on that tail gives
  consecutive entries.
- With $\alpha=c/3$, the minimum of $|B_C\cap[1,n]|-\alpha n$ exists by growth
  to infinity. The next integer $b$ belongs to the set and the following $t$
  positions contain at least $\alpha t-1$ entries. The set $V$ of §4 contains 0
  and 1, has prefix density at least $c/6$ and $V+a+b\subset2B_C$ for a
  consecutive pair $a,a+1$. Filling each gap of a set containing 0 by a
  translated positive prefix of $V$ multiplies the unfilled fraction by at most
  $1-c/6$, including the last gap. For $h$ with $(1-c/6)^h<1/2$, each prefix of
  $hV$ including 0 meets its reflection. Hence $2hV$ is all nonnegative
  integers and $k_0B_C$ is cofinite for $k_0=4h$. The two path sums can differ
  by one in either orientation. Their sizes need no uniform bound.

Across the two orientations there are at most $4k_0$ displacements, four edges
per displacement, two roles per edge and two forms per role. The number of
reference forms is at most $64k_0$. Each costs $F\eta+4\eta$. Charge **both**
entries of an internal transition by twice the cost of the $M$-translation.
Consequently one can use

$$
K=64k_0(F+4)+2F,\qquad
0<\eta<\min\{1,\delta_0/(3K),c_L/(5K)\},\quad \delta_0=1/512,
$$

where $c_L>0$ is a uniform lower proportion on $L$ in the divided coordinate.
This choice precedes $M$. Only then fix the finitely many paths and offsets and
let the sample size tend to infinity. The margins of $L,2L,4L$ inside $I$
absorb all fixed offsets. All anchors precede the growing source entries. The
limit superior bound and $|J_j|\to\infty$ give the strict interior-window test
$3|E_j|/\delta_0+32<|J_j|$ eventually.

For clarity I checked the count even for runs against the ends of a
subinterval. If a reference pair of colour $C$ exists everywhere there and $C$
occurs, each opposite run of length $h$ meets an internal transition. At the
left entry of that transition at least $(h-1)/2$ possible pairs lie wholly in
the run. All hit a mark or else both colours have pairs and the transition is
impossible. Each mark accounts for at most two choices and the run contains at
least one mark. Thus $h\le4e+1\le5e$ for $e$ marks in the run. The
decreasing-length disjoint selection of intervals of high error density covers
all bad centres after triple expansion. An eligible interior centre therefore
exists and has a mark-free constant block of length 16. In a block of length
$h\ge16$, extending by at most $\lfloor h/4\rfloor$ each way leaves at least
$h/4$ integral candidate midpoints for every new index. Indeed after
translating the block to $[0,h-1]$ the intersection with $[m/2,(m+h-1)/2]$ has
length at least $3h/8-1/2$. At most $12\delta_0h<h/4$ choices are lost. The run
bound and the centre's error bound reestablish the $6\delta_0 h$ omission
estimate at the new length. Growth reaches the entire interval. One colour has
fraction at most $5|E_j|/|J_j|$, eventually below $c_L$. This defeats the
concentration attack.

### 2. The linked-section argument (§6)

I tried to let nearly maximal intervals drift to very different scales in the
two sections, leaving no common band for a comparison. Here is my derivation
ruling that out.

Pure full-phase intervals have constant rank by §2. On an ordinary pure
interval, §5 makes the rank common on each layer almost everywhere, and
full-phase constancy identifies these ranks over the interval by Fubini.
Positive rational subintervals select the needed fields, which have atomless
laws over residues because they have positive integrated colour mass. For a
competing anchor near an endpoint of the rank component, the tied rule forbids
simultaneous support at the two references inside it. On ordinary sections
average over the connected midpoint for a generic competing anchor phase.
Doubling on the connected fibre preserves Haar. Vanishing product and weights
in $[0,1]$ imply (7). Exhaustion by compact interior strips and anchors
approaching a finite positive boundary give opposite purity on the stated
reflections. Two pure references extend the component through the positive part
of $2I-I$.

Assume neither tested rank stabilizes at zero. A pure interval in the untested
colour transfers by $f+g\ge1$. Thus $1<P\le2$, since reaching ratio two extends
a tested component to zero. Take $b/a\to P$, $u/a\to\tau\in[0,2-P]$ for pure
intervals and their component starts. For $u+v\le2a$, the entire reflection at
$v$ fits, increasing the ratio by $(b/a-1)v/(2a-v)$, bounded below away from
zero since $v\ge 2b-a$. For $u+v\ge2b$ reflect at $u$ instead. The increase
with $u$ replacing $v$ is bounded below if $\tau>0$. This covers $v=\infty$
too. In the intervening case the clipped strips give

$$
(2b-v)/u\le P,\qquad v/(2a-u)\le P.
$$

For positive $\tau$ both saturate in the limit and $v/a\to P(2-\tau)$. For
$\tau=0$ the lower bound or the full-reflection case gives $\liminf v/a\ge 2P$.
Two near-optimal intervals in the same component at comparable scales with one
positive fraction have equal asymptotic starts by $v+Pu=2b+o(a)$.

Transfer the left strip and then the new right strip back. If both fractions
are positive and $\tau^+\ge\tau-\epsilon$ for the stated small fixed
$\epsilon$, the returned start factor $\lambda=\tau(2-\tau^+)$ lies strictly
between $\tau$ and $2-\tau$. Indeed
$2-\tau-\lambda\ge(1-\tau)(2-\tau)-\tau\epsilon>0$. The returned right endpoint
is strictly below the component limit. Inside that component the rank must
agree, so $\lambda=1$. This requires $\tau-\tau^+=(1-\tau)^2/\tau\ge(P-1)^2$,
impossible. Repeated left transfers therefore reach zero fraction in finitely
many steps. For $P=2$ the initial fraction is zero.

For the first zero-fraction family in $f$, choose valid anchors $c_j=o(a_j)$
near the left boundaries. Its shifted halves give a family in $g$ at relative
scale $1/2$. If a family in $g$ has relative scale $d_j/a_j\to r\in(0,1/2]$ and
positive fraction $\tau$, transfer its two strips to $f$. Their starts in units
of $a_j$ tend to $r\tau,r(2-\tau)$. Those strips, their shifted halves and the
shifted double of the first have upper limits at most $P$ and positive lower
limits, within the first component. Applying (7) in $f$ and transferring back
allows factors $\tau/2,2\tau$ in $g$. After a step of factor $2\tau$, halving
the new right strip returns the factor $\tau(2-\tau^+)$ relative to the
previous start. The same containment argument forces the fraction down by more
than $\epsilon$ if positive. Take $m+2$ halving steps first, with
$m>1/\epsilon$, then at most $m$ doubling steps. The scale always stays within
the bound, and any finite product before a zero fraction is positive. This
yields a second zero-fraction family with comparable scale.

Choose $c'_j=o(d_j)$ distinct from $c_j$, using the positive measure of
eligible anchors. On the stated common band start above four times the sum of
the anchors and left boundaries, still $o(d_j)$. At $y=(z+c'_j)/2$, put
$z'=z+c'_j-c_j$. Then

$$
 f(z')\le1-f(y)\le g(y),\qquad
 g(z)\le1-g(y)\le1-f(z')\le g(z').
$$

The upper end $3Pd_j/2$ keeps all arguments inside the required components. For
positive shift, the zero interval of $g$ extends left. For negative shift, the
one interval extends left. Both seed lengths dominate the nonzero shift. For
each fixed $j$ finite overlapping translates reach the lower cutoff, so null
exceptions cannot block the extension. This exceeds the ratio bound.

The extra full-section conclusion also follows. If support is dense in measure
and one positive level has competition, a density point supplies a level
component by convolution. Just inside an interior boundary choose a short band
separated from it, and choose competing anchors much closer on the outside.
Reflection about the positive-measure level in that band gives a nonempty open
region inside the component, devoid of the level by the tied rule and of other
levels by definition. This contradicts density. Therefore failure of stability
supplies opposite pure intervals arbitrarily near zero. The complementary
weights at the same phase now meet the linked hypothesis.

### 3. Persistence through descendants and the final factor test (§§7, 11)

I attacked the use of a weak projected law as though it retained pointwise
ranks and half-arcs. Projection can genuinely mix different ranks. Two distinct
arguments prevent that mixing where it matters.

For fixed $\lambda$, multiplying the base density by
$\lambda^{-1}e^{x-x/\lambda}$ and rescaling changes the real marginal back to
the same exponential law. At large $x$ the multiplier can grow, but the
resulting tail on the old axis is exactly $e^{-T/\lambda}$ beyond $T$,
uniformly over laws. There is equally a uniform small initial segment. The new
rank cumulative is **unnormalized within the colour**, mapping its old interval
onto the new interval of total colour mass. Equivalence of measures gives
continuity and strict increase on occupied intervals. By bracketing with a
finite mesh of small limiting rank masses, weak convergence gives uniform
cumulative convergence. These observations give continuity and composition of
the dilations, including the empty-colour case. They hold on the compact space
defined by the marginal conditions. Compactness of deterministic rank graphs is
unnecessary.

For an empirical row at fixed $\lambda$, summing the reweighted entries through
the old rank differs from the new preceding sum by at most $1/(\lambda N_j)$.
To realize a chosen accumulation law, first prescribe a sequence of fixed
dyadic factors tending to zero along which it is approached. On row $i$ take
the old sample sufficiently late for growing new scale, the first $i$ law and
shift tests, and divergence greater than $i$ on the new scale for the first $i$
nonrelations. A relation of drift zero stays so after shrinking. This order is
essential. Merely multiplying an arbitrary divergent sequence by vanishing
factors would be invalid. Exact retention now follows from §1. Projection
commutes with dilation because the rank marginal after reweighting uses only
real coordinate, colour and rank. Closed two-sided invariance of the
accumulation set therefore gives transitivity.

For a near-zero stable field $R$ on a domain of nonabsent old phases, let $F_j$
be the cumulative maps on a realizing sequence. Extract a monotone limit $F$ at
its continuity points by diagonal convergence at rational arguments and
squeezing. Positive support on the domain implies that $R$ has no atoms under
restricted Haar, so $F_j(R)\to F(R)$ almost everywhere. On any bounded new band
the old coordinate eventually lies in the stable interval for almost every
phase. Integrate the bounded distance of the new rank from $F(R)$ in this
colour over this domain. The preceding facts give limit zero. This test passes
to the weak limit by continuous approximation in phase of the domain indicator
and $F(R)$, with errors bounded by the common base marginal. The same test of
total mass handles absence. Countably many bands suffice. Zero mass or
concentration on a fixed graph lifts to the entire descendant by disintegration
and nonnegativity. This is stronger than stability separately on each lift. For
a common tail in a recurrent projected law the identical argument uses growing
dilations, a rational tail cutoff depending on residue and positive tail
support. The returning law itself has the global rank, agreeing with the tail.

The four domains increase under pullback. A chain approaching each reachable
supremum has a common descendant as follows. Identify the duals along the
chosen projections. In their countable union enumerate all combinations, the
limiting shift tests and determining continuous tests for each earlier factor.
Tests on a subgroup extend to the ambient product or may be approximated by
cylinder polynomials. On row $i$ enforce every available one of the first $i$
tests and the corresponding $1/i,i$ relation and nonrelation thresholds, using
**adjusted** representatives of that row. Rational constants remain exact. Each
requirement holds eventually at arbitrarily high precision. After full
extraction the union injects in the new dual and each earlier marginal is a
limit of laws in the corresponding closed accumulation set. Thus the sum of the
four domain measures is bounded below by every chain value and above by every
reachable supremum of the chain. The common limit attains maximality. Equality
of sums forces equality of each nested domain modulo null sets. Applying
near-zero promotion to any further descendant gives near-zero equals global in
each maximal model.

At the last one-common-rank case, let $G'\to G$ realize the retained marginal,
$K=(G')^0$, $B$ the projection kernel and $L=(\ker\gamma|_K)^0$ for the
half-arc character in the other colour $D$. The ordinary torsion is retained,
hence $B\subset K$. The quotient dual defining $B$ is torsion-free. If a
multiple of a character is retained, divide there and subtract to obtain
torsion, which is retained too. Thus $B$ is connected. On a supported half-arc
the rank is invariant under $L$. Along any of a countable dense generating
family of lines in $L$ the angle is fixed, so full support along the line and
§2 force constancy almost everywhere. Translation continuity gives invariance
under the closure. All possible characters form a countable set, so the line
tests can be arranged in advance.

The dual of $K/L$ consists of characters with some positive multiple in
$\mathbb Z\gamma$. If $\gamma(B)\ne0$, it is the whole circle and no nonzero
such character vanishes on $B$. Hence $B$ projects onto $K/L$. Every retained
phase would then have, almost surely, the whole fibre law in that factor,
including $D$-mass one half and a nonconstant rank conditional on $D$. But
positive joint stability in the old model gives positive conditional Haar
measure of old stable phases on almost every residue. The graph test above
makes the descendant absent or of a single retained rank there. Fubini gives
the contradiction at almost every layer. Thus the half-arc character descends.
This argument does not assume arbitrary half-arcs are visible in a marginal.

Finally the fixed-shift subgroup projects onto the old one by preservation of
$\delta$ and compactness. Conditional independent phase samples over the larger
moving cosets project to a product depending only on $q,2q$ in the retained
quotient. Mixtures over the lifts keep that product, also with the two ordinary
residues specified. At increasing common ranks, (3) and the two means of one
half force sum one almost surely. Independence gives zero variance of each
indicator. For almost every two source residues there is positive measure of
common later targets by atomlessness, so the source constants coincide across
them. Their measurable average $g(P,x,q)$ is a common value. The target
likewise equals $g(P,2x,2q)$ by nonsingularity, and the two add to one.
Constancy along $H\cap G^0$ forces the nonzero first character of a half-arc to
annihilate this subgroup. On $Q$ the coefficients of modulus $1/\pi$ occur only
at the defining character and its negative. Pullback by doubling thus gives
$\gamma_x=\pm2\gamma_{2x}$. On a fixed dense flow this means
$w(P,2x,s)=2w(P,x,s)$. Width is measurable from the retained indicator and also
satisfies $w(D_2P,x,s)=w(P,2x,s)$. On the normalized product probability of §11
a finite positive variable cannot have the law of twice itself. For every $t>0$
the probabilities of exceeding $2^nt$ would stay equal to that of exceeding $t$
and tend to zero. This completes the factor test.

## Remaining deductions and attempted counterexamples

### Actual order, extraction and the count (§§1–2)

In a monochromatic numerical progression of distinct entries the midpoint must
precede both endpoints or follow both. For an affine tail, take its first
enumerated term $a$ and the first later term $n>a$. Then $2n-a>n$ belongs to
the tail and would have to precede $n$, impossible. A finite part leaves such a
tail and the induced subsequence is still a bijective enumeration. The same
applies after restricting to any infinite arithmetic progression. Neither
restricted colour can therefore be finite. If neither has consecutive entries
the colours alternate, giving two affine tails. A consecutive pair in one
colour reflected about a later record forces a consecutive pair in the other,
since larger terms cannot precede the record. Fixed anchors work for all
sufficiently large numerical inputs because their prefixes are finite.

For scale $N$, the total rank length is $1/[N(e^{1/N}-1)]\le1$ and tends to
one. The disjoint successive intervals have mesh at most $1/N$. All entries
beginning in a rank interval of length $h$ thus contribute at most $h+1/N$.
Continuous rank tests give Lebesgue measure up to the limiting colour mass,
using a uniform exponential tail and a small initial real segment. This also
removes ambiguous dyadic codes. On a varying array the same estimates are
independent of the row.

The frequency list and its root closure are countable. A diagonal subsequence
gives ordinary circle limits and extended scaled signed limits for every
combination. Two finite scaled limits add without wrap eventually. Extension of
their homomorphism over one generator is consistent because the integers taking
the generator into the old group form a cyclic subgroup. The adjusted relations
are $o(1/N)$ and all nonrelations have $N\|\theta\|\to\infty$. A bounded-window
character sum divided by $N$ is then $o(1)$ for a nonrelation, by the
geometric-sum estimate $O(1/(N\|\theta\|))$. Relations give the real Riemann
sum. Finite character products and continuous real tests determine the product
limit in the ambient circle product. Its Haar factor is precisely the subgroup
cut out by relations, since a character trivial there could not have vanishing
unit-window mean. The empirical points need only lie in the ambient product.
Dominated label limits follow by weak subsequence selection and comparison to
this base. Consistency of finite partitions and absence of rank endpoint atoms
give conditional rank laws.

I tested exact retention with the frequency $1/N$. Its unit drift would
invalidate unadjusted use. Zero drift may be prescribed only on an added
subgroup whose intersection with the finite-drift group has drift zero.
Constant frequencies meet this restriction, as do the selected rows in §7 by
the thresholds above. A character whose multiple has finite drift tends to a
rational frequency, and subtracting that rational leaves a finite drift by
taking the small branch of the multiple. Hence the only dual torsion is the
exact rational circle. Divisibility by the root construction and a retraction
onto this divisible torsion subgroup give the ordinary factor $S$ and the
connected factor with uniquely divisible dual. In particular multiplication by
$s=2^k$ on $G$ is injective with image of index $s$. On $G^0$ it is bijective.
The limiting evaluation $\delta$ takes the ordinary value 1, so $H$ projects
onto $S$. Thus $Q$ is a connected quotient of $G^0$, with torsion-free dual and
Haar-preserving doubling.

For (1), fix a common large $L$, with all supports inside the first quarter.
The dyadic scales suffice. Counting on the cyclic group costs the factor $L^2$
on changing back to the $N^{-2}$ normalization. With the notes' integer modulus
$\lceil LN\rceil+1$ the exact factor is $(M/N)^2\to L^2$. Negative reflections
cannot wrap into the supported quarter. For a continuous bounded approximation
$F$ supported inside that quarter, any Fourier error above $\|f-F\|_1/L$ by a
fixed amount would persist along a subsequence. If the original coefficient
stays large, Parseval bounds its list position and we can fix that position.
Otherwise a finite character polynomial approximating $F$ forces a tested
frequency within $O(1/N)$ of one of its modes. Indeed approximate each
continuous real coefficient by a step function and apply the same geometric
sums. In either case extract the bounded signed scaled difference from the
adjusted mode. The remaining real exponential converges uniformly on the
window. Weak tests then bound the error by precisely the proposed $L^1/L$
quantity, a contradiction. Expansion of the cyclic average pairs frequencies
$\alpha,-2\alpha,\alpha$. Each replacement costs at most $\sqrt2$ times its
supremum Fourier error by Parseval and the at-most-two-element fibres of
doubling. The three continuous samples converge by independent base inputs and
additivity. Integral changes at the last site use reflection of the first input
at fixed midpoint, preserving real and Haar measure. No Haar preservation of
doubling on all of $G$ is used.

The positive dyadic bands suffice. For bands approaching zero, countably many
cutoffs can also be retained on this same extraction. Continuous multiplication
identifies each cutoff density by uniqueness. With any one site in
$(0,\varepsilon)$ and all supports bounded, there are
$O_b((\varepsilon N+1)(N+1))$ pairs, using the midpoint and final site for a
small final coordinate. Thus the scaled count error vanishes after removing the
cutoff. Dominated convergence handles the integral. Separate subsequences for
each cutoff would not suffice.

If two separated rank bins coexist on a bounded set of positive measure,
normalize the lower-bin conditional draws there. Their integrated law has no
atoms since the original integrated rank measure has none and the normalizing
weights are positive. The quadruple $p,q,2p-q,2q-p$ lies in the set on positive
product measure by continuity of translations at a small difference.
Independent draws almost surely differ even when restricted to this event.
Either ordering gives strictly increasing ranks using one reflected upper bin,
after swapping and countable refinement. This contradicts the exact zero count
of strictly ordered bins. Hence supported ranks are unique and strictly
monotone triples are prohibited almost everywhere in the two independent
inputs.

### Lower-dimensional tests and rank atomicity (§2 and notes)

A diagonal is usually null in product measure. For any purported
positive-measure diagonal violation, first specify separated bins and vary the
common coordinates independently in the four-point set just used. In a tie test
the two adjacent reference ranks come from a field with atomless law on that
set. Swapping the adjacent samples produces the strict violation in one
orientation. First–middle and middle–last coordinates are related by a
determinant-one change up to sign, including on compact groups. For a common
phase at two real layers, the independent phase laws have no common atom for
almost every real pair by the integrated rank bound. For selected levels over
real, angular or combined rectangles, an atom of the selected field would give
positive integrated mass to a single rank because the selected level has
positive weighted measure. Rational quantiles inside positive jumps and bounded
rational windows suffice. The same reasoning in the ordinary coordinate
supplies the same-residue test. This verifies the full rule including adjacent
ties.

For lines in a connected group, a countable torsion-free dual embeds into a
countable-dimensional rational vector space and then into $\mathbb R$, giving a
dense real flow by the annihilator criterion. For a nonzero flow choose a
nonzero character rate and rescale. The unit angle and kernel Haar coordinates
give Haar by integration over the quotient circle. Adjacent tests can vary the
other coordinates in this chart with the last angle unwrapped. Equivalently, at
fixed times translate the two independent phase inputs by the flow and the
final one by the corresponding reflected shift. The same swap in the common
base variables works since translations preserve Haar and the exponential
weight is positive. Fubini puts the sample before the time-pair quantifier.
These tests also work along a fixed countable family of nondense lines.

On a full finite ladder, ties propagate through adjacent triples. Otherwise
consecutive signs alternate. A failure of the odd-radius rule at $k$ reverses
both endpoint comparisons relative to radius $k-2$, giving opposite first and
last signs on a step-two ladder of $k$ edges. These signs must agree. With
spacing $h/k$, the two centres $x,x+h/k$ therefore give opposite signs for
their increments of length $h$. Tested real pairs are nonsingular linear images
of $(x,h)$. For almost every fixed $h$, translation continuity of the sign
function on the inner band forces it to vanish there. Comparison of nearby
pairs and overlapping intervals gives constancy.

I checked the alternative finite-grid proof of countable atomicity explicitly
because merely deleting atoms does not give full support. At a density point of
a remaining diffuse part, rescale to $(1,2)$ and use its normalized continuous
cumulative to obtain uniform ranks. Strict comparisons of the new values imply
the original comparisons. Put $N=8192$, take

$$
23/16<a<24/16,\qquad 1/32<b<3/32,\qquad -2N\le i\le4N.
$$

This box has area $1/256$, and every $a+ib/N$ lies inside $(1,2)$. For
sufficiently full support, a finite union bound in $a$ leaves good grids of
area at least $3/1024$. For distinct sites the pair determinant is
$(j-i)/N\ne0$, so ties and the finitely many bad progressions can be discarded.
For $0\le i<j<N$, divide the stride by using the ladder of step
$2^{\nu_2(j-i)}$. The two endpoints $i,i+N$ have the same parity on this
ladder, opposite to $j,j+N$. All four cross distances are odd in ladder units
and the extended grid contains the required symmetric comparisons. Alternation
and the odd-radius rule place both endpoints of one pair strictly above both of
the other. Thus all $N$ rank intervals are disjoint. Each endpoint-pair
determinant is one, so the area with distance below $1/1024$ is at most
$2/1024$ by the uniform rank law and support length at most one. Integrating
the sum of lengths now gives at least $8192/1024^2=1/128$ on a box of area
$1/256$, impossible.

The continuous argument in the main text gives the same result. On the fixed
Fourier grid, bounded retained frequency differences become constant after
extraction, unbounded ones oscillate away, and a multiple eventually constant
implies the original sequence eventually constant. The preceding Fourier
replacement proof works with integrals and injective frequency doubling. The
limiting uniform law has full real support, so the two-bin and interval
arguments leave a uniform angular rank alone. Reflection about the middle phase
preserves its lower level set almost surely, giving
$a(R)=\chi^2\overline{a(R)}$. Where $a(t)\ne0$, it is the **conditional values
of the character** that lie in the two opposite directions. Their average can
lie anywhere on the segment joining them. This is the reading needed in §2,
line 45. It gives $a'(t)$ parallel to $a(t)$, enough for local constancy of its
direction by Lipschitz continuity away from zero. A nontrivial character would
then have positive mass on two points, contrary to its uniform circle law.
Fourier uniqueness now contradicts a half-mass sublevel set. Neither the
stronger interpretation of the conditional average nor both atomicity arguments
together are required.

### Anchors and wide annuli (§3)

For $2n-a_j$, parity is eventually fixed after phase convergence, and the real
offset vanishes when $a_j=o(N_j)$. Pushing to the output restricts the original
empirical label to that parity on positive interior windows. The real factor of
two cancels the half Haar mass of the phase coset. Translation and iterated
reflections give the analogous marginal formulas. On a positive overlap a
moving anchor of rank limit $\rho$ must have $\rho\ge r_{\rm source}$ for a
strict increase and $\rho\le r_{\rm source}$ for a strict decrease. Violating
either produces separated actual bins in forbidden order. For fixed anchors the
prefix argument forbids any increase on the joint occurrence, giving the
sum-of-weights bound.

Positive orbit tails are dense in the signed orbit closure by arbitrarily late
compact returns. If one colour eventually misses a relatively open set, shrink
to $V$ as in §3. A finite family of anchors of the other colour returns every
point of $\overline V$ by reflection into $V$, by an open cover. Starting above
their entire prefixes, each reflection increases the numerical value while
decreasing the enumeration position, an impossible descent. For separated bins
the positive-part overlap integral is continuous in the shift by translation
continuity and bounded density on the output coset. Hence the inequality
extends first to each $h\in H$ and then to product measure by Fubini. Averaging
$2\xi-h$ over $h$ makes the two samples independent conditional on $q,2q$.
Ordinary residues are independently Haar because $H$ projects onto $S$.
Averaging at fixed residues recovers their connected marginals, using Haar
preservation on $Q$. This yields (3) and (4) at the strengths needed.

For pure mass over a wide interval and a phase set meeting almost every coset
in positive conditional measure, normalize within each such intersection. The
two restricted ranks have the same marginal since $q,2q$ do, and are ordered by
(3). Equality under conditional independence makes them constant in each
restricted coset. The resulting doubling-invariant function on $Q$ is constant
by the infinite distinct dual orbits and square summability. This contradicts
atomlessness. A vanishing normalized count on a fixed open Bohr annulus gives
exactly this purity after retaining the constant frequencies and choosing an
interior wide band along a converging dyadic scale ratio. The projection of $H$
fills the Bohr orbit closure.

For the uniform assertion an infimum of lower limits equal to zero permits a
row of solutions with one colour approaching full annulus density. Fix adjacent
anchors of that colour in each row before taking its arbitrarily late scale.
Their positions and entire prefix values can be made negligible. Select their
phase limits together with all label and rank laws. On a strict interior wide
band the missing colour has zero limiting mass by the empirical bound, so the
other has real-independent atomless rank. Both anchor ranks tend to zero. The
two reflection inequalities are nonincreases and their balanced images give
Haar, hence equality almost everywhere. All finite iterates preserve null
exceptions by absolute continuity. The $2^k$ translates by $-t\delta$ cover
distinct cosets of $2^kG$. Averaging the Fourier integral over them gives the
factor $\left|2^{-k}\sum_{t<2^k}e(t\gamma(\delta))\right|$ times the
coefficient magnitude at $2^k\gamma$. This tends to zero for nonzero
evaluation, and at zero evaluation a nonzero character has infinite order, so
its iterated coefficients vanish. Constancy again contradicts atomlessness. The
same lower limits apply in every fixed progression coordinate, up to bounded
endpoint shifts. Differentiation through the factorial congruences then gives
the ordinary-residue lower bounds. Countably many interior bands suffice for
simultaneous positivity.

### Angular packing and equality (§5)

By atomicity, positive levels on bounded intervals cover almost all supported
points on a generic line. The convolution for two tied references is positive
near a density point, so its level has a component there. All components
carrying a noncommon fibre rank are bounded. Indeed, in either direction along
the dense flow, continuous character averages converge in $L^2$ to the Haar
mean by Fourier approximation. Take a common almost-everywhere subsequence for
the countably many separated-bin tests. An unbounded component would give zero
mean for every bin separated from its level. The same argument applies to the
support, the image union and the displacement-truncated source sets. They can
be defined by positive levels on rational windows, maximal intervals from
rational tests, and the inverse affine maps of the images, all translation
equivariant.

For a supported hull $[a_i,b_i]$ in $(u_i,v_i)$, approach either boundary by
generic competing anchors. The midpoint with a supported endpoint lies inside
the component in the limit. If supported it would tie that endpoint, impossible
by the adjacent rule. Translation continuity, first on compact interior pieces,
puts both half-images in the complement modulo null sets. Different ordered
hulls satisfy $v_i\le a_j,\ b_i\le u_j$ because different ranks exclude each
other and distinct components of one rank have intervening competition. Thus
the two images per hull, separated by its component midpoint, are also disjoint
across hulls. Truncate displacement by $D$ before taking the time average on
$[-T,T]$. Expansion by $D$ costs vanishing relative length. The two images have
combined length equal to the retained source length. Letting $D$ increase gives
image mass at least the supported mass, at most its complement.

At half support there is no leftover complement. Inside the interval spanned by
a hull and its two images, the ordering inequalities exclude every other
support and image. Normalization gives (6). A full right-hand interval would
make the indicator invariant under quadrupling and equal to the impossible
constant $1/2$. Otherwise $1/2<d-c<1$. For odd $m$, the Fourier recursion for
$f+f\circ T$ gives the alternating dyadic series in §5 by decay at $2^jm$.
Applying $1-U$ kills the even modes. The initial signed measure has four
distinct unit atoms, and the remaining variation budget is at most four.
Testing against its negative sign forces saturation term by term. The first
doubled difference must have the same signed four atoms. Hence $(Tc,Td)=(c,d)$
or $(d+1/2,c+1/2)$ modulo one. Two fixed points are impossible. The second
option yields $3(d-c)=0\bmod1$, hence $d-c=2/3$ and $c=1/6,d=5/6$. The middle
third solves (6) uniquely by quadrupling invariance of the difference and sign
reversal by doubling.

The alternative gap argument also explains the same rigidity. On an open zero
interval, iterate (6) until doubling maps it over the circle. On a subinterval
covering one turn, the resulting formula for $f$ is a finite alternating sum of
step functions, giving finitely many essential jumps. For jump set $W$,
$T^{-1}W\setminus W\subset\{c,d\}$, so $|W|\le2$. A nonconstant circular
indicator has at least two. Equality forces $T(W)\subset W$. The fixed point
and its other preimage $\{0,1/2\}$ would force endpoint separation $1/2$,
excluded. The two-cycle gives the same middle third.

The right half of each right gap must be filled by a later left image. The
later component starts at the preceding support end since it cannot start in an
open gap free of competition. Its supported interval begins at the preceding
component boundary, an essential competing point. Thus the gaps and widths
match in both directions. The repeated tiling has constant width along a line,
and measurability and dense-flow invariance give one width on the fibre. Its
first period coefficient has modulus $1/\pi$ by integration and flow rate
$1/(2w)$. A nonzero Fourier coefficient supplies the unique character of that
rate by density. The first period coefficient determines the translated arc.
Equivalently the stabilizer modulo null sets is closed and its flow preimage is
$2w\mathbb Z$, since the tiled line has exactly these periods. The induced
compact period circle maps bijectively onto the quotient by the stabilizer by
density, giving the same character. Support of measure one half need only imply
a half-arc support. A weight integral of one half on it forces the indicator.
This distinction is respected in §§9 and 11.

### Joint stability and ordinary support (§7)

An exclusive phase has both colours present arbitrarily near zero. Otherwise
purity of the other colour and maximality would stabilize both. For two such
phases with the same stable colour $C$, failure of the strict sum excess at
$y,2y$ almost everywhere would give linked opposite weights, with pure
intervals from the unstable ranks. The linked argument would stabilize an
opposite rank. Thus the excess has positive measure.

Suppose a positive residue set lacks any joint mass. On its angular lines the
stable rank on each exclusive set is countably valued. A diffuse remainder
would have positive real colour mass, hence would meet a layer's countably many
angular levels in positive measure by Fubini, impossible. Select its positive
levels by rational quantiles. At two angles in one level, the excess just
proved gives a positive integral of the product of reference weights on a
bounded real band at $y,2y$. Translation continuity keeps it positive at
$y,2y-a$ for all small positive $a$. The same-kernel tie rule pins the
reflected rank wherever present near zero. The reflected phase is exclusive
almost surely by the nonsingular angular change of variables, hence is present
arbitrarily near zero. Maximality gives the same stable level there globally.
Convolution gives a nonempty open interval of that level. From a rational
interior interval, iteration of $2V-V$ triples its length about the same centre
and exhausts the line. Invariance under the dense flow and translation
continuity leave one exclusive colour and rank per residue. The trivial
connected fibre needs no line argument. On a positive subset with fixed
exclusive colour, independent ordinary residues give a positive chance of
increasing atomless ranks. Equation (3) yields linked opposite weights,
contradicting exclusivity again. This proves positive joint mass at almost
every residue.

Global promotion of an ordinary common initial rank follows phase by phase by
the stability and absence tests, with positive initial support from §3. If an
ordinary pure interval occurred on a positive residue set, complementary linked
weights would give a globally common rank for one colour on a positive subset.
By §4 the other colour almost always fails global and hence initial stability
there. Equation (4) at increasing pairs again links its weights in the presence
of pure intervals, a contradiction. Thus both ordinary supports are dense in
measure.

### The possible stationary cut at zero (§8)

If $H\cap G^0$ maps onto the circle or a finite subgroup of order at least two,
both halves meet almost every conditional coset in positive mass. In the finite
case boundary coincidences are null by the nonzero descended multiple on $Q$.
Integrate over the residue set and apply the pure-band obstruction of §3.
Otherwise the character factors through $G^0/(H\cap G^0)=Q$ and pulls back to
$\gamma$ annihilating $H$.

On a shared open subarc $J$, the rank on the pure product depends only on
$\kappa\in K_A$, $K=\ker\gamma$. Fubini and real and angular constancy give
this claim. Its law is atomless and it avoids strict comparisons on almost
every progression in $K_A$, since both the real and angular progression windows
have positive measure. Perturbing the lift $u$ by any real flow into $K^0$
gives invariance under almost all small parameter differences, hence all by
continuity in measure. A dense family gives invariance under $K^0$. Bins
therefore factor through the torsion of the kernel dual, restrictions of $\eta$
with $m\eta=k\gamma$.

For an integer carry $e\in2J-J$, the overlap angle interval is nonempty.
Fixed-anchor comparisons extend to every $h\in H$ in (8) by translation
continuity. Doubling on $K$ is injective and has open image since a character
killed by two modulo $\mathbb Z\gamma$ is represented by zero or a half of
$\gamma$, plus one of two ordinary choices. To attack strictness, suppose
positive ties $R(x)=R(2x-b)$ with $b=h-u(e)$. Choose two subsets of ties in
separated closed rank intervals. For all sufficiently small shifts $d$ each
contains triples $x,x+d,x+2d$ on positive measure. For almost every $d$ there
are no adjacent ties by atomlessness and both signs therefore occur among
adjacent pairs in each subset. The triples $(2x-b,x+d,b+2d)$ are legitimate
tests since the first two entries have absolutely continuous joint law on an
open coset times the group. If $b+2d$ belongs to the domain, its rank must be
inside both separated intervals. Thus the domain misses a relative
neighbourhood of $b$ in $b+2K$ modulo null sets. This is impossible over an
essential residue of $A$, since $H\subset K$ projects onto $S$, $2S$ is open
and every nonempty open fibre intersection has positive conditional Haar mass.

The symmetric law of $s,t\in A$ with $2s-t,2t-s\in A$ has positive mass by the
four-point argument. The map to $s,2s-t$ preserves product Haar, so sampling
$\kappa,h$ at these residues has absolutely continuous joint law. For
$D=K\cap G^0$, the quotient of the connected dual by $\mathbb Z\gamma$ has
exactly two elements killed by two. A half-character distinguishes $u(1)$ from
$2D$ by evaluation $1/2$. Uniform consecutive carries therefore fill the two
cosets within the target fibre and give the same mean as the source by
symmetry.

With a cut away from zero, restrict the starts inside a small interval about an
interior point of $(0,1/2)$. A common subarc can have both 0 and 1 inside
$2J-J$. Both strict decreases contradict the mean. For the boundary cut choose
sign and colour with $J=(1/2,1)$ and positive small signed representatives
$\gamma_j$. Carry 1 decreases strictly. Carry 0 must increase on positive mass,
although it is unavailable from the open fixed-angle test. Fubini supplies one
eligible $h_0$ with positive increasing mass. The two carries have the same
residue eligibility. Atomlessness permits a threshold strictly above the
eligible essential infimum leaving positive increasing source mass above it and
positive decreasing source mass below it. Refine to separated bins. The two
positive overlaps persist in an open neighbourhood in $K$, saturated under
$K^0$ by invariance. Finitely many torsion coordinates suffice to stay inside
it.

Here $P_j=1/\gamma_j\to\infty$ and $P_j=o(N_j)$. For each selected coordinate
the adjusted relation gives $\eta_j=\eta(\delta)+(k/m)\gamma_j+o(1/N_j)$ modulo
one by the limiting branch. After subtracting $u(a/P_j)$ the drift cancels
uniformly for $\lambda P_j\le a\le3\lambda P_j$. A fixed Bohr test around the
coordinates of $h_0\in H$ is nonempty and §3 supplies actual anchors in the
desired colour. Their subsequential phase is $u(\tau)+h$ with $h$ in the
overlap neighbourhood, $\lambda\le\tau\le3\lambda$, $\lambda=1/64$. For the
first angular range, $2t-\tau$ lies between $1-11\lambda/4$ and $1-\lambda/2$.
For the second, $2t-\tau-1$ lies between $3/4-3\lambda$ and $4/5-\lambda$. Both
are strictly in $J$. The same anchor rank must thus be at least a higher source
rank and at most a separated lower one, impossible. This handles the carry
missing from fixed shifts.

### Moving cuts, logarithmic loss and the invariant average (§§9–11)

In §9 the needed hypothesis is that **both** ranks are angularly noncommon on
almost every layer of each residue under consideration. Both supports then tile
with equal complementary widths by §5. A generic jointly stable phase exists
conditionally by §7. Each present stable rank over a positive real set has
positive measure in a bounded real-angular rectangle by integrating the tile
lengths. Countable level selection therefore licenses the same-kernel test over
almost all reference pairs. The open reflected interval from two same-colour
tiles cannot contain a different supported rank of that colour. Its length thus
satisfies

$$
2w(y)+w(z)\le3w(2y-z)
$$

for positive output. A support-free interval is even shorter. This proves the
two-class reflection property for each positive rational superlevel of $w$.

For a positive such set, reflected convolution within one class on a narrow
band gives an open interval contained modulo null sets. A maximal interval with
finite right end $b$ has missing points of positive measure just outside. For
almost every such $h$, the class indicator satisfies $d(y)+d(2y-h)=1$ when both
inputs are inside. Two independent missing points force translation invariance
for almost every difference on $(b-3L/5,b-L/5)$ as in §9. Their difference
density is positive near zero, so nearby pairs agree almost everywhere and the
indicator is constant there. Taking $y$ near $b-L/4$ places both sites in that
same interval, impossible. Reflection treats a positive left end. The two-class
set is conull, so the countable cuts determine a positive finite constant
width.

Equality of lengths identifies the whole rank component and hence the centre
phase equation (9) for both classes. For a bounded positive subset of one class
on a narrow band compare $(y,z)$ with $(y+h,z+2h)$. The output agrees and the
ratios separate into independent $y,z$ functions, so the increment of $\ell$ by
$2h$ is constant almost everywhere on the overlap. Triple overlaps remain
positive for all sufficiently small shifts. Their increment identity holds for
almost every small pair by Fubini. Averaging against translated conjugate
values gives a continuous representative near zero by translation continuity.
The local argument is additive after shrinking, hence linear. Comparing pairs
on a short positive subset gives an affine phase there. Its agreement set
inherits the two-class reflection property, proving affinity on the axis. The
limiting cut at zero misses almost every phase. One colour is absent initially
there, hence globally by maximality. The profile is stationary and the
countable dual supplies a positive set with one character, excluded by §8.

For §10, on ordinary layers of positive mass with a common rank the field is
countably valued in the real variable almost everywhere. A diffuse part would
have null intersection with each generic full phase's countably many real
levels, contradicting its positive integrated mass. Selected levels give
atomless fields over their residue domains. With a competing reflected rank,
the tied test gives sum of projected weights at most one. If the sum is one
with both means interior, zero product forces complementary indicators on the
graph for almost every competing anchor phase. Subtracting two such shifts
gives periods of the final indicator on a positive-measure set, since connected
doubling preserves Haar. The closed period subgroup is then open and hence the
whole connected group, impossible. At density points of a common level of
weights at least half, the reflected convolution therefore gives a
neighbourhood free of differing ranks. By §5, off $O_C$ the weight is at most
half, and equality requires angular noncommonness.

For a bounded component with positive left end, arbitrarily close competing
ranks at both ends and translation continuity give $f+f\circ T\le0$ for the
centered weight on the normalized unit interval. I checked the logarithmic test
independently. With $A=a/(b-a)>0$, $h=(A+t)^{-1}$, and $L$ the transfer
operator, $L^nh$ is the displayed mesh sum with error at most $2^{-n}\sup|h'|$.
Thus $\Delta_n=L^{n+1}h-L^nh$ is uniformly summable and
$k=(h-\sum(-1)^n\Delta_n)/2$ solves $k+Lk=h$. Integrating each reciprocal as an
exponential and summing the finite geometric series gives the difference
integrand in §10. For $q=e^{-s/2}$, its first factor has modulus
$q^t|1+q-2q^t|/[2(1-q^2)]\le q^t/2$. The remaining factor
$e^{-2^nAs}(1-e^{-2^ns})$ is unimodal since its continuous version has
derivative changing sign once. Its alternating partial sums are bounded by its
maximum, by integrating interval superlevels. The resulting bound is
$\int_0^\infty e^{-(A+t/2)s}ds/2=1/(2A+t)<h$. Hence $k>0$, and
$\int hf=\int k(f+f\circ T)\le0$. Equality gives sign reversal under doubling,
so quadrupling invariance and Fourier uniqueness give zero. Constant half
weight would extend the rank past a boundary by the strict equality exclusion.
The component logarithmic loss is thus strict, with no uniform lower bound on
that loss needed.

For §11 a minimal nonempty compact invariant subset exists by nested compact
intersection. The forward accumulation set of any point is nonempty and
invariant in both directions under the homeomorphism, so each point is
recurrent. Orbit averages yield invariant probabilities. Nested maximizing
faces for separating tests intersect in a singleton, which is extreme and hence
ergodic by splitting on an invariant event. The alternative extreme-image
argument in the notes is unnecessary. Conditional laws are jointly measurable
by ratios on generating finite partitions with common base measure and
almost-everywhere martingale convergence. The global common-rank events and
their strict pair comparisons are invariant because each finite dilation
preserves occupied rank order. Ergodicity and Fubini make the events and
orientations fixed modulo product null sets. The initial and recurrent tail
tests above leave only bounded components with positive endpoints off $A_C$.

Replacing a nonnegative covariant test on $O_C$ by its component logarithmic
average preserves its integral. Split the value variable $z=2^kw$, $1<w<2$, and
simultaneously change the law to $D_{2^k}P$ and averaging variable to $x/2^k$.
Invariance and logarithmic measure preserve the integrand with rescaled
components. The new averaging intervals partition the axis up to endpoints, so
Tonelli sums the normalized component integral to one. Apply separately to the
weight and the component indicator. Strict loss on every such component and the
exterior bound give $m_C\le1/2$ off $A_C$. Equality forces zero component mass
and exterior half weight with angular noncommonness, first on the fundamental
band and then everywhere almost surely by countable dyadic translates.

On $A_C$ the fixed orientation allows integration of (4) without selecting a
different direction for each law. Invariance gives $m_C(s)+m_C(t)\le1$ for
almost every increasing pair, and symmetry and atomlessness extend this to
almost every pair. A positive set with mean above half would violate it on its
square. Since the means sum to one, both equal half almost everywhere. A
positive set with neither common rank is excluded by §9 in a realizing maximal
descendant. A positive set with both is excluded by §4 on a fixed wide
interval. The remaining one-common case has the deterministic half-arcs needed
in the third weak-step test above. The contradiction there exhausts the
partition of residues.

## Premises, limits and verdict

I found no native mathematical claim consumed as an established premise in the
statement, the proof, the corrections used here or the finite-part consequence.
There is no pending dependency, batch order, computational premise or
conditional hypothesis left open. The external Fact 3 mentioned in the
extracted Claim would assert the impossibility of an avoiding permutation of
all positive integers. I did not read that external paper. The first-record
argument above proves exactly the needed assertion after restricting to an
affine tail, so the citation is dispensable.

The only problem-specific source investigated was the pinned written edition
identified at the start. I verified the proof of the written mathematical
argument, including its extraction, approximation, stability and averaging
steps, and the mathematical alternatives and partial interfaces in the notes.
The ordinary background used is Haar measure and duality for compact metrizable
abelian groups, density and uniqueness of Fourier characters, Parseval, weak
compactness and convergence of finite measures on compact metric spaces,
standard Borel disintegration, Fubini and Tonelli, translation continuity,
Lebesgue differentiation and convergence of conditional expectations for
refining generating partitions. These apply to countable duals, bounded windows
or exhausted sigma-finite real products, and bounded or nonnegative tests as
detailed above. I relied on these standard theorems without reconstructing
their general proofs. No external problem-specific theorem remains necessary. I
make no finding about any formal declaration, software implementation or
project status.

**Mathematical verdict — refutation-failed.** The written negative answer
survives the attacks above for both conventions on the initial integer,
including the finite-part completion. The §4 correction note covers only the
budget. The written construction supplies the marked tests and the estimates
above control their total error. The conditional-average wording in §2 needs
only the direction property explained above and can independently be bypassed
by the grid argument. Grading and any acceptance decision are left to a
distinct reviewer of this report.
