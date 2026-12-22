---
name: problems/additive_combinatorics/E0272/claims/evidence/verify/height
title: "Problem 272, shortest omitters and minimum four"
desc: |
  The review traces the height and star bounds and the infinite range.
created: 2026-12-22T07:50:26Z
updated: 2026-12-22T07:50:26Z
---

# Problem 272, shortest omitters and minimum four

***

## Subject and independence

Focused mathematical and static software reviewer, GPT-6, in a fresh isolated
context. Examination on 2026-12-22 at 06:54 UTC. The extraction
identifies the freeze as 2026-12-22 04:56:43 UTC. I had no role in producing
the subject, no prior work based on it and no exposure to an author's working
context, earlier assessments, sibling findings or outside search results. I read
only within the assigned extraction and left it unchanged. I did not execute
the subject, compile, decompress the certificates, consult an external edition
or receive a run record.

The native formulation is in
`wiki/problems/additive_combinatorics/E0272/_index.md`, lines 25–32, with the
claim in `wiki/problems/additive_combinatorics/E0272/claims/2026_12_14_okeefe.md`,
lines 24–28. The mathematical source is O’Keefe, *A sharp bound for families
with arithmetic progression intersections*, Zenodo 25211062, v1, 14 December
2026, Erdos272-v1.pdf and Erdos272-verification-v1.zip. I used the supplied
reading copies, including the paper with editorial cuts, and the supplied
`composition.md` and `computations.md`, especially “Thresholds and changes of
family”, “Dependency order” and “Height and Star”. These companion labels
identify the supplied texts. No repository paths for these copies were
specified. I read the assignment, subject and full verification contract.

I read the paper pp. 1–13, 17–23, 32–50, 154–155 and 160–164 for the
arguments below, and searched the later proof for uses, reading the relevant
passages including pp. 63, 95–97, 102, 110, 113, 119, 128 and the proof of
22.1 on pp. 171–172. My source locators below are paths inside the v1
supplement, with the reading-copy suffix `.txt` on programs understood. I
read PROOF.md, DATA.tsv, article/INDEX.md, the runtime instructions,
verify.py, all files in check/{bridge,infinite,star}, common/{launch.py,rect.rs,
grids.py}, large/{near.py,profiles.py,triples.py,runtime.py}, the import
interfaces in common/blocks.py and large/labels.py, and the relevant threshold
calls and ranges in the consumers named below. Paths after this paragraph
start in check/ unless stated otherwise. The only external numerical input
within these three stages is infinite/bands.txt. No compressed certificate is
consumed in this part. This record contains the independent checks and the
inputs needed for them. There is no independently executed code.

## Question and verdict

For every legal family of distinct subsets of the n sites 0 through N = n−1,
each distinct pair of rows intersects in a nonempty arithmetic progression
(AP), including singletons and pairs. Let B = 1 + binom(n,2) + floor(N/4).
At a site with an actual omitting row let s0 be the smallest such size. Do the
finite tests, if successful, prove the following conclusions, and do the
applications use only their stated strength?

* With minimum size at least four, Lemma 9.1 gives the inclusive B and B−N
  bounds and the separate B−4 bounds below.
* For all n ≥ 1000, Proposition 10.1 gives B−N with minimum size at least
  four, including families with a common site.
* With short rows allowed, Lemma 11.1 gives B for n ≥ 15 when s0 reaches its
  inclusive threshold below.

**Focused finding.** I found no counterexample or missing branch in these
reductions or their static implementations. The implications are conditional.
I hold all three numerical conclusions wherever they require unreproduced
comparisons. The paper's exact maxima, run counts and success messages are
also unverified except where explicitly counted below. No whole-theorem
finding follows.

## Finite height, pp. 32–38

In the following list each pair is the first allowed value of s0 for B
and B−N respectively. All integer ranges include both ends.

| n | B | B−N |
|---|---:|---:|
|15–20|8|8|
|21–24|9|9|
|25–30|10|10|
|31–54|14|14|
|55–60|14|15|
|61–64|15|15|
|65–70|15|16|
|71–74|16|16|
|75–79|16|17|
|80–129|16|18|
|130–140|17|18|
|141–151|18|18|
|152–249|28|28|
|250–379|30|30|
|380–450|32|32|
|451–575|34|34|
|576–675|48|48|
|676 and above|27√n/20|27√n/20|

At 24 require B−4 from 8, and at 25–27 from 9. In every case cover through
N. There is no assumed common-pair exclusion or strictness here.

**Base prices and shortfalls.** In bridge/base.rs, Geometry::new, deltas,
price and distant (lines 39, 105, 115, 164), require the coprime prefix sums
and Euler counts, the nonnegative sieve U(k) for 1 ≤ k ≤ 675, and the
computed price and total debt at every size-bin start ℓ. The prime list grows
before the sieve, harmless at a prime k since binom(1,2) vanishes. The
inclusion-exclusion in common/rect.rs counts a rectangle after deleting the
triangle with i+j < k−1, including negative shifted k and zero sides. The
same helper with balanced sides counts S. The primitive signed-pair count is
half each self-square rounded down, plus the mixed rectangle. Each self-square
has just the possible (1,1) diagonal. The minimum is over exact span, the upper
maximum over all smaller spans as well. The slope table retains all smaller
spans for each required right reach ρ, allowing zero. For ρ ≥ 2 it gives
back the crossings except (ρ−1,ρ), whose open gap contains no term of the
rooted line and hence no actual interval omitter. An uncovered mixed pair
requires a missing slot. At displacement zero the short slot (−1,1) can be
charged to the absent slot (−2,2), since both arms must reach at least three
if no interval crosses zero. Its endpoint pair is nonprimitive.

The consecutive-pair bound follows by taking the longest run of the forced
spacing at each adjacent pair and allowing the a−2 possible double counts.
The §7 sieve excludes coincident factors of the two distances to an outlier.
After primitive rescaling a unit-step run meeting the core with denominator D
can use at most ceil(k/D) terms. For D > 1 any prime divisor of D was unused
by the coincident-factor exclusions and pays for those pairs, or D ≥ k and
there is no pair. For D = 1 a unit run through the outlier and core would
extend a longest core. Thus for two or more deletions it suffices to test
a = max(ℓ,k+2), k = 2 through N−2. The second bound alone gives at least
a here. Capping the price at binom(ℓ−1,2) still leaves t ≥ 3. Crooked
rooted rows of size at least five need only three intrinsic triples in (9.3).
For one deletion, consecutive core terms give at least k−1 such triples on
the grid, and off it at most floor(k/2) pairs can have the outlier as
midpoint. More deletions use the consecutive-pair bound. At size four two AP
triples force the two distinct completions of their shared pair. Apart from a
genuine AP this gives the signed shape {0,1,2,4}, costing at most
8 floor(N/4) ≤ 2N extra units. Thus this use does not need the full §7 price
table.

For one deletion put m = ℓ−1. Only aligned gaps 2 through m−1 can lose
money on the nearest m core sites. A gcd at least the gap divides the
difference, proving loss at m−1 at most one. Cores sharing an edge have
distinct labels beyond the greatest core end, since any violation would
force a common trace across a missing term. Greedy removal by earliest last
edge gives at most floor(H/(m−1)) groups on H gaps. After the group at the
first end E, starts lie from E to E+b by intersection. Starts through E+m−2
share an edge, leaving only E+m−1, impossible at gap ≤ m−2. Thus pay the
flat part at most three times per position and the suffix excess twice, each
also clipped by the greedy bound. The descending loop includes position one
even though gap one itself is impossible. Off-grid, two owners of a midpoint
at the same pitch cannot share a further core site beyond its two neighbors,
as the AP intersection would require a second off-grid term. The two owners
would each lose only one, within floor(m/2) together. Their line of half
pitch is fixed by intersection. This explains the single interior-site
allowance per even pitch in the debt.

For the displacement bound, the enclosure argument in Lemma 6.3 gives
two deficiencies outside the enclosed-gap pairs or a distinct absent
interval. A trace across such a gap has at least one interior point. In an
AP trace adjacent pairs must be deficient, as filling the grid back to zero
would repair the original pair. A crooked trace excludes that interval.
Coding actual and assigned intervals by their available exterior neighbors
gives the |D|+|U| allowance. Lemma 6.1 pays the single-deficiency exceptions
by the two one-sided shapes at most once per signed scale and the two-sided
shape in either sign. Hence (9.6) holds, including O=0. For each pair of arms
the price minimum in distant precedes both prefix maxima. The running row
and column sums count each crossing slot once, deduct the two extreme
one-sided triple stocks and yield the extra term of (9.7). The selected
rectangle ends at (w−1,N−w) for w>0. At w=0 no ordinary omitter is possible.
The comparison is an integer floor of a nonnegative numerator over 2t.

**Detailed test through 151.** Require bridge/fine.rs short and solve
(lines 294 and 263) to reach n in all 137 strong tests, the 78 different
basic tests and four special tests. At every bin start require for each
0 ≤ w ≤ N either distant ≤ goal or fine ≥ V(ℓ), where
V(j) = j(n−2)−binom(j,2). The printed 510 ranges and 22,977 detailed tests
are diagnostics. For every unresolved w, lines 3–209 generate both parity
choices. Pitch two on the opposite parity forbids every rooted even pitch.
Otherwise at two the line through the root suffices, even if the pitch is
absent. The free stock vanishes exactly when the whole line is too short
for omission. Reversing cumulative maxima in on_board takes the exact
largest joint count for a ≤ L ≤ N−w−j. An omitting interval at fractional
w/d must include the two flanking terms, giving the one-unit length shift.

I attacked the use of the shorter ordinary rooted right arm and the contact
deduction together. Without rooted ordinary rows, i<w and j≤N−w suffice,
with the empty score included. With such rows the prefix over right reaches
b=w through w+j maximizes the rooted score before adding the omitting stock
and the fixed one-sided triple costs. At w=0 there are no right extensions
past the rooted union, so the last score alone is taken. Contact in [1,w]
sees the entire rooted union. Otherwise the closest left and right contacts
can be put first and second, each starting with at least n−3 places.
A missing contact on one side loses that whole list of rewards. At contact
distance g only preceding slots are lost. The stored minimum is updated
before adding the current slot. The two lists are disjoint. The ordered
incomparable-divisor count bounds the vertex-cover loss because every
incomparable pair appears at its gcd and each cover costs at most twice
its edge count. The other allowance g−1 follows from Lemma 4.5. Taking the
smaller saving of the two alternatives is necessary and is implemented.

In line, summing the running capped totient totals gives exactly the triple
weight at each span. Removing the possible weight inside floor(U/d) gaps
avoids overlap with ordinary deductions. Only the case with rooted ordinary
rows needs the analogous pair subtraction. A missing slot pays at most h
for its pair and t−h for its triples, including the spare pair position
above. The stock-only bound and this charged bound hold simultaneously.
The ordinary array shapes do not depend on h. In fine, line 210 onward,
the allowance maximizes across prices at fixed state and parity before
minimizing across states. Budget t(goal+1)−1 gives the correct strict
comparison. A negative balance at J=0 buys nothing. At J>0 Euclidean
division gives the floor even for a negative offer. The same state and
price keep their savings as V grows. Its increments n−2−j are nonnegative
up to N, including a final zero. No size before the next bin is skipped.

**Middle range.** Require bridge/middle.rs reach, joint, quick, outer and
middle (lines 2, 20, 41, 84, 110) to close all orders and sizes in the five
constant bands from 152 through 675. A failed group shrinks with the same
first order, with an assertion at singleton failure. There is no need to
assume the displayed counts of groups or bins. On a padded board n use
B(lo)−lo+1. Each nonunit pitch takes the larger of the free stock and the
maximum over both orientations and every pivot on the root line. A half
range for the root is safe only because both arm orders are then used for
the ordinary calculation too. All w failing distant must meet the target
at some u in {t,min(t,n)}. The balanced rectangle at fixed span k clips its
short dimension to min(a+1,b−w+1). Until binom(k,2)>W−2v it grows. Beyond
that switch, twice the unrounded bound has increment
2 min(floor((k+3−w)/2),a+1,b−w+1)−k. This is nonpositive for w≥3 and
otherwise changes from nonnegative to nonpositive at twice the shorter
capacity. Projection, testing the switch and successor and the bend, and
allowing no rooted slot therefore suffice. As V rises by Δ, both v and
the joint cap rise by at most Δ. The nonnegative coefficients sum to t−3,
so even after taking the floor and optimizing the increase is at most Δ
in row units. This justifies the advancement by goal−upper. The all-distant
exit covers all larger sizes at once.

## Infinite height and minimum four, pp. 38–43

**Large omitter.** In infinite/omitter.py constants (line 24), require
U(k) ≥ k²/4 for 16–255 and the corresponding sieve subtracting divisors
6,8,9,10,15,25 and primes from 7 onward ≥ 2(k+1)²/5 for 32–255.
The lists include any necessary divisor, and a divisor at or above k
charges zero pairs. The reciprocal-square sums for primes and the second
list through 43 plus 1/86 are below .460 and .140 respectively, by direct
addition (below .4596 and .1304). Integrating over preceding intervals of
length two covers the odd tail. For k≥256 the correction to the resulting
.27 and .43 multiples of k² is at most (1+log k)/(2k) ≤ 7/512, enough
even for .4(257/256)². The finite assertions, the sum of reciprocal squares
from 2 to 100 plus .01 below .645 and the exponential lower sums through
degree 15 at 6 and 11/2−1/3 are the scalar checks. For the reciprocal bound
one can sum through 20 (<.596164) and majorize 21 through 100 by
2/41−2/201 via the convex integrand on centered unit intervals.

Here s0 ≥ 36. At a≥s0, deletion count j≥2 and k=a−j≥a/2, the minimum
of j(a−j)²/4 occurs at j=2 or a/2. Both endpoints exceed .4a².
For k<a/2 the consecutive-pair bound suffices. For j=1 the off-grid price
also suffices. Any gcd at least six has a divisor on the second sieve
list. For gaps 2–5 the first sieve pays at least 7t/12 at t=.4s0².
The aligned span forces d≤N/s0. Two edge groups of five per orientation
per pitch give total loss at most 20(N/s0)5t/12 ≤ tn/4.

The unit-square comparison in (10.1) uses convexity with midpoint value
(u+2−i−j) positive part. Balancing maximizes each diagonal and minimizes
the two cubic deductions. The balanced derivative changes sign at
(u+1)/2. The remaining errors combine with D3(n) to at most un beyond
n³/6+u³/12 since u≤n. Maximizing the omitting rectangle area minus aw
gives Φ by setting its derivative (b−w−σ)₊−(w−σ)₊−a to zero or taking
the endpoint. Its slope in the first argument is at most half that
argument. Thus Φ(a+b,σ)−Φ(|a−b|,σ)≤ab, covering a free residue as well
as either root orientation. The same slope bound makes g and the ordinary
stock nondecreasing in x since the inverse-square sum is below .645.
Centered integration through N/3 bounds the nonunit rounding error by
(log((2n+1)/9)+1/3)/n, decreasing and ≤5.5/676. For ordinary stock,
the extra omitting column costs at most nw against n−nw for the rooted
edges. The error here is just 1/n.

The joint estimate uses θ=(1−w)²/2. A missing rooted slot pays for its
possible uncovered pair at that price. The product of the two free arms
is at most (a0+b0−nw)²/4 ≤ θ(a0+b0)²/2. Combining θ times the pair
budget and the remaining crooked allowance gives the second bound K
after maximizing the quadratic of p. 40. With A=b−σ−2p and D=1−2p,
the three candidate displacements are 0, A/D and (A+σ)/(D+1).
They lie in [0,1] in their respective regimes. At fixed displacement the
dependence on v has derivative 2w−w² ≥ 0 and on σ has derivative
−w+(w−σ)₊ ≤ 0.

For t≤n, the expression in small (line 100) is convex over [27/20,8/5].
Discarding its negative quadratic term, upper bounds in thousandths for
the two endpoints are respectively 229+45+52+162+12 and
163+88+62+162+12. Every term is strictly below its rounded allowance.
For t≥n write the majorant as g+j+α(1/4+v−j). Raising α first is safe
because j≤1/4+v. Its replacement min(1,1/(.4·676·σ²)) bounds n/t
since s0=nσ+1. The error is
5.5/676 + [2(1−α)+α+α+1/4+5/4]/n ≤ 9/676 including the target margin.
The small strip up to σ=1/16 costs at most .645/4+1/4+1/16 < 329/676
before that error. In large and majorant (lines 75–99), require every
lower corner (i,j)/224, 0≤i<112 and 14≤j<224, to have the upper value
strictly below 329/676. The corners use high x for stocks, low x for K,
high σ for v and low σ for stocks, K and α, with 0≤α≤1. All Φ terms
beyond d=15 vanish, including equality. These are 23,520 closed boxes,
without sampling an infinite set of orders. This last comparison remains
open here.

**Small omitters and intrinsic rates.** A common point permits adding n
rows, giving B−n by Lemma 2.3. Otherwise choose the actual largest and
second largest shortest-omitter sizes s,r counting ties. Below r all
crooked rows share a prescribed pair and cost at most n−2 rows by 4.3.
Each long crooked row pays min(i,δ) into Wi and at least the corresponding
intrinsic price. Summing its deficits gives (10.6) and (10.7), with n
instead of n−2 safely. All ordinary covered triples are unavailable.

In infinite/rates.py lines 13–63, run(k) sums φ(d)(k−d) from d=2 to
k−1, counting good triples at their unique hull pitch. At most
floor((a−1)²/4) AP triples exist by counting around each middle rank.
The convex increments of run give the bound using its ratio to k−2.
For the rank test each pair is a consecutive edge in at most one run
at its spacing. The total weight is a binom(h,2)−binom(h+1,3).
The code rounds up the required coefficient over each u=3 through k
for every tested positive denominator and rounds down the resulting
good-triple cap. Skipping this strengthening cannot invalidate a lower
bound. At k=2 there are no good triples. For 7≤a≤255 and 1≤i≤5
the slice ends at k=a−i inclusive. Require positive nondecreasing
prices in i for every suffix initialized by floor(19i·256²/100),
and 50 times each direct minimum ≥9ia² from a=30 through 255.

For a≥256 and k²≥5a, k≥36 so even the above sieve implies 2k²/9.
The product with a−k has an interior maximum. Its normalized endpoint
values at √(5a), a−i are ≥10(1−√(5/256))/9 and
2i(251/256)²/9, both greater than .19i. For k²<5a each primitive
index triple has two mixed-parity pairs. Counting at most k−2 thirds
per such pair gives at most a²k²/32 good triples, also true at k=2.
The remaining a³/96−a²/2 suffices. Thus the tail used in rates and
the uniform .18ir² bound for r≥30 have the claimed domains conditional
on the finite sieve and direct prices.

**Orders 1000–14399.** In infinite/short.py group and main (lines 85–end)
I read 16 full rows of ten endpoints and seven more in bands.txt, increasing
from 1002 to 14399. The first lower end is 1000. Each later lower end
is the prior upper end plus one. Both monotonicity checks and the final
endpoint are required. For an upper end n the last allowed s is
floor(isqrt(729n−1)/20) because 400s²<729n. At n=1600, for example,
54 is equality and the result is 53. Padding leaves r,s unchanged.
The target is 1+binom(lo−1,2)+floor((lo−1)/4)=B(lo)−lo+1.

For every r=4 through that s bound, large/profiles.py stock and genuine
use the total-start triangle minus the two wings and sum nonunit
pitches through floor(N/(r−1)). Positions of a fixed pair in shorter
APs give at most binom(r,3) extra. Lemma 5.1 orders a shortest row by
maximal short support. Different support leaves an omitter through
the first site. If supports tie, an omitter of both hits the site
placed second. Thus after the first list of size at most s each further
list has at most r−1 sites after exclusions. Extending to r terms is
safe since 2s+1≤n. In corrections and excess (lines 52–78) the prime
sieve, first-prime rank and remaining-prime count implement (4.7).
Only gaps ≤floor(N/2) can occur twice at one root. At q=1 use zero.
In support and uncovered (lines 29–50) a shorter-arm extension adds
the axis price, the crossing rewards for spans k+1 through the new
total and the change in the one-side deduction. Balancing maximizes
each crossing diagonal. Beyond 2u+5 the crossing rewards vanish and
the one-side increment is at least u, so the truncation cannot hide a
larger value. Each trial u gives a valid bound.

For each interval start p, require the final integral cap c to satisfy
p ≤ min(S(n,4),B(lo)−lo+1−G*−c). This bounds every intervening ordinary
count because the entire calculation assumes only P≥p. The first
untested integer follows immediately. At r≥7 the index j in the loop
implements i=j+1. The accumulated caps count defects through j and
the successive price differences multiply the same cumulative counts.
Stopping as soon as the full remaining interval fits is safe. The
reported 31,669 intervals and 97,132 calls do not establish these
inequalities.

**Strongest attack, the call to §22.5.** I tried to lose ordinary
witnesses when passing to the long family, to exploit the rising side
of the cut quadratic and to undercount cliques spanning two marks.
The call uses large/near.py cap (line 177) only at m=r≥2u+2,
u=1 through 4, H=n, with p replaced by
max(0,p−S(n,4)+S(n,r)). The shorter ordinary intervals occupy at most
the subtracted difference by length. No data for orders through 999
or proposition about their exclusion enter this call. Both returned
components matter internally because the count is clipped by the label
bound. Here is my check of pp. 160–164 against this helper.

* For k=m−u, all pitches up to floor(N/(k−1)) occur, with at most
  min(d,n−(k−1)d) usable lines. A common t1-block makes a shared label
  impossible. Either the original run extends or each of its t1−1
  gaps needs q−1 extra sites, exceeding u. After removing denominator
  classes through i the same test works at ti. The exception charge
  accumulates Tφ(i) only at divisors of d. For the edge alternative,
  k≥2t1−3 gives a common t1-block on one of two sides. Each repeated
  label forces a shared first subdivision for a prime dividing d
  through u+1. One row per such prime suffices. In extra, a repeated
  edge for fixed label is determined by its offset, with at most two
  owners. The omitted final endpoint of the offset loop is divisible
  by q and could not qualify. This bounds the multiplicity both per
  line and on the board.
* In exposure and local (lines 7, 73), the joint length and trim test
  ensures ti core terms, and binary search finds the least union
  length accommodating the surviving ordinary count. Outside that
  union are at most two pieces, giving the extra one in v. For cuts,
  identifying any j selected sites toward the common point preserves
  order across a pending cut, with at most w common starts in merging
  columns. Thus P′≤(n+1−j)²/4+wj for **each** j up to the actual
  count. When the smaller root matters its floor is exactly
  n−2w−isqrt(4(P′−w(n+1−w))−1), also at a square. Otherwise cuts
  returns n. A nonfar owner either uses exterior labels or its first
  interior label is a cut. In the latter orientation some interval
  starting by R−w sees ti terms, so interior labels lie past the
  pivot. Earlier ends miss all labels and must start by R, whereas
  later ends must start past R−w. Opposite far cores cannot share the
  block, with the extra P′>S(2w,L) condition in edge mode. A far
  core forces r′=(k−ti)d+1 sites before the ordinary union. The test
  P′≤S(n−r′,L) protects the discriminant in extreme. Removing early
  intervals and one cut per nonfar owner leaves Q as in the paper.
  For Q>0 put j=(isqrt(8Q−1)−1)//2, the least j with
  binom(j+2,2)≥Q. One interval has length at most the compressed
  board length minus j. Far owners hit it at distinct surviving
  labels. Restoring nonfar owners costs at most the removed sites.
* When no far core is possible, opposite interior sides allow at
  most w starts per affected end, or 2w−d for edge cliques. The
  edge code takes the **larger** cut allowance. On one side use the
  ordered first-cut blocks of p. 161. Running maxima of witnesses
  keep the lower bounds on later starts. Capping by A′−w cannot
  reduce an upper bound below the total starts available. Telescoping
  leaves wB′+x′B0+(A′−w−x′)K. If B0=K the ordinary cut estimate
  applies to all interior labels. Otherwise B0+K≤B′, and the test
  8P′>(n+1+w)² forces 2x<A′−w. Replacing K by B′−j and assigning
  the other j columns the smaller coefficient works for every
  j≤B′−K, including ceil(L′/u). Extra exterior sites allow the
  entire intermediate range of the shifted cut inequality on
  n−r′. The real smaller root is convex there since the radicand
  is (v−M′/2)²+P′−M′²/4 with nonpositive constant term. The
  endpoint bonus u−1 covers flooring before multiplication. The
  guard failures in many relax to n or retain the base bound when
  the alternative is impossible or u=1.
* Shortening by t−1 turns blocks into intersecting intervals. Greedy
  marks are at least k−t+1 apart, and marks for cores containing one
  site all but the last lie in the preceding t−1 sites. This yields
  c and f in local. With w=fa at most w cores contain a site.
  Counting label incidences directly, or after shortening with
  (t−1)g lost per core, gives the minimum in small. Counting earlier
  intersecting cores at left endpoints for M′≥w gives at most
  (w−1)M′−binom(w,2), hence its quadratic and larger-root floor.
  For fewer rows the code allows w.
* In at_pitch (line 127) more than z rows force a label in the
  clique union from each row whose core misses it. Otherwise that
  row must hit more than h disjoint labels, exceeding its sites or
  its core-line allowance plus u. At most Z rows of any clique can
  label a fixed such union. Thus unions above B meet and share one
  site, giving the f-clique removal. The sharper branch requires
  t=f=2 and B>z, hence V>h and h≥W. For disjoint marked witnesses
  each has more than W sites and there are at most u+1 of them.
  The first cut splits off one edge clique. With two marks, the
  cores ending at the first and those through the second miss the
  opposite witness, costing at most 3B additionally. With at least
  three, every core through any mark misses a witness by the length
  bound. The latter branch requires u≥2. bulk uses maxima across
  these alternatives. With only one large line, all other lines
  spend one label outside themselves. With several, a different
  line witnesses the Z cap everywhere. The c=1 refinement restores
  b·e exceptions and uses the same outside-label loss on the
  remaining lines. Componentwise minima are only between simultaneous
  bounds. Total labels lie between count and u times count.

**Orders from 14400.** I checked the surplus ratio in infinite/scaled.py
independently. Replace the t distinct primes in increasing order by
the first t. This preserves ρ and η and only lowers totients. For t≤10
the even argument 2^a times an odd part with j distinct primes has
allowance 10j before deducting φ. The positive totals for odd prime
supports {3},{5},{7},{3,5},{3,7} are 20,8,4,16,8, including all powers.
Others vanish since the next base totient is at least 10j. For odd
supports add 5 times the index of the least prime, with 2 indexed zero.
The one-prime totals from 3 to 29 are
22,16,19,20,23,24,27,28,27. The only two-prime totals are 18,13,5,1,6
for {3,5},{3,7},{3,11},{3,13},{5,7}. Three primes already give at
least 48 against 35 when starting at 3 and at least 240 otherwise.
Thus the total at t=5 is 56+77+42=175, and through ten at most 305.
Smaller lists only omit terms. For six or more primes the denominator
is at least 30031. For t≥11, φ(d)²≥d/2 gives at most 2(10t)³ total
before division by the primorial. The ratio starts below 7/576 and
decreases since each new prime exceeds ((t+1)/t)³. The largest relaxed
ratio is 175/14400=7/576. The recursive visit includes every exponent
with φ<10t and omits the unit. The program uses its maximum directly.

For Lemma 10.2 a shared six-term block forces disjoint label sets
since a subdivision requires at least five extra terms. Owners of a
fixed label have disjoint possible block starts, at least h−4 each.
Two cliques above z with disjoint unions would force more than z
distinct labels in a line of length at most T. Thus they share a
common site across all such unions. Two blocks through it cover the
removed cores, or one on a line of length ≤2h−4. Each block costs
at most n rows. Remaining cores through a site number at most 2z.
Counting earlier overlapping cores, label-core incidences and shared
labels gives at most 20z+4n/(h−4) remaining rows per pitch. Summation
gives p. 42 including the harmonic error.

In scaled.py check (line 33), require the exponential partial sum at
10 through degree 29 above 14400 and every one of 162·257=41,634
rational bounds below 1/2−5/(4·14400). For 0≤b<162 and 0≤j≤256
use r/√n in [b,b+1]/120 and P/n² in [j,j+1]/1024 clipped at
(14401/14400)²/4. The strict upper bound on s omits no last r cell.
The trial supporting slope is isqrt(4096j)/1024. The nonunit error
(log n+1)/n decreases. For b≥30, r≥b ensures h=b−5≥25 and each
row with at most four deletions has at least h+1 core terms. With
a* = .18(b/120)² one can use intrinsic prices i n a*. Bounding
each of the four cumulative counts by the resulting L in (10.6–7)
gives the smaller of the two five-unit bounds in the code. Below
30 the first-contact bound alone suffices if the same comparison
passes. In both infinite branches n²/2−5n/4 ≤ B−N. I have not evaluated
the full array.

## Unrestricted star, pp. 43–50

Use star/thresholds.py with the first endpoint at least n for 32–239.
I compared all 37 entries with p. 43, including 21 at 32, 20 at 33,
24 at 49–50, 21 at 51, 19 at 52 and 18 at 53–54. At 15–31 take
ceil(2n/3). From 240, 300, 500, 1000 take ceil(σ₀ N), with σ₀ respectively
7/50, 3/25, 1/10, 3/40. Taking the least applicable ratio is safe only
on this last decreasing list.

A singleton would miss the omitter. A sole omitter can be replaced by
the singleton. If at most N pairs and triples occur, their removal preserves
s0, and the second height column suffices. At 676–999 compare .10N with
1.35√n at 676, and from 1000 compare .075N there, since N/√n increases.
Otherwise p≥2 pairs or T≥N triples. In the first case every omitter
contains the leaves. Their common intersection is an AP by intersecting
the AP traces on one of the at least two omitters, so p+y≤N for y crooked
omitters. In the second case deleting vertices of original degree ≤1
loses at most one edge per deleted vertex. Cauchy on remaining degrees
gives an original edge with degree sum ≥4T/N. Omitting either endpoint
forces all its neighbors. The bound max(1,N−1−deg) exceeds N−1−deg by
at most one per endpoint, accounting for the two borderline units in
3N−2−4T/N. Thus for m missing edges the bounds in (11.3) follow, and
the complement of each omitter gives binom(N−s0,2)≤m.

In the payment argument all deficiencies of larger crooked rooted rows
are missing edges by privacy. The enclosure argument gives a second
available deficiency or an interval assignment when an enclosed gap is
used. With an opposite-parity pitch-two omitter, the least absolute odd
term in a crooked row has an incident deficiency. Otherwise all other
terms are multiples of it by the gcd test, and filling to the two extremes
makes an AP. In an AP trace across an enclosed gap an odd endpoint still
has an adjacent deficiency outside the enclosure set. Thus the capacities
1−θ on other missing edges and θ on even-even ones suffice with θβ extra
and the assigned intervals. A covered primitive non-AP pair cannot pay
for a deficiency, and completion of the rooted rectangle charges at most
one new such pair per missing slot. Excluding the three AP positions
removes the possible short mixed slot. With ordinary omitters the three
lists of AP pairs on p. 45 miss an interval starting at c. At θ=0 use
the unmodified capacities and the first list to absorb one per pitch
with a≥2. This proves (11.6) conditional on the zero-discount inequality.

At 15–31 any three omitters meet in at least two sites. Ordinary
intersections are transitive because overlapping ordinary traces meet
in consecutive sites. With several classes all between-class intersections
are pitch two on one parity by the three-row condition and connectivity.
Their interval unions in each row overlap pairwise in at least two
sites. The rightmost left endpoint and its successor supply the shared
pair. For 15–239, with no nonunit genuine omitter a common pair therefore
needs only the support correction below, since p≤k for nonempty ordinary
intersection K. With no ordinary omitter, the rooted family alone admits
the missing incident pairs and singleton, so p+y≤N+1 suffices.

At n≥240 and s0≥N/2+15, retain omitters with a longest run longer than
ceil(n/2). The runs overlap in consecutive sites, so a site outside a
chosen longest run cannot be shared between retained rows. This costs
at most N−|U| crooked rows when ordinary omitters occur, and at most
N−ceil(n/2) otherwise. If p≥2 the no-ordinary case already follows
from p+y≤N. For p≤1 the latter private-site bound suffices with q
discards. A discarded row contributes at least N/2+42 by telescoping
gap weights. All rows using one consecutive positive-weight pair have
the same forced pitch in each mutual intersection. Each then needs
at least s0−ceil(n/2)≥14 private sites outside its run, so the group
has size at most N/28. Summed weights give fewer than N/4 discarded
rows. There is no extrapolation from 239 in this argument.

**Finite star obligations.** Require star/finite.py check_constants
(line 23) over 15≤n≤239 and 1≤g≤N to give the best-prime support
≤floor(N/4). common/grids.py support, repeated and coefficients use
all divisors and the room floor on the original board, with g=1
separate. For 10≤j≤239 require
binom(j,3) ≥ b_j = binom(j−1,2)−floor((j−1)/2) ≥ U(j−1)>0,
and max of the sieve product and run bound at least b_j for
3≤k≤j−2. The first inequality covers k=2.

At 32–239 bounds and bins (lines 37,65) use sizes s* through N,
each suffix minimum and the ceilings and slopes on pp. 46–47.
The non-AP triple budget on the exterior loses at least
floor(N²/4)−N AP triples. For the one-deletion adjustment,
large/triples.py lines 132 onward counts bad pairs by their exact
gcd g≥t. Positive multiples in [t,t+k−1] start at g, so totients
through floor((t+k−1)/g) count each such pair exactly once.
At t≥k−1 there is at most one. At fixed gap, pitch and orientation
the end positions are distinct. Relative to the earliest end u,
at most t are below u+t. A later end at least u+t must have its
core starting at or after u and hitting u+t. Length ≥t+2 forces
its end strictly above u+t. No two later ends can differ by t or
more, since the last core would miss the earliest row. This yields
4t over both orientations. The loop over increasing k pays the
current maximum for the pitches that drop out before revising it.
Off-grid midpoints need no refund. Lengths whose sieve already
covers the price may be omitted. This verifies the direction and
domain of refund, including zero price.

Subtracting slope times size gives a floor on the maximum total
size. At vertices with m_x>N−2 the degree is at most one. Else
D_x≥m_x except possibly m_x=1,D_x=0. Two exceptions force an
ordinary intersection of size n−3 missing two specified exterior
sites, so four possible intervals permit at most three exceptions.
Summing gives the rounded-up half bound of (11.7). The high-degree
edge bound adds ceil(N(y−N)/4). Sorted lower bounds, a persistent
maximum y and the largest complement allowed by each block's upper
end cover every m from zero through binom(N,2). Merging equal (Y,t)
keeps the smallest lower end. The required property is coverage by
these triples, independent of the reported 63,213 groups.

For each triple, star/finite.rs evaluate (line 111) must give <100
in hundredths at every split L+R=N. Modes 0–3 respectively use no
nonunit genuine omitters, none at pitch two but some above it, odd
pitch-two sites, or even pitch-two sites with the omitter oriented
positively. Their H values are N, ceil(n/3), ceil(n/2), floor(R/2).
The code clips by t≤H and raises m by binom(N−H,2). In mode 0 the
p≥2 branch was settled, and without ordinary omitters only y>N needs
testing. Two vertices with m_x≤1 would then give more than N−2 crooked
rows through their pair, justifying the extra degree-deficit test.
Other modes keep max(N,Y+1) for p+y. The table (lines 28–90) takes
both arm prefixes separately per price, skips even pitches in the
opposite case and uses the prescribed AP deductions, with odd indices
only where required. Mode 3 without ordinary omitters needs a positive
term in every rooted row. With ordinary omitters R≥t and c runs through
1 to R. Only opposite wings outside K can form edges or enclosure
pairs there. This gives the subtractions floor(b²/4) and, for even
sites, floor((R+1)²/16).

I checked gain (line 100) at the binomial switch. For m0>0 the least
integer h with binom(h,2)≥m0 is floor((3+isqrt(8m0))/2), including when
8m0+1 is square. Before the switch the objective increases. Beyond it
the increment is 100−p(L+floor(b/2)), so the projected point in the code
maximizes that part. If the switch exceeds R−1 the last endpoint is
tested. For instance L=1, R=30, m0=6, p=40 gives switch b=3 and scores
140,160,140 at b=3,4,5. Testing only the switch would underprice this
example. The 14 prices include both 0 and 50. The integer condition
<100 suffices, with no need for the reported maximum of 84 at 42.

**Unbounded star obligations.** In star/angles.py wheel (line 18)
require the prime sum through 1000 plus 1/1998 below .453, the six-prime
inclusion-exclusion proportion less the tail above .600, twice the
positive nonunit reciprocal sum below 1.5, and the crossing constants
.64 and 1.4 on divisors of 30. Squaring the two-sided multiple counts
costs at most 4h/d in a positive term. Halving removes order and leaves
at most one diagonal unit plus three AP exceptions. For crossings,
one multiple count rounds down and the other differs by less than one,
giving loss at most h/d. These give (11.8) at h≥1600. In medium require
2000D≥607h² before deductions for each split at 288≤h<1600 and
100(C(r,b)−C(r,r))≤61r(b−r)+100b for 0≤r≤b<1600. In beyond require
positive H and the p. 48 endpoint inequality in each of the nine
columns at both 288 and 1600. Completing the square with r≥z0 h−1
gives (Hh+2)²/4 and the normalized left side decreases thereafter.

In tiny (line 66) require the integral F−D bound for all splits
3≤h<288 and 0≤w≤b. There are binom(290,3)−10=4,022,870 choices.
Short slot removal subtracts all i+j<3. The skip 2F≤D leaves no
positive excess at any discount. The angles are sorted by z0, so
breaking at z0 h>w is valid. For (100z0,100θ) in
(0,14),(2,17),(8,22),(11,25),(14,28),(19,33),(21,35),(27,42),(34,50)
the sums of running-maximum increments divided by h must be ≤
120,100,140,140,150,160,150,150,140 respectively in hundredths.
At most floor(N/h) pitches pay each increment. The z0=0 large-span
test also implies the needed zero-discount inequality there.

In star/scale.py Price and run (lines 39–end) require the four degree-25
exponential sums to exceed n0/3 at 4.39,4.61,5.12,5.82, the reciprocal
bound and start guards, then min of (11.9),(11.10) ≤0 for both parities
throughout x,z≥0, x+z≤1 and σ₀≤σ≤1/2+15/(n0−1).
The half-cell area error is at most 1/8 from the three triangular
terms. For nonintegral pivot index w, translating by ({w},1−{w})
accounts for the two forced flanking terms. The translated sides fit
the same rectangle. On free lines balancing maximizes area.
The pitch cutoff floor(1/(σ−e)) uses the lower σ and largest e.
The affine subtraction inside G0 has total slope bounded by the
inverse-square sum, so maximizing X and the separate areas is safe.
In the missing-edge bound, minimizing
max(μ,(x+τ)²/2)−τ²/4 over τ≥0 gives the switch (√(2μ)−x)₊.
Combining with Q gives a function of μ with slope at least 1/2.
Since θ≥8e the total excess is largest at the lower μ bound.
Thus the positive term uses low σ and the missing-edge deduction uses
high σ, low x and an upper Q. The even reserve is smallest at low x.
The log divided by N decreases, and the other error coefficient after
substitution is nonnegative for every price. These facts justify
replacing e by each start value even at later orders.

The initial z intervals share endpoints. Only boxes with lower x+z>1
are discarded. Every needed angle has z0 at most the lower z, including
zero. An unresolved parity goes to both closed halves. Longest-side
ties prefer σ then z then x. Width below 1/100000 with a surviving
parity raises an exception. No depth-limited positive box can be
returned as settled. The four terminal counts in the paper are
diagnostic. I have no independent numerical evaluation of these boxes.

## Composition and dependence

There are no native L rows in the frozen subject. I have no live ledger
or later standings in this scope. I used the v1 statements and local
arguments for interval stocks and private triples (2.1–2.2), sparse,
clipped and supported pair bounds (4.1–4.5, (4.7)), ordering (5.1),
rooted exceptions and enclosures (6.1 and 6.3), the elementary sieve
and run estimates on p. 20, the definition of cuts on p. 22, and
§§22.2 and 22.5. The latter two were checked at their actual calls
above, independently of the finite §22 conclusion. Lemma 2.3 is an
assumed input where used, including its finite sign and prime checks
in initial/check.py. I read the paper's local proofs of the other
ingredients to check the portions used here. I have not independently
reviewed the cited literature or the full proofs of the other stages.
The local arguments suffice to identify the interfaces without treating
the external literature as independently verified. The logical order is
the elementary estimates, then finite and analytic height, minimum four
and unrestricted star, then the consumers. None of these three stages requires a
transversal result to establish the height or star premises.

The following are checks of the transfer of the bounds, leaving the
consumers' own exclusions open.

* On a family with no common site, the maximum and second
  maximum of shortest-omitter sizes, with ties, equal s and r.
  Deletion cannot shorten a site's minimum. If all witnesses disappear
  in a minimum-four tail, augment at the resulting common site and
  use B−n. Padding an original order ≥2 preserves the two thresholds,
  but does not justify strictness on the larger board.
* In §§17.9–13, 20.6 and 21.1 use the first column on the original
  strict family, giving s≤9,13,14,15 starting at 28,31,61,71. The
  uniform relaxation 15 works through 79. At 34–36 the target B
  requires the **second** column, which also gives 13. These limits
  match five/retained.py cases, five/distinguished.py prepare,
  six/coverage.py and four/check.py coverage. In §18.4 the family
  after removal of up to four triples has at least B−3 rows, so
  (9.1) forces every shortest omitter to have size ≤7 at 24 and
  ≤8 at 25–27. Reinserting one original triple cannot increase these
  limits. The threshold is for the enlarged family and the count
  excludes the reinserted triple.
* In §19.4 and 19.11 removal of t≤n−2 triples leaves at least
  B+1−t>B−N. At a site attaining s either a surviving omitter is
  at least that large or the common-site argument applies. The
  second column is therefore essential. In three/ranges.py threshold
  and verify_group and three/positions.py scan the 134–151 bound 22
  weakens 18 and ceil(n/12) from 676 exceeds 27√n/20. Taking the
  maximum cutoff minus one over original orders covers the drop
  after 675. At 20–22 the ≤5 input in three/check.py book_limit is
  a separate omitter hypothesis. At 23–24 and 25–27 the second column
  gives 8 and 9. Proposition 10.1 from 1000 leaves room to restore
  all t, and also supplies the last row of Table 1 directly.
* In 22.1, large/check.py upper_s uses 15,16,17,29,33 and
  isqrt(4n−1) from 80,130,141,152,380,576. These are safe relaxations.
  At 576 the integer value is 47. A range with s≥28 on 152–249
  is impossible on the original order, and the special leaf tests
  the order and lower size. The padded order test checks the ceiling
  over each source range. The actual compressed trees remain outside
  this review.
* In §§14.6 and 19.1 the relevant root has an omitter by absence of
  a common point. Its minimum is at least four and is strictly below
  the star threshold in any strict family. pairs/one.py panel and
  one.rs main use 4 through threshold−1 for 28–51. The no-nonunit
  subcase with two leaves can use the common-pair reasoning in
  §11.3 even below the star threshold, since all short rows here
  are rooted and the shared pair is given. three/check.py LAST and
  three/links.rs main, inspect use the per-order limits for 28–239.
  The separate 13–27 mode uses n−3 and needs no extrapolation of
  the star lemma. The 240–999 loops stop at 299,499,999 and use
  floor((numerator·(end−1)−1)/denominator) within each band.
  From 1000, s0<ceil(3N/40) implies s0<3N/40, so V≤3n²/40.
  These uses do not replace a specified site's minimum by a larger
  global maximum.

## Arithmetic, falsifiability and limits

All Rust indices here are bounded nonnegative coordinates before
conversion. At order at most 675, t<230000, rectangle areas <460000,
D3<52 million, and each prefix reward <1.1·10¹¹. Even bounding every
pitch by a full-board rectangle leaves their price-weighted sum below
8·10¹³. Debt is below 10¹² even with 675 pitches, 675 labels per
group and price 230000. The signed formulas have ample i64 room.
The contact sentinel of 10⁹ is only used through 151, where a complete
single list costs below two million. Extreme offer sentinels are
compared, never added. In star the largest arm index is 238, counts
are read in the generated order, price at most 100, and even 80
full-board tables of single-rectangle rewards total less than 5·10⁸.
The negative profile sentinel is below any genuine score and the empty
ordinary profile is only consulted when R≥t. The integral square roots
have nonnegative arguments on their stated branches. Python uses
arbitrary integers, mathematical floors or exact fractions throughout
the decisions. A one-unit change to the goal can matter. No statistical,
density, limiting-convergence or sharpness inference was used.

The v1 supplement's root command for the restricted stages is
`python -I -B -S verify.py --only bridge infinite star` in the original
complete extraction, with 64-bit CPython 3.12.10, assertions and lzma,
and 64-bit Rust 1.99.0, edition 2021, overflow checks. This is a source
locator for a prospective replay. The reading copy lacks the original
manifest and typesetting files and renames the programs, so that command
is not a replay on this copy. The driver also invokes review.py and
inventory.py, whose own complete checks I did not audit. The stage
drivers start fresh subprocesses through common/launch.py. The Rust
binaries are built in fresh temporary directories. The infinite imports
do not call large/runtime.py worker. No long-lived answer worker is needed
by these three stages. Python checks child status, the Rust star receiver
requires each order in sequence, a positive count and exhaustion of input,
and the outer driver checks status and the last stage line. An arbitrary
subset of plausible groups could pass the Rust input format. Coverage
comes from finite.py generating and sending the entire stream in the same
checked invocation. Neither the number of groups nor reading a log could
substitute for that invocation.

Examples of rejection include an allowance V(ℓ)−1 at an unresolved
bridge pivot, a failed singleton in middle, a nonadvancing p in short,
a missing last band, a bound equal to a strict rational target, an excess
of 100 in star, or a surviving parity below the scale split limit. A
failed or interrupted process leaves the obligation open. I found no
cached verdict consumed in these paths. I did not observe the completion
lines `PASS finite bridge`, `PASS infinite ranges` or
`PASS unrestricted star`. I hold the run claims, specific numerical
maxima and all deductions depending on the unverified finite comparisons.
The independent arithmetic and deductions above are the extent of the
replacement evidence.
