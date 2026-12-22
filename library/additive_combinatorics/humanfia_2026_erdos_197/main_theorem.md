---
name: additive_combinatorics/humanfia_2026_erdos_197/main_theorem
title: No partition into two permutable sets
desc: |
  For every split of the positive integers into two sets and every pair of
  listings, at least one listing contains a monotone three-term arithmetic
  progression.
created: 2026-12-22T05:19:50Z
updated: 2026-12-22T05:19:50Z
---

***

**Statement.** The
[[additive_combinatorics/humanfia_2026_erdos_197/_index|written proof published by humanfia]]
rules out partitioning the positive integers into two infinite sets
with bijective listings of order type $\omega$ that both avoid
monotone three-term arithmetic progressions. In at least one listing
$a$ there are indices $i<j<k$ with $a_i+a_k=2a_j$. The entries are
distinct, so the progression may increase or decrease. The indices
need not be equally spaced.

**Read status.** Proof verified for the opening and §§1–11 of the
[written proof](https://github.com/humanfia/math/blob/439eca295b9a8da3349bdc804287835b93d629f2/erdos/erdos_197/reference/proof.md)
with the mathematical
[correction notes](https://github.com/humanfia/math/blob/439eca295b9a8da3349bdc804287835b93d629f2/erdos/erdos_197/reference/corrections.md)
and the application below. The
[[../wiki/problems/additive_combinatorics/E0197/claims/evidence/verify/whole_claim/report|review]]
and [[../wiki/problems/additive_combinatorics/E0197/claims/evidence/verify/whole_claim/grade|grade]]
address the wording in §2, the marked positions in §4 and the passage
to the final average. No formal development is covered.

**Application.** Translation by one handles the convention including
zero. If one part is finite, restrict the other listing to an entire
tail. Take the first entry $a$ and the first later entry $n>a$.
Then $2n-a$ is in the tail and cannot have appeared yet. This proves
the required case of Fact 3 of Davis, Entringer, Graham and Simmons
without using their paper. The same reasoning works in the integer
coordinate of any infinite arithmetic progression.

## Positions in a listing

Suppose the two listings avoid the forbidden progressions. Call the
parts colors. In either color the midpoint of three equally spaced
values must appear before both endpoints or after both. For a fixed
anchor $a$ and sufficiently large $n$ of its color, the entry $2n-a$
must therefore precede $n$ if it has that color. Each color contains
consecutive integers. Otherwise either the colors alternate, already
impossible on an arithmetic progression, or reflecting a consecutive
pair about a later record in its listing gives a consecutive pair
in the other color.

**Limits (§1).** At scale $N$ assign $n$ the rank

$$
r_N(n)=N^{-1}\sum_{m\prec n}e^{-m/N},
$$

where $\prec$ denotes order in its listing. The disjoint intervals
starting at these ranks with lengths $N^{-1}e^{-n/N}$ give an
atomless limiting rank marginal in each color. The extraction keeps
the real coordinate $n/N$, the color and rank, and phases in a compact
abelian group $G$. The quotient by the connected component $G^0$
records ordinary residues. Fourier approximation on cyclic intervals
gives the three-term count (1). A persistent Fourier error either
has bounded rank among the large coefficients by Parseval or lies
within bounded scaled distance of a mode of the approximation. Both
give weak tests with a real exponential.

The extraction subtracts finite real drift from frequency sequences.
Retaining a prescribed subgroup unchanged requires zero drift on its
relations and scaled divergence for nonzero characters. The constant
frequencies and the later diagonal choices satisfy these conditions.
The review checks this restriction separately each time the proof
passes to a larger group.

**Tests on sections (§2).** The product count alone does not give
a result on a diagonal of measure zero. The proof uses four points
in a set of positive measure, separated rank bins and an interchange
of adjacent samples to test ties. The selected reference rank has
atomless law. This gives the needed rules on real, phase and residue
sections.

The character argument on line 45 needs a specific reading. With
uniform rank $R$, character $\chi$ and $a(t)=\int_{R<t}\chi$, reflection
gives $a(R)=\chi^2\overline{a(R)}$ almost everywhere. Where $a(t)\ne0$,
the conditional **values** of $\chi$ lie in
$\{a(t)/|a(t)|,-a(t)/|a(t)|\}$ almost surely for almost every $t$.
Their conditional mean lies on the segment joining these points and
may be zero. This suffices because $a'(t)$ is a real multiple of
$a(t)$, so the direction is constant on each interval of nonvanishing.
The review does not assert that the mean takes only the two endpoint
values.

The independent grid argument in the corrections also proves countable
atomicity. On a putative diffuse part normalize the ranks to be uniform.
The odd-radius comparisons on ladders of power-of-two step separate
8192 rank intervals on each good grid. Their lengths sum to at most
one. Yet integrating them on a parameter box of area $1/256$ gives
at least $8192/1024^2=1/128$, a contradiction.

**Wide intervals (§3).** Each color has a positive lower proportion
in $[aX,bX]$ as $X\to\infty$ when $b/a>2$. The bound is uniform in
the listings and in fixed progression coordinates. To disprove a
vanishing lower bound, choose consecutive anchors of the dominant
color in each row before choosing its late scale. The two reflections
fill opposite parity cosets. Their rank inequalities force equality
in the limit, and Fourier coefficients under doubling then force the
rank to be constant, contradicting atomlessness.

## Returning to actual integers (§4)

On a positive-measure set of ordinary residues suppose each color
has one rank on its support throughout a fixed band $I=(a,b)$ with
$b>8a>0$. Choose $L$ compactly inside $(a,b/4)$ with endpoint ratio
greater than two. Separated bins isolate either a pair of residues
with agreeing rank orders or a triple with opposite orders. The
proof first derives complementary color weights using samples that
are independent conditional on the layer and phase cosets. In the
reversed case the comparisons at $x,2x,4x$ force equality throughout
the chain

$$
u\le1-h\le z\le1-k\le u.
$$

In either case zero conditional variance makes each weight constant
almost everywhere on its specified good set in that layer and coset.
This matters because a product almost-everywhere assertion need not
hold on a reflection graph. Here each separate affine marginal is
absolutely continuous in its layer and coset. Thus the equalities
transfer to the graph wherever both outputs are good, up to a null set.

**Errors.** Use a factorial modulus $M$ with bad fraction at most
$\eta$ in each selected cell. A slope $s$ sends the original cell
into a subcell of relative size $1/s$. For an edge of slopes $s,2s$,
$s\le2$, the losses in the two outputs are at most $s\eta$ and
$2s\eta$. On good outputs a strict comparison excludes two occurrences
of the anchor color, and complementary probabilities exclude two
occurrences of the other color. The direct bound is $3s\eta$.
The correction notes separately charge twice the empirical bin losses
as well. The review uses their larger $9s\eta\le18\eta$ per edge.
Traversing an edge backwards leaves the same failure event on the
original inputs, with the same denominator.

**Tests and tolerance.** The notes supply only the budget. The proof
builds the paths and reference pairs. For a displacement $Md$, the
one-step paths meet using anchors $f,f+2Md$. In the reversed case
the two-step output $4n-2f-g$ fixes the last anchor on the other path
as $2f+g+4Md-2f'$. The construction works for either starting color.
Even if a tested endpoint has exceptional rank, the two references
in its exact progression force the needed comparison.

Let $c$ and $c_L$ be uniform lower proportions for the ratio-three
band and $L$ in progression coordinates. Shortest paths of differences
need at most $D=\lceil3/c\rceil$ steps, since translates by alternate
vertices are disjoint and each has lower density at least $2c/3$.
The sumset argument fills a fraction at least $c/6$ of each remaining
gap at each step. With $(1-c/6)^h<1/2$, reflection of prefixes gives
cofiniteness for $k_0=4h$ summands in either displacement set. This
bounds the number of steps needed to join paths from adjacent inputs.
Their sizes need no uniform bound.

Across both orientations there are at most $4k_0$ displacements with
four edges, two endpoint roles and two forms per role. Charge both
entries of every internal color change. The review takes

$$
F=18(4D+6),\qquad K=64k_0(F+4)+2F,
$$

$$
0<\eta<\min\{1,\delta_0/(3K),c_L/(5K)\},\qquad \delta_0=1/512.
$$

This choice precedes $M$, the offsets and the limiting count. On the
interval $J$ of divided indices the marked fraction has upper limit
at most $K\eta$. With $E$ the marks, the strict tolerance gives
$3|E|/\delta_0+32<|J|$ eventually. The interval selection in §4 then
starts with an unmarked block of length 16. Enlarging the block
propagates reference pairs of one color. An opposite run with $e$
marks has length at most $4e+1\le5e$, even at an end. Thus that
opposite color has at most $5|E|$ entries, contradicting $c_L$.

## Why some residue obstruction must occur

**Packing and stability (§§5–7).** At a fixed real layer and ordinary
residue, a color without a common rank on its angular support occupies
at most half of the connected fiber, almost everywhere. Along a dense
line, the two half-size images of each supported rank component lie in
the gaps. Truncating their displacements before averaging prevents
images escaping the averaging interval. Equality fills the gaps and
forces alternating half-arcs of a character.

Take two real sections with tested weights summing to at least one.
If either section has an interval of full weight in either color,
the comparisons of §6 force one tested rank to be constant on its
support near zero. To prove this, assume that such an interval exists
and neither rank stabilizes. Take a sequence of pure intervals with
endpoint ratios tending to the supremum. Transferring these intervals
between sections reduces the limiting left-boundary fraction until
it is zero. Two distinct small anchors then propagate a pure
interval past the limiting ratio.

Section 7 takes further limits of the same listings at smaller scales,
retaining earlier phase coordinates. A measurable stable rank passes
through the cumulative change of rank because its atomless law misses
the jumps of the limiting map. A diagonal construction along a chain
gives a model in which no further limit gains measure on the domains
of stable rank or absence for either color. Both ranks are stable on
a positive fraction of phases at almost every ordinary residue.

**Half-arcs and averaging (§§8–11).** If both colors have noncommon
angular ranks at almost every layer on a positive-measure set of
residues, the half-arcs must be complementary. The reflection
inequality for their widths makes each rational width superlevel
null or conull. The center equation (9) then gives an affine cut.
Absence of one color near zero at generic phases makes the cut
stationary. Section 8 rules this out by the two possible integer
carries in the angular reflection, including a moving anchor when a
boundary passes through zero.

On a minimal compact set of rescaled laws choose an ergodic probability
invariant under dilation by two. Average the color weights also over
$1<x<2$ with normalized logarithmic measure. At residues with global
common rank for a color, the order of the ranks is invariant. The
anchor inequality (4) bounds the sum of two such means by one for
almost every pair, so the mean is at most half. Elsewhere recurrence
excludes unbounded components of local common rank. On a bounded
component, §10 uses a positive transfer-operator multiplier to bound
the logarithmic mean by half, with strict loss. Equality would force
constant half weight and extend the component. Changing both the law
and the real variable by dyadic dilation preserves these averages.
The two means sum to one. Thus each is half almost everywhere.

Equality leaves three cases. Two globally common ranks contradict
§4. With neither rank common, the strict loss rules out local
components and the half-arc obstruction of §9 applies. With just
one common rank, the other color has a half-arc. Its character must
descend to the retained phases, since variation along the projection
kernel would contradict positive joint stability. The conditional
product in the anchor comparison then forces complementary indicators.
The first Fourier coefficients give $w(2x)=2w(x)$ for the width.
Invariance gives this positive finite variable the same law as its
double, which is impossible by iterating the tail probabilities.

**Dependencies.** The review uses Haar measure, compact abelian
duality, density and uniqueness of Fourier characters, Parseval, weak
compactness and convergence of finite measures, standard Borel
disintegration, Fubini and Tonelli, continuity of translations,
Lebesgue differentiation and convergence of conditional expectations
along refining generating partitions. It checks the applications
without reproving these general results.

**Bears on.**

- [[../wiki/problems/additive_combinatorics/E0197/_index|Problem 197]]
  with either convention on zero, including the finite-part case.
