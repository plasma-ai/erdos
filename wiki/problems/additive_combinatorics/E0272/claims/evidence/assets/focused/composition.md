# Theorem 1.1 — composition of the bounds

The mathematical subject is Devin O’Keefe, *A sharp bound for families with
arithmetic progression intersections*, version 1, 14 December 2026,
[Zenodo 25211062](https://doi.org/10.5281/zenodo.25211062), §§1–22,
with the p. 124 count below substituted. Numbered results refer to that
version. This is an implication from the component estimates and the
finite statements in [the computation schedule](computations.md).
The internal proofs of those estimates, including completeness of the
finite models, are part of the subject. No assertion on stability is needed.

## Board, construction and reduction

Let $n\ge1$, $N=n-1$, $I=[0,N]\cap\mathbb Z$,
$B=1+\binom n2+\lfloor N/4\rfloor$ and $M=B+1$. Use distinct subsets.
Two *different* members must intersect in a nonempty arithmetic
progression (AP), possibly a singleton or pair. The rows need not be APs.
Translation by one is invertible and preserves all conditions.
The maximum exists since the board is finite. A repeated-index version
allowing identical members would have no finite bound.

In Szabó's construction (§2.1), translate the site $\lfloor N/2\rfloor$
to zero. Take all sets through it of sizes one through three, numbering
$1+N+\binom N2=1+\binom n2$. For each $1\le d\le\lfloor N/4\rfloor$
take the run $d[-2,2]$ of five sites. Remove $\{-2d,0,d\}$ and
$\{-d,0,2d\}$ and insert the run and its two consecutive four-site
windows. The removed triples recover $d$ by gcd and the inserted
progressions recover it by pitch. The only non-AP triples through zero
in the run are the removed ones. Thus three-point intersections with
old rows are APs, and the new rows meet one another in nonempty
intersections of intervals in residue classes. All other tests reduce
to sizes one and two. This attains $B$ even when there are no exchanges.

To bound the maximum take exactly $M$ rows from a hypothetical larger
family and start the parameter choices anew. An empty member is impossible.
A singleton forces a common point. By Lemma 2.3 the latter gives at most
$B$ members. More generally, a legal subfamily of minimum at least three
with a common site has at most $B-n$ members, since one can add the
singleton and all $n-1$ incident pairs. This reserve works on subfamilies
which have ceased to be strict. A *strict* family has size at least $M$.

The greatest row minimum lies in every span by pairwise intersection.
One may reflect to put a span pivot in the lower half, or instead to
orient a support. These are not two independent choices. If using the
greatest minimum after reflection, its sum with the old greatest minimum
is at most $N$ by the span property. Within one pitch all genuine
(AP) rows lie on one residue line, and become intervals with a common
site. Their number at lengths at least $k$ is at most
$S(\lceil n/d\rceil,k)$ for pitch $d$, where
$S(L,k)=\sum_{j=k}^L\min(j,L+1-j)$. Write $P$ for the pitch-one
count, $G'$ for the other genuine count and $C$ for the crooked count.
Thus the total is $P+G'+C$. When a bound already includes $G'$, add
only $P$. These counts always refer to the indicated retained rows.

A repeated subset forces its entire gcd hull into each owner, since any
AP containing it contains the hull. An intrinsic triple of a row (hull
not contained) is therefore private and cannot be charged to any active
hull. In splitting off short rows, every intrinsic triple there is
unavailable to the retained rows. For a price $q$, the restoration cost
in a unit triple budget is thus at most $\sum_{R\ {\rm removed}}(q-f(R))$
where $f$ counts intrinsic triples. This explains the short-prefix
interface. In a count of rows alone restore their full number.

## Thresholds and changes of family

For a family with no common point let $H_j$ be the common intersection
through size $j$, equal to $I$ for an empty prefix. Let $r,s$ be the
first sizes with $|H_j|\le1$ and $H_j=\varnothing$, respectively.
For each site $x$ write $d_x$ for its shortest omitting row size.
Then $x\in H_j$ iff $d_x>j$. Consequently $s$ is the greatest $d_x$
and $r$ the second greatest counting ties. All rows of size below $r$
have a common pair and those below $s$ have a common site. Neither
assertion gives a transversal for the larger rows. A specific root
may have $d_x<s$. The unrestricted §11 bound applies at $d_x$,
not automatically at $s$ for that root.

Padding by unused sites preserves both crossings for $n\ge2$ since
new sites disappear at the first row size and before that the board
has at least two sites. It preserves all actual intersections. In an
order group $[l,u]$ one can enlarge the board to $u$ and retain the
smaller target at $l$ since both $B$ and $B-N$ are nondecreasing.
Recheck variable hypotheses such as height limits on the original
orders. Strictness at the larger order does not follow.

Deleting rows can only increase $d_x$ or remove all its witnesses.
Thus upper bounds on short witnesses must refer to the original family
in extension arguments (notably §8), while a lower bound on $d_x$
survives deletion if an omitter remains. When deriving an upper bound
from height on a retained family, first pay for the removed rows.
When restoring one row, every $d_x$ can only decrease. In Lemma 21.2(iii)
the objective counts the original rows of size at least four but both
thresholds are taken **after** adjoining the prescribed triple.

Use the two height columns in the schedule separately. A family of
minimum at least four and size $M$ excludes equality with the first
threshold. At size $B$ the first conclusion alone is insufficient.
At size at least $M-4$ a $B-4$ estimate suffices since $M-4=B-3$.
At size $M-t$ with $t\le n-2$ even $B-N$ leaves a strict contradiction.
These observations justify all three kinds of threshold use below.

## Dependency order

1. Use §§2, 4–8 and 12 for the common point, deletion, first-contact,
   rooted, tariff, label, chart and coloring estimates. The size-through-12
   argument in §13 uses only the early ingredients. The small occupancy
   and charge calculations of §17 precede their applications. In particular
   the order-49 price is available before the §20 prefix proof.
2. Use §§22.1–6 for local inequalities **without** the 80–999 conclusion.
   In §10 the several-deletion estimate uses the long subfamily at
   minimum $r$ with ordinary floor $(P-S(n,4)+S(n,r))_+$, obtained by
   subtracting the possible shorter intervals. Only its first component
   is used at $1\le j\le4,\ r\ge2j+2$. This is an unrestricted-size
   use, not interpolation from 999. Apply §§9–10 and then §11.
3. Use the §20 rooted, vacancy and prefix estimates before the final
   §17 strip and exclusion steps. In particular the early §17 occupancy
   input and the terminal §17 minimum-five conclusion are different.
   The §20 prefix bounds first reduce minimum four and five, and
   the six-tail estimates apply to specified retained families. Then
   finish minimum five, §21 and §22. The local statements of Lemma 21.2
   do not require a strict triple case or Proposition 19.1.
4. In parallel as a logical matter, establish the several-pair cases,
   unconditional link estimates, exclusive case, then the remaining
   transversal cases as below. Use the resulting replacement rule
   before the restricted link calculations and §§15–16. The two-support
   test at 20 uses its specified omitter hypothesis before §18.
   Only after these steps combine §§18–19 with the earlier local tools.

## Pairs and triples

Call two sites a transversal when every row hits their union. If absent,
the pair may then be adjoined. It suffices to exclude strict families
with an actual pair, since adjoining one preserves strictness. Multiple
intersecting pairs are a star or a triangle (after two arms any pair
missing their center has to join their leaves). At 13–27 exclude these
first by §14.1 including the triangle. For a unique pair $hx$, all
triples through $h$ with some missing $x$, the needed two omitters of
$hv$ for $v\ne h,x$ follow already. If none, adjoin $hv$. If exactly
one, replace it by $hv$. The pair $hx$ survives both operations. This
is the limited use in Lemma 19.6.

For the actual-pair case the short-row intersection is empty, one site
or the two endpoints. The empty and two-endpoint branches use §§14.3–5.
For one endpoint up through 27 use the several-pair exclusion or 19.6.
At 28–51 use §14.6 with only the $k=3$ counting rule of Lemma 19.5.
From 52 Lemma 19.2 applies independently. This proves Proposition 14.1
given those estimates, with §13 for the smaller boards. Now **every**
pair has at least two joint omitters in any strict family at that order.
Indeed zero gives a transversal and one allows the replacement because
the pair is absent. Only now use 19.2 at 28–51 and 19.7 at 20–27.

At $n\ge28$ and minimum three, intersect the triples. An empty
intersection has a minimal witness of size three or four. In a minimal
witness each row omits a distinct site in all the others, so there are
at most four rows. Four give the tetrahedron, and for three the pairwise
overlaps are disjoint, positive and of sizes $1,1,1$ or $2,1,1$.
These are exactly the empty patterns in §19. A single common site uses
19.2. Otherwise there is a sole triple or a common pair with distinct
third sites. Remove the $t\le n-2$ triples, leaving $\mathcal H$.
If it has a common point use $B-n$ above. If $n\ge1000$ apply 10.1
to $\mathcal H$ for $B-N$. Otherwise for a site attaining the original
$s$, use the second height column whenever $s$ reaches it. The remaining
small thresholds feed §§19.4–6 with the **original** $r,s$ and original
witnesses. In the several case two joint omitters of the common pair
contain every label, so their AP intersection contains all labels
and misses the pair. This justifies the common-line condition in the
prefix calculation. The finite exclusions in the schedule complete 19.1.

### Replacement for the repeated-site count, p. 124

In §19.6 with a sole triple $T$, assume every quartet and five-set
contains $T$. Count as repeated only exterior sites in at least two
of these short rows. Two distinct owners of such a site intersect in
exactly four sites, since sharing five would make them identical.
The intersection is an AP quartet. Also $T$ is itself an AP whenever
it has such an owner, by intersection with that owner. Inside an AP
quartet the only three-term APs occupy the first three or last three
positions. Thus there are at most two repeated sites, the end extensions.
If there are $b$ of them, rows above $T$ using only repeated extras
number at most $b+\binom b2$, by distinctness. Every other such row
consumes a different nonrepeated site. Including $T$, the number below
six is at most
$$
1+(n-3-b)+b+\binom b2=n-2+\binom b2\le n-1 .
$$
At $b=0$ the internal count is zero, not bounded by $2b-1$.
For example on 38 sites take $T=\{0,1,2\}$, $T\cup\{3\}$,
$[1,6]$, $2[0,5]$ and $5[0,5]$. The last three meet pairwise in
$\{2,4,6\},\{5\},\{0,10\}$ and their short traces are APs.
Here $r=s=6$ and $b=0$. This is a local example, not a strict family.
The corrected count gives exactly the allowed ceiling at mode 3 of
three/positions.py, with no change to the search or to the price.

## Through 27 after the pair exclusion

At 13–19 three empty witnesses or four tetrahedron faces are excluded
by 15.2. If triples exist they therefore share a site. D supplies two
small omitters there. A matching off the root has at most five edges
since one omitter has at most five sites. Use M for matching, B for a
common pair and G otherwise. With no triple use L at 13–14 and Q,W at
15–19. The latter force at least 42 quartets and $j$ small omitters at
every site as specified in the schedule. Apply 16.1. A small omitter
in these counts is a quartet or quintuple.

At 20–23, first suppose a family of minimum at least four has at least
$M-4$ members. Lemma 17.4 implies $2q\ge2Q-11$ for the quartet count
$q$ at 20–22, with $Q=48,41,32$. This gives $43,36,27$. At 23 the
level-five deficit 181 gives $6q\ge181-40=141$, hence $q\ge24$.
Equation (18.5) gives deficits $433,421,361$ at 20–22, hence at least
$29,29,25$ small omitters respectively by division by 15 and rounding
up. At 20 apply 16.1. At 23 the level-one deficit is $240-56=184$,
giving at least 17 small omitters or at least 23 if none is a quartet.
These are the prerequisites for excluding two repeated triples meeting
once. Apply the linearization and high-degree arguments of §§16,18
only after that exclusion. Their level-two comparisons at degree five
give at most 451 and at degree at least six give at most 486,522,531,
all below 519,528,537. This yields $q\le n+18$. Hence the cap 44 is
available for level three. Its 23-site threshold must be reduced from
562 to 506. For five or more labels the respective upper bounds are
365,374,383, below 370,455,506. With fewer labels the caps 26 or 31
contradict 36 at 21, and the residual maxima 451,461 at 22,23 are
strictly below 455,506. This yields $B-4$ without assuming that this
reduced family is strict.

At 24–27 minimum five is bounded by $B-1$. For strict minimum four,
the positive one-site deficits force $s\le5$. Through 26 Lemma 17.5
forces at least 23,20,20 quartets and rules out a pair in all of them.
At 27 a single quartet would leave $B$ rows of minimum five. Use
21.2(i) at $r=4$. At $r=5$ on 27 sites use 21.2(ii) in its stated
range and the DN,DF extensions of §18 otherwise.

For one through four triples delete them all. The remaining family has
size at least $M-4$, impossible through 23. At 24–27 common-point
augmentation and (9.1) show that all shortest omitters have size at most
7 at 24 and 8 thereafter. Restore one triple $T$, legal by its original
membership even if crooked. Now $r\ge4$. Use 21.2(iii) at $r=4$.
Otherwise the quartets contain a fixed pair in $T$. A repeated exterior
site in the graph off this pair must complete an AP triple, so there
are at most three such sites. Charging other edges to their unrepeated
ends gives $q\le n-2$, since $\binom c2\le c$ for $c\le3$. At most
six quartets are APs by the two positions of the pair. The §17 prices
then give ceilings 4183 at 24, and 4532,4905 for $q\le14$ at 25,26,
below $15(M-4)=4185,4560,4935$. For 25–27, if two pairs covered all
crooked quintuples, their total weight would be at most $2(n-2)$.
The corresponding bills are at most 4250,4687,5046, below
4560,4935,5325. Thus $r\ge6$ is impossible. This also supplies the
partial-hit requirement for a common triple in two or more quartets:
otherwise each quintuple contains the triple or both exterior labels.
At $r=5$ use 21.2(iii) at 27 for $q\le14$, and TN,TF at 25–27 for
$q\ge15$, distinguishing whether all quartets contain $T$.
The objective throughout excludes the restored triple.

Thus a strict family at 20–27 would need at least five triples. If they
have empty core, 15.2 leaves the four faces of a tetrahedron. A fifth
triple must hit every edge of that tetrahedron to avoid an empty
three-witness intersection. This needs three of its vertices and
duplicates a face. Hence a common site exists. If the link is a matching,
a small omitter requires exactly five edges and chooses one endpoint
per edge. The word bound gives at most ten. Through 22, (18.5) then
gives at most $D_n+10\lfloor(n-1)/2\rfloor+150<15M$, with $D_n$
the light-chart constants. At 23 the required weight is $240-14t>0$
even for $t=11$, and at five it is 170 against at most 80. Hence 19.7
applies to a unique common site. For a common pair, through 22
$D_n+10(n-2)<15M$ forces a small omitter at each endpoint. Apply
19.11. These are the two separate short-order hypotheses.

## Final cover

Through 12 use 13.1. Thereafter use 14.1 first. The preceding arguments
cover 13–19 and 20–27, and 19.1 excludes minimum three from 28 on.
Only now may one replace a sole omitter of an AP triple in a strict
minimum-four family by that AP triple (or add it if there is no
omitter). All its nonempty subsets are APs and the new family would
be strict in U or T. This inference does not apply to crooked triples.

| Sites | Minimum four | Minimum five | Minimum at least six |
|---|---|---|---|
| 28–36 | 21.1 | 17.1 | 17.1 |
| 37–79 | 21.1 | 17.1 | 20.10 |
| 80–999 | 22.1 | 22.1 | 22.1 |
| 1000 and up | 10.1 | 10.1 | 10.1 |

These cases exhaust all strict families. Conditional on the stated
components, the maximum is $B=\binom n2+\lceil n/4\rceil$.
