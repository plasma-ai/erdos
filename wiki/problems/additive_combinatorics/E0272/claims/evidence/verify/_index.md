---
name: problems/additive_combinatorics/E0272/claims/evidence/verify
desc: |
  Reviews of O’Keefe’s proof for Problem 272 cover the mathematical
  implication, the individual reductions and the finite comparisons.
created: 2026-12-22T07:50:36Z
updated: 2026-12-22T08:56:27Z
---

# problems/additive_combinatorics/E0272/claims/evidence/verify

[[problems/additive_combinatorics/E0272/claims/evidence/_index|..]]

[[problems/additive_combinatorics/E0272/claims/evidence/verify/driver|driver]]: The review tests the verifier, its inventory and the transfer of bounds.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/driver_grade|driver_grade]]: The grade checks the tariff comparisons and limits of transcript checks.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/execution/_index|execution/]]: The execution review and grade test the observed finite comparisons
in O’Keefe’s supplement for Theorem 1.1 and state their assumptions.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/five|five]]: The review gives a conditional alternative for Lemma 18.4 at 24–27.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/five_grade|five_grade]]: The grade checks the alternative and the minimum-five reductions.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/fourb|fourb]]: The review examines minimum four and the shared prices and colorings.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/fourb_grade|fourb_grade]]: The grade identifies which short sweeps must close without area bounds.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/height|height]]: The review traces the height and star bounds and the infinite range.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/height_grade|height_grade]]: The grade tests the threshold changes and the analytic extensions.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/large|large]]: The review examines the local estimates and the trees for 80–999 sites.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/large_grade|large_grade]]: The grade corrects the first-contact sum and checks an individual leaf.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/pairs|pairs]]: The review examines families with a two-site transversal.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/pairs_grade|pairs_grade]]: The grade checks the replacement rule and limits on reply validation.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/six|six]]: The review examines the prefix and minimum-six bounds on 37–79 sites.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/six_grade|six_grade]]: The grade tests the restricted prices, sweeps and uses after deletion.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/start|start]]: The review examines the construction, small orders and shared estimates.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/start_grade|start_grade]]: The grade corrects the vacancy saving and one omitted divisor case.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/teen|teen]]: The review examines the small-order charts and empty intersections.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/teen_grade|teen_grade]]: The grade checks the chart domains, dual bounds and repeated supports.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/threeb|threeb]]: The review examines the triple cases, including the printed count on p. 124.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/threeb_grade|threeb_grade]]: The grade checks the prefix margins and the uses of the triple cases.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/twenties|twenties]]: The review tests the exclusions at orders 20–27 and the support prices.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/twenties_grade|twenties_grade]]: The grade checks the two-label estimate and qualifies the omitter count.

[[problems/additive_combinatorics/E0272/claims/evidence/verify/whole_claim/_index|whole_claim/]]: The whole-claim review and grade examine the implication from the finite
bounds to the exact maximum for families of distinct subsets.

***

The [[problems/additive_combinatorics/E0272/claims/evidence/verify/whole_claim/_index|whole proof review]]
and the [[problems/additive_combinatorics/E0272/claims/evidence/verify/execution/_index|execution review]]
address the implication and its numerical premises respectively.
The [[problems/additive_combinatorics/E0272/claims/evidence/_index|evidence summary]]
explains how the two grades and the operator’s record fit together.

## Scope of the focused reviews

These reviews ask what follows **if** the specified finite checks give
the required bounds. Hand arguments replace only the inequalities they
prove. Reviewers inspected source text and, in some cases, individual
certificate records. They left execution and the remaining numerical
results as hypotheses.

Use $n\ge1$ sites $0,\ldots,N$ with $N=n-1$, translated by one for the
problem. Rows are distinct subsets. Intersections of different rows must
be nonempty arithmetic progressions (APs), including singletons and
pairs. A row is genuine if it is an AP and crooked otherwise. An
ordinary row is an interval of pitch one. Write $m$ for minimum row
size and put

$$
B=1+\binom n2+\lfloor N/4\rfloor=\binom n2+\lceil n/4\rceil,\qquad
M=B+1,\qquad D=\binom n3-\lfloor N^2/4\rfloor.
$$

A strict family has at least $M$ rows. When no site is common to all
rows, take the size of a shortest omitting row at each site. Write $r,s$
for the two largest sizes in increasing order, keeping ties. An empty
prefix of rows has all sites common.

The [focused subject](../assets/focused/subject.md) preserves the Statement
and Formulation of [[problems/additive_combinatorics/E0272/_index|Problem 272]]
(lines 25–32) and the Claim of
[[problems/additive_combinatorics/E0272/claims/2026_12_14_okeefe|O’Keefe]]
(lines 24–28), frozen at 04:56:43 UTC on 22 December 2026. No native
L-claim is a premise. The [focused scope](../assets/focused/assignment.md)
covered possible errors in the reductions, programs and uses of output.

The reviewers and separate graders identify their roles, isolation,
exposure and actual reading in the individual records. All examined the
material on 22 December 2026 UTC and identify the model as GPT-6. Each
grade records **PASS** for the corresponding focused review, subject to
its qualifications. The readers used the
[verification contract](../../../../../../../docs/verification.md)
as supplied on that date.

| Review | Grade | Main subject |
|---|---|---|
| [start](start.md) | [grade](start_grade.md) | Initial and common |
| [height](height.md) | [grade](height_grade.md) | Bridge, infinite and star |
| [pairs](pairs.md) | [grade](pairs_grade.md) | Two-site transversals, §14 |
| [teen](teen.md) | [grade](teen_grade.md) | Witnesses and charts, §15 |
| [twenties](twenties.md) | [grade](twenties_grade.md) | §§16, 18 and §21 uses |
| [threeb](threeb.md) | [grade](threeb_grade.md) | Triple cases, §19 |
| [five](five.md) | [grade](five_grade.md) | Occupancy and minimum five, §17 |
| [six](six.md) | [grade](six_grade.md) | Prefixes and minimum six, §20 |
| [fourb](fourb.md) | [grade](fourb_grade.md) | Shared bounds and §21 |
| [large](large.md) | [grade](large_grade.md) | Local bounds and 80–999, §22 |
| [driver](driver.md) | [grade](driver_grade.md) | All 13 stages and workers |

## Reading copies and locators

Devin O’Keefe’s *A sharp bound for families with arithmetic progression
intersections*, [version 1](https://doi.org/10.5281/zenodo.25211062),
14 December 2026, is the source of
[[../library/additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/theorem_1_1|Theorem 1.1]].
The application uses the construction in §2 and the upper bounds of
§3, Table 1, through §22. Section 23 is separate. The arguments attributed
to Yang, Li and Wu are read as given in this article.

- `okeefe.pdf` means `Erdos272-v1.pdf` with editorial and priority
  discussion on pp. 2–3 omitted from the reading copy. Page references
  use the article’s pagination.
- The [[../library/additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/evidence/_index|library]]
  holds `Erdos272-verification-v1.zip` from the same Zenodo record
  at the path in the combined subject.
  Its [[../library/additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/evidence/verify/computation_receipt|execution record]]
  is separate from the mathematical reviews. In those reviews,
  `supplement/` denotes the reading copy of the archive. Resolve `PROOF.md`,
  `article/INDEX.md`, `DATA.tsv`, `verify.py`, `inventory.py` and
  `review.py` at its root. Stage paths start in `check/` unless a
  record gives a narrower base. Program names acquired an extra `.txt`
  for reading. Compressed data kept their names and contents. The
  reading copy omitted the original manifest and typesetting tree.
- For every pair in the table **except** `threeb`, the
  [composition](../assets/focused/composition.md) and
  [computation schedule](../assets/focused/computations.md) are the
  versions in `assets/focused/`. The minimum-four records identify
  readings at 06:32:22 UTC supplied at 06:48:45 UTC. Bare `subject.md`
  and `assignment.md` in those ten pairs refer to that same folder.
  Bare report filenames in grades refer to this directory.
- The [combined subject](../assets/whole_claim/subject.md) and
  [whole-claim scope](../assets/whole_claim/assignment.md) identify a separate
  freeze at 07:24:41 UTC that day with the same statement extracts.
  Its [composition](../assets/whole_claim/composition.md) differs in
  the account of p. 124. Its [schedule](../assets/whole_claim/computations.md)
  is identical to the focused schedule. The [§19 review](threeb.md)
  completed at 07:46:02 UTC and its [grade](threeb_grade.md) used
  the combined reading set. Their scope was restricted to the
  conditional §19 argument and its applications.

## What the article prints on page 124

In §19.6, “Reduction to minimum six,” **O’Keefe prints $2^b-1$**.
The attribution of $2b-1$ to the article is wrong. This matters even at
$b=0$, where the printed bound gives zero. The example on 38 sites in the
focused composition satisfies the printed inequality.

Here $T$ is the sole triple and every quartet and five-set contains it.
A site outside $T$ repeated in two of these rows gives a four-site
intersection, since two distinct such rows cannot share five sites.
It is an AP. By intersection with an owner, $T$ itself is then an AP,
so the repeated site extends it at one end. There are at most two
such sites. Each quartet or five-set using only
repeated sites for its extras chooses a distinct nonempty subset of
them. For $b=0,1,2$ both $2^b-1$ and $b+\binom b2$ give $0,1,3$.
Each other quartet or five-set uses a distinct unrepeated site. Including $T$,
the number below six is at most

$$
1+(n-3-b)+(2^b-1)=n-2+\binom b2\le n-1.
$$

The §19 review and grade check this exponent against the printed page.
Their local example attains $n-1$ with $T$ the middle three sites of
five consecutive sites. Add one quartet for each exterior site and the
five-set formed by the two end extensions and $T$. This says nothing
about the size of a strict family. It confirms the mode 3 allowance in
`three/positions.py`.

The substitution language in the focused `composition.md`, lines 6 and
168–191, and “corrected” on line 316 of **both** `computations.md` files
reflect the same misreading. References to a repair in the following
records describe an equivalent count. They give no evidence of a source
defect. The line numbers count the original heading as line 1.

- `fourb.md` 89, 224 and `fourb_grade.md` 23, including the grader’s
  claim that the zero case needs repair.
- `five.md` 130 and `five_grade.md` 74, `six.md` 113 and `six_grade.md` 43.
- `driver.md` 9, 93 and `driver_grade.md` 9, 47.

The repeated sites in the nine-position argument of `twenties.md` belong
to a different support and price calculation.

## Short gains and Lemma 18.4

The [minimum-five review](five.md) and [driver review](driver.md)
identify a gap between two numerical tests. In `five/tariffs.py` 74–137,
let $\Phi$ be the maximum rational bound on the gain after activation
for a fixed order and kind over all certificate intervals. Their union
must cover every pivot from zero through $\lfloor(n-1)/2\rfloor$.
The aggregate predicate `check_short` compares a sum including discounts
and quartet costs. Four entries in the p. 81 table are stronger.

| Sites | Kind | Aggregate gives $\Phi<$ | Page 81 needs $\Phi<$ |
|---|---|---:|---:|
| 24 | 4 | 1495 | 1481 |
| 25 | 4 | 1615 | 1611 |
| 26 | 4 | 1739 | 1739 |
| 26 | 5 | 1597 | 1561 |
| 27 | 5 | 1773 | 1765 |

To use the printed table, check the maxima separately. Require the actual
`Tariffs n triples D integer gains` vectors at 24, 25, 26 and 27 to be
componentwise at most **[1480], [1610], [1738, 1560], [1764]** in that
order, with kinds 4 then 5 at 26. Equivalently compare each exact
fraction with the last column. Truncation toward zero preserves a strict
test against a positive integer. Neither the stage terminal nor the
transcript test enforces these comparisons.

For example, at 24 with $q=22$ quartets of which $g=3$ are APs, the
aggregate tests permit $\Phi=1492$. Yet the numerical envelope gives
$1892+1492+594+9\cdot22+3\cdot3=4185=15(M-4)$. This tests the inference
from the comparisons alone. The [grade](five_grade.md) also qualifies
the review’s example with 17 crooked quartets. At weight $h=198$,
parity forces a quintuple with a four-term AP, preventing discount 594.
At $h=197$ the type counts permit a bill of 4186. Neither calculation
exhibits a family of size $M-4$ or an actual certificate gain.

### Conditional alternative to the bills on page 107

In the prescribed-triple application of Lemma 18.4 the following argument
from `five.md` and its grade suffices with the aggregate comparisons and
the §17 pair and moment premises. It replaces the stronger bills in the
composition and `twenties.md` for this use only.

- At 24 a pair in every quartet gives $q\le22$ and $g\le6$. On p. 79
  the weight $h$ counts crooked quartets and crooked quintuples containing
  an AP quartet once, other crooked quintuples twice. Above 198 the
  discount is at most 579. At or below 198 it is at most $3h$.
  Only $195\le h\le198$, $q\ge21$ and at least 15 crooked quartets
  can remain. The grade justifies (17.3) in this range and shows that
  at most ten AP triples have external owner weight above ten. The
  transfer in (17.2) would then require incompatible bounds on the
  quantity $E$ of p. 79.

$$
h^2-\frac{(275h-880)^2/400+422950+5975h}{275}
\le E <2662+20h+\frac{768}{5}(h-194).
$$

At 198 the lower bound is $7275.41$ and the upper endpoint $7236.4$.
The derivative of the lower bound is below 107 throughout the interval,
while the upper line has slope $173.6$.

- At 25 and 26 with $q\le14$ and $g\le6$ the bills are strictly below
  $4536$ and $\max(4905,4875)$ against $4560$ and $4935$.
- If two pairs cover the crooked quintuples at 25–27, the bound
  $D+\Phi+21(n-2)$ is strictly below $4254,4687,5054$ respectively,
  against $4560,4935,5325$. Use kind 4 at 25–26 and kind 5 at 27.
  This excludes $r\ge6$ and forces a partial quintuple hit on a triple
  common to two or more quartets.

## How the reductions fit together

The [schedule](../assets/focused/computations.md) specifies the tests
for every input and reachable query, including calls from other stages.
Each use below retains the other premises of the composition. A bound
on an objective need only be strong enough for its use. It does not
establish a reported optimizer value.

### Construction, contacts and witnesses

Szabó’s construction gains one row per pitch through $\lfloor N/4\rfloor$.
A common site gives at most $B$ rows, or $B-n$ at minimum size at least
three by adding the singleton and incident pairs. Through order 12,
`start.md` needs the signed rank argument and both §13 exclusions.
Large-mask neighborhoods must have no $B$-clique. The graphs for selected
seven-windows must have no $M$-clique.

**Retained progressions.** The [initial grade](start_grade.md) corrects
two points in `start.md` 92, 97. For $d=2,3$, $d\mid g$ and
$2d\le g\le78$, p. 61 and `pairs/both.rs` save **one** per exterior site
on that line. The reserved union $W$ pays for sites in it. Each other
site gives a distinct missing shortest slot, also when $W$ is empty.
Three is the minimum slot length. Take the maximum of this arm sum and
competing savings. Include the chain ideals. The hand list misses
$d=2,g=72,x=36=2^2\cdot3^2$, which the source covers. Here $x-1=35$
pays for 12 and at most one boundary divisor before the extra ideal
credits pay for forced vertices. The grade supplies the general argument.
At order 39, gap 36, $u=18$ has room one, harmless for the unreserved
cover and prime-2 choice. At gap six the ideal $\{1,2,3\}$ gives 3 at
clip two and needs the half-integer argument.

**First contact.** The general formula in `large.md` 192–195 drops a
final $-2$. The [grade](large_grade.md) verifies (5.3), p. 13, and
`large/profiles.py` 82–85. For list lengths $A,B$ and $e$ exclusions,
before the smaller gap correction the base is

$$
\sum_{i=0}^{A-1}\sum_{j=0}^{B-1}(n-e-2-i-j)
=AB(2n-2e-A-B-2)/2.
$$

At $(n,e,A,B)=(80,0,1,7)$ this gives 525. The calculation
$3018<3180$ checks just the opening leaf.

In §5 the lists must be simultaneously disjoint outside exclusions.
Section 8 needs witnesses in a single legal enlargement at cutoff
$k\ge\max(5,m)$. Deletion can erase witnesses. Joint credits require a
positive ordinary floor and distinct covered vacancies, which cannot
supply hits. The smaller quadratic root requires feasibility of every
intermediate cut. Charge removals and intrinsic credits once, and reset
affected upper bounds when removals change. Excluding $Z$ gives only
$Z-1$ as a ceiling. Padding retains the lower-order target and requires
the hypotheses at the original orders. Reflecting a support can use up
the symmetry needed to reflect a pivot.

### Height and the two-site transversal

For minimum at least four, `height.md` 689–811 and the schedule’s
“Height and Star” use the first inclusive cutoff at $M$. At size $B$
or $M-t$ for $t\le n-2$ use the $B-N$ column. The $B-4$ tests start at
8 on 24 sites and 9 on 25–27. From 676 the strict complement gives
$400s^2\le729n-1$. The 167 bands cover 1000–14399, followed by analytic
scaling from 14400. For §10 use only the local count in `large/near.py`,
function `cap`, at $1\le j\le4$, $r\ge2j+2$ and ordinary floor
$\max(0,P-S(n,4)+S(n,r))$ in the notation of the composition. This
does not depend on the §22 trees. Section 11 uses the specified site’s
own shortest omitter and the nonmonotone star thresholds.

The [transversal grade](pairs_grade.md) separates the uses of §19.
At 13–27 exclude stars and triangles first. If $hx$ is the sole pair
and only $h$ is common to the short rows, use replacement only for
$hv$ with $v$ outside $hx$. At 28–51, §14.6 uses the independent $k=3$
part of Lemma 19.5. From 52 it needs Lemma 19.2 independently. Only
after Proposition 14.1 infer two joint omitters per pair in the original
strict family and use the restricted link estimates. Replacing the sole
omitter of an AP triple at minimum four requires both the pair and
triple exclusions.

### Low orders and the role of triples

- The three-witness test for empty intersection runs through 27, the
  tetrahedron test through 19. A fifth triple meeting all six edges of
  the tetrahedron would duplicate a face. At 13–19 use chart D before
  M, B and G. Without a triple use L at 13–14. At 15–19, Q must force
  at least 42 quartets and W at least $22,23,24,25,29$ small omitters
  at each site before DUO. The §16.1 criterion at 15–20 also needs the
  word and linear bounds and the two-support test at 20.
- The nine-position argument in `twenties.md` gives excess at most five
  and two-label cost at most $10(n-5)+37$, hence 207 and 217 at 22 and
  23. The scheduled 217 and 225 use $257-8(27-n)$ with fixed labels
  and actual repeated sites. Neither needs an optimizer value of 238.
  At multiplicity at least five the restriction to at most one omitting
  quintuple concerns only **small** omitters (sizes four and five).
  The [grade](twenties_grade.md) gives a six-site omitter.
- At size $M-4$ the quartet floors on 20–23 are $43,36,27,24$.
  The short tests imply gain ceilings $425,476,519,563$. At 23 the
  quartet floor needs level five separately. Before `double.py` require
  $29,29,25$ small omitters, then a quartet or at least 23 quintuples
  at 23. Cover both branches and every feasible pivot with acyclic
  dependencies. At 23 reduce the deficits 240 and 562 by 56 to 184 and
  506. Obtain $q\le n+18$ before using cap 44.
- Among the 26 extensions, DN and DF at 27 use $r=s=5$ and $M$.
  TN and TF at 25–27 use $r=5$, $5\le s\le8$ and $M-4$ for the rows
  of size at least four. Compute those thresholds after adjoining the
  prescribed triple. Deferrals need a single common triple with 5 or
  15 labels as applicable. Lemmas 19.7 and 19.11 both need at least
  five triples at 20–27. Before Lemma 19.7 exclude matching through
  23. Before Lemma 19.11 require small omitters at both endpoints
  through 22.

### The triple cases from 28 sites

The [§19 grade](threeb_grade.md) accepts **refutation-failed** on the
conditional implication. Lemmas 19.2, 19.6, 19.7 and 19.11 enter the
earlier cases above. Proposition 19.1 aims to bound families with a
triple by $B$ from 28 sites. After the pair exclusion, split according
to the intersection of all triples.

- At one common site the link tests require 212 individual thresholds
  at 28–239, then padded bins through 999 respecting the changes at
  300 and 500. From 1000 the normalized bound is $0.49925$.
- For empty intersection a minimal witness consists of three triples
  with disjoint pairwise overlaps of sizes $(1,1,1)$ or $(2,1,1)$, or
  the four faces of a tetrahedron. Check every placement and pivot at
  28–73 and the seven-slot comparison at 74–999. From 1000 use
  $5/12+2/\sqrt{999}+8/999<1/2$.
- For a sole triple or a common pair, delete the $t\le n-2$ triples.
  A common site in the remainder gives $B-n$. Otherwise a shortest
  omitter of size $s\ge4$ survives. The second height cutoff or
  Proposition 10.1 from 1000 then gives $B-N$ for the remainder.
  For the remaining cases use individual
  orders at 28–105. At 106–999 use $B$ at the low end of each group
  and the largest $N$ and cutoff in that group. In the several-triple
  case apply the ordinary saving against $N-t-c'$ only once, with $c'$
  the number of crooked joint omitters.

For $r\ge6$ at 28–37 require
$D+U+\max(\mathrm{one},\mathrm{many})<pM$ in `three/prefix.py` at the
actual price $p$. With the stated caps and individual $U$ values below,
the margins are $479,344,218,20,225,54,41,9,9,1$. At 37 only the sole
case enters this test, with $15\cdot677-7446-2151-557=1$.

For $(r,s)=(6,6),(6,7),(6,8),(7,7)$ at 37–53, `three/positions.py`
needs its minimum-six sweeps with original minimum three, original
witnesses and removal ceilings $n+6,n+4,n-1$ for modes 1, 2, 3.
Only mode 1 reaches them at 37. For the remaining types L, M, T, Y
use targets $B,M,B,M$ and allowances $(Q,A_0)$ of
$(0,0),(n-2,3),(n-2,6),(n+1,9)$ in the table of `threeb.md`.
In small Y omit pressure tests requiring $r=5$ when only $r\ge5$ follows.

### Occupancy, minimum sizes and large orders

The preliminary §17 estimates supply §20, whose prefix results feed
the final §17 exclusion. In `five/occupancy.py` and `five/tariffs.py`
include every positive gain and necessary activation, positive scales,
nonnegative multipliers and all positive residual costs. The kind-6
ceilings $U$ are $1381,1558,1698,1896,1640,1793,1756$ at price 14 on
28–34 and $2273,2208,2151,2517$ at price 15 on 35–38. The first ten
feed `three/prefix.py` and `four/check.py`. At 37 and 38 the minimum-six
margins are 558 and 99. At 49 use 5213 at price 21 **only for size at
least seven and deletion distance at most one**, including pivot 24.

**Minimum six.** In `six/prices.py` 153–174 the positive margin on
37–49 uses an aggregate debit. The six proposed bounds at 49 by gcd
1–6 are $88,88,60,30,14,12$, then zero. Their sum 292 gives margin
at least 27. Even 318 suffices for positivity. The hand bounds 14 and
12 concern actual compatible weights. The separate greedy outputs
and the count of 38 normalized shapes still require their own checks.
Every row of `six/raises.py`, `TABLE`, is needed on the applicable
rooted catalogue, with checks triggered by size. Prefix cutoffs are
eight at 50–65 and nine at 66–79, plus minimum eight at 66–72.

**Short sweeps must close without area.** The [grade](fourb_grade.md)
qualifies “Other shared callers” in `fourb.md`. For all 234 cases of
`coverage.short` at 50–79 with original minimum four or five,
`six/check.py` 30–34 requires `bands.sweep(case,64,2,2)` itself to
return no survivors. This includes $n=50,m=4,r=s=7$. The area refinement
applies to survivors of `coverage.tall`, `coverage.upper` and the two
$m=6,r=s=7$ cases. The exception $m=5,r=s=7$ goes to `five/seven.py`
72–101, including extensions with reset charge ceilings. Here
$k=\mathrm{pair}=s=7$, so no extra $n-2$ for raising the cutoff applies.

Proposition 20.10 for $m\ge6$ at 37–79 also requires the distinguished
residues $s=6$ at 39–59 and $s=7$ at 41–61. In Lemma 20.7 the second
list has length $k-1$ when $b=k$ and $b-1$ in general, as in
`large/tight.py`, function `classes`. For $k=8,9$ the marks bound gives
$W$, with $C\le W$ for the other coordinate.

**Minimum five.** Require at most $B-1$ at minimum at least five on
20–36 and at most $B$ at minimum five on 37–79. Use the entire degree
string in `five/check.py` 18–24, the simple center caps
$82,91,95,105,110,120$ at 28–33, both centers 15 and 16 at 33 and tag 2
before tag 3. The quintuple floors at 34–38 are $37,36,37,38,7$ at
targets $B,B,B,M,M$ respectively.

**Minimum four.** The name `four` refers to the minimum size. For the
§7 tariff use nondecreasing prices within each row and suffix minima
across sizes. On p. 20 a coprime pair can produce a contained unit-step
hull after normalization. For a fixed exterior site and normalized
pitch $d>1$, all such hulls lie in a single integer run through that
site. With longest run length $k$, this allows at most
$\binom{\lceil k/d\rceil}2$ pairs. For $1<d<k$ an unused sieve term
from a prime dividing $d$ covers them. For $d\ge k$ there are none.
The $10^7$ sentinel comparison concerns the small boards
where it is used. Keep the separate grid tests at 79 and through 25.
Section 21 requires $19+19$ auxiliary cases and $1020,1435,728$ main
cases at retained minimum 4, 5, 6 respectively, or 3221 cases in all.
Each ordinary and nonunit count range, pivot and required phase must
close. The shared sieve and coloring arguments alone cannot prove this.

**Orders 80–999.** The seven trees have $23,26,25,25,50,65,109$
adjacent intervals. The expected 204052 direct, 153116 conditional
and 175 pivot tests all require their own inequalities. Reset facts on
order splits. Keep $s<28$ at 152–249 and $s\le47$ at 576. ID 9 needs its
exact contrary hypothesis. With nonnegative residual variables and
coefficients require a negative bill or a positive least coefficient
and sufficient floor bound. Add the ordinary upper endpoint at pivot
leaves. Respect each board guard, including 120 for catalogue masks,
200 for marks and 240 for vacancies.

## Limits of the software checks

The [driver grade](driver_grade.md) distinguishes the checks in
`verify.py` 22–189 from the assumptions on their environment. The latter
include 64-bit CPython 3.12.10 with lzma and assertions enabled, 64-bit
Rust 1.99.0 edition 2021 with overflow checks, and faithful execution
and transport. The wrapper does not enforce all versions and widths.
Casts and shifts need separate range checks. The default plan requires
both prechecks, stage exits and terminal strings, exact receipts,
integrity comparisons, the full terminal and a zero exit. The schedule
has $45+14+26+7=92$ streams and 93 receipts because L13 is used twice.

- `review.py` 619–674 can miss removal of all tariff lines, short-prefix
  reports or intermediate markers for `six`. Receipts and terminal
  lines do not certify any missing numerical comparisons.
- `inventory.py` 40–53 checks the first field for positivity in both
  DUO lists. Static entries are [index, mass] with zero-based index.
  Extras are [mass, class]. Thus [0, 1] can fail and [1, 0] pass the
  local static test. The arithmetic reader in `teen/twins.py` 454–476
  checks both fields correctly. These reviews do not establish actual
  use of index zero.
- `common/launch.py` requires synchronous completion of registered
  workers and checks their status. In `twenties/board.py` 129–135 the
  client waits **before** reading surplus output. A full pipe can hang.
  Contrary to the broad statement in `pairs.md`, `pairs/early.py` 37–40
  would accept `1 0 17 0` locally. Its producer emits positive lengths.
- Loss of interior ranks can leave order endings intact in `pairs` and
  `three/check.py`. The receiver in `star/finite.rs` needs the complete
  generated stream. In `six/prices.py` 31–36 even empty output from a
  child exiting zero gives an empty catalogue. The 49-site count does
  not protect the uses in `six/raises.py`, `six/seven.py` and
  `large/tight.py` in the large-order stage.
- The graph and marking limits are 62 and 57 sites. A nonempty crooked
  trace on a contiguous interval cannot become an AP by extension. An
  empty trace can. Count genuine rows as self-compatible and subtract
  the genuine floor just once from a mixed bound. Reuse cached colors
  only from relaxed domains. If the unrestricted phase 6 test fails,
  all six residues need checks. Limits and unresolved singletons give
  no exclusion.

## Filing and line numbers

The 22 records in the table have wiki metadata and a separator
below the original heading. Grade filenames use `_grade.md` in place of
`-grade.md`. For line references to reports or grades here and within
them, add 11 to an original body line to find the corresponding line
in the filed page. In `fourb.md` add 12 from original line 67 onward
because a blank line separates the two bounds from the paragraph above.
In `height_grade.md` the last plus sign in the sum for 78 moved across
a line break. References to the article, programs and the two
mathematical texts use their own numbering.

- Both `subject.md` snapshots omit the reading-copy label. The focused
  one also omits a revision identifier and keeps the UTC freeze.
  The two compositions and two schedules retain their respective texts.
- In `assets/focused/` and `assets/whole_claim/`, the scope extracts
  retain the basename `assignment.md` cited by the readers. Their
  headings and bodies paraphrase the questions and exclusions and
  omit administrative instructions about report preparation and
  delivery. The extracts preserve the subject dates, mathematical
  scope, reading limits and treatment of numerical assumptions.
  The focused extract identifies the range of possible defects.
  The combined extract retains the specific question about p. 124
  and lists the 13 stages by subject.
  References to snapshots in the records describe what the readers
  received.
- `five_grade.md` and `twenties_grade.md` cite the reviewed reports by
  repository path. `six.md` omits the tool name and a sentence about
  private delivery, keeping the reviewer’s role and model.
- `fourb.md` omits the revision identifier and tool name, keeping the
  UTC times, role and model. It and `fourb_grade.md` identify the
  reading set by scope and map the proposed `assets/whole_claim/`
  location of the 06:32:22 texts to `assets/focused/`, where those
  versions are preserved. The grade names `fourb.md` by repository
  path and omits a filing direction.
- `threeb.md` and `threeb_grade.md` replace the proposed `verify/three/`
  location with this directory. The grade names the reviewed `threeb.md`
  there in place of `three/report.md`.
- `pairs.md` and `twenties.md` omit spaces on blank lines. `start.md`,
  `teen.md`, `twenties.md`, `large.md`, `threeb.md` and `fourb.md` omit a final
  blank line. The assessments retain their reasoning, exposure records,
  dates, scope and verdicts.
