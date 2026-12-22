# Finite premises for the composition

All references are to O’Keefe v1 as in [composition.md](composition.md).
Paths below start at supplement/check/. Use the exact tables, rational
prices, weights, masks, branch definitions and input records of that
version, as indexed by supplement/article/INDEX.md and DATA.tsv.
The statements below quantify over **every** listed input and every
reachable query, including calls from other directories. They are
hypotheses, not numerical evaluations. Sufficient envelopes given below
can be replaced by direct proof of their consuming inequalities. Mere
agreement with numbers of cases, solver objectives or totals of terms
does not imply any of them.

## Meaning of exclusion

For every actual family in the domain the reduction must place it in at
least one starting cell. Each child partition must retain every possible
integer choice unless a proved inequality excludes it. A lower endpoint
for a price is valid only over the stated range. When cases are
alternatives take the largest allowance, when estimates hold together
take the smallest. Restore removed rows exactly once. Recompute upper
limits that depend on changed removal counts. A contradiction at a
tested threshold $Z$ gives only $Z-1$ as a new integral ceiling.
Signed divisions use the stated mathematical floors or ceilings.

In §§12,15–18,22 require all underlying inequalities on actual rows,
nonnegative multipliers and positive scales. For $0\le x_i\le u_i$,
residual coefficients $a_i$ left after subtracting valid inequalities
cost at most $\sum_i u_i\max(0,a_i)$, reversing the sign if storing
negative residuals. Count each actual intrinsic triple only once even
when it meets two marked supports. Prove that every positive-gain row
and every needed owner is generated. Excluding incompatible rows
requires a nonempty AP test, including the correct hull activation
rule. Parameter coverage is by union of the valid ranges, not the sum
of lengths. The integer objective must lie strictly below the excluded
value after rescaling.

For a coloring bound actual rows must form a clique in the generated
graph. Genuine rows are compatible with themselves for rank purposes.
At any partial span the trace is an interval restriction of the final
intersection. A nonempty crooked trace cannot be repaired by extending
that span. Empty traces require a separate impossibility test. A proper
coloring counts at most one actual vertex per color and the maximum
rank of a color bounds that of any chosen vertex. Subtract a lower
bound for genuine rows only from a mixed count. An unrestricted failure
requires every relevant residue, including all six when using phase 6
as the unrestricted test. Enumeration limits, empty replies, exhausted
iterations and unclosed singletons give no bound. Cached outputs must
be for a superset of feasible choices. This applies also to colors from
four/graph.rs used outside the four stage.

## Initial, common and shared tools

- initial/check.py, §§2,13. Prime reciprocal squares through 120 plus
  $1/120<0.46$ (the inequality is on the sum). For $a,b\ge0$,
  $a+b<50$, (2.1) is negative only at $(2,2),(4,4),(6,6)$ with
  value $-1$. Together with the tail estimate this permits one gain
  only at pitches fitting twice on both arms. On 1–12 sites use the
  graph of masks of size at least two with legal pair intersections.
  The neighborhood of each mask of size at least nine must have no
  $B$-clique. For every choice of $\lfloor N/4\rfloor+1$ usable
  seven-windows the masks of sizes 2–8 with empty or AP trace on each
  must have no $M$-clique. The reduction to these tests requires
  the signed-rank argument even at orders with no such choices.
- common/check.py small, retained, root.py, §§4–6. At 39 check all
  gaps 1–38 and divisor ideals, $R_2\le g-1$, base at clip one
  nonpositive and at two at most one except $(6,\{1,2,3\},3)$,
  nonpositive for two fixed gaps through 19 at clip two. At gap 36,
  $u=18$ has room one, but the coefficient vanishes in the unreserved
  cover (only strict multiple 36) and in the prime-2 choice. Do not
  require zero room there or discard it in an arbitrary prime choice.
  Check both support caps at 28–39 and (4.8) through 1599.
  For $d=2,3$, $d\mid g$, $2d\le g\le78$ and every eligible ideal
  containing $g/d$, require the boundary plus twice the summed cover
  costs at most its totient credit. At $k=5,\ldots,9$ every crooked
  connected shape of size $k$ and every primitive $[0,A]\cup\{z\}$
  in Lemma 6.2's reduction with fewer than $d_k$ deficiencies must
  attain weighted cost $d_k$ using p. 18. Here
  $k+1\le z\le8(d_k-1)^2$, $\max(k-1,\lceil z/2\rceil)\le A\le z-2$,
  with fewer than $d_k$ coprime indices through half. Use the actual
  reserved sites before deleting private sites. In §5 the simultaneous
  savings are for disjoint lists outside exclusions with
  $m_0+e+a+b\le n$ and real ordinary intervals, not extrapolation
  from separate best orders.
- four/tariff.py and tariff.rs, §7. For $4\le a\le56$ and distance
  $1\le b\le a-2$ establish the intrinsic floor at column $\min(b,5)$,
  directly or by a complete good-triple search. Require $9U(k)\ge2k^2$
  for $2\le k<128$. Every residual job must lie within size 30, resolve
  by the multiplicity bound or admit the bounded search at $b\le11$.
  Diameter completeness and the analytic extension beyond 56 are
  separate implications.
- §8 and §§22.1–6. At every call of four/labels.py, large/labels.py,
  corners.rs, triples.py, pivot.py/rs, near.py, centers.rs and two.py
  require the stated upper ceilings on counts, refunds and costs,
  and lower bounds for unavoidable losses, at the actual floors.
  For one deletion use cutoff $k\ge\max(5,m)$ and short omitters in
  a single legal enlargement. Joint credits require $P>0$ and distinct
  vacant intervals covered by ordinary members. A covered vacancy
  cannot supply a hitting witness. Apply the ordinary-only triple
  budget using pitch one. A cut bound using the smaller quadratic root
  needs feasibility at every intermediate cut, not just at the final
  count. The first component of near.cap used above 999 must be
  independent of the finite §22 trees.

## Height and Star

For minimum at least four and an actual shortest omitter, the two
inclusive cutoffs in Lemma 9.1 for ceilings $B,B-N$ are as follows.

| Sites | First | Second |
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
|676 onward|$27\sqrt n/20$|$27\sqrt n/20$|

- bridge/fine.rs through 151 must cover every size through $n-1$
  from each cutoff, and additionally 8 at 24 and 9 at 25–27 for
  $B-4$. Check the optimized allowance against $V(\ell)$ at every
  remaining displacement, orientation and parity. bridge/middle.rs
  must cover 152–675 within the five constant regions, using the
  larger board and smaller $B(l)-l+1$, including the increase of
  contact cost over each size bin. Require base.rs nonnegative $U$
  through 675 and the rectangle and prefix maxima on both orientations.
- infinite/omitter.py from 676. Check $U(k)\ge k^2/4$ on 16–255
  and the stronger sieve $\ge2(k+1)^2/5$ on 32–255. Check both
  small-regime endpoints below $1/2$, the small-strip bound and the
  full majorant below $329/676$ on boxes indexed by
  $0\le i<112,\ 14\le j<224$ at scale 224. Require the analytic
  extension including the $9/676$ error. For short omitters,
  rates.py must give $50t\ge9ia^2$ for direct minima at $30\le a\le255$,
  $1\le i\le5$, and positive nondecreasing suffix prices for
  $7\le a\le255$ initialized by $\lfloor19i\,256^2/100\rfloor$.
  Use the separate size-256-and-up argument.
- infinite/short.py must cover 1000–14399 with all 167 successive
  band ends in bands.txt. At upper endpoint $n$ take
  $s'=\lfloor\sqrt{729n-1}/20\rfloor$ from $400s^2<729n$.
  For all $4\le r\le s'$ cover $0\le P\le S(n,4)$ by consecutive
  intervals starting at $p$ and ending at
  $\min(S(n,4),B(l)-l+1-G_*-c)\ge p$ where $G_*$ is nonunit stock
  and $c$ the crooked cap valid throughout. For $n\ge14400$,
  scaled.py uses the maximum of ten surplus ratios and the tail.
  Require the rational sum of stocks and cap below
  $1/2-5/(4\cdot14400)$ for every $0\le m<162,\ 0\le j\le256$
  with square-root and price endpoints as in §10. This needs the
  uniform analytic majorization, not just the grid comparisons.
- Without a minimum restriction use §11's inclusive $s_*$ at an
  existing omitter. For 15–31 take $\lceil2n/3\rceil$, then the
  first right endpoint in star/thresholds.py through 239 (not
  monotone), then $\lceil\sigma N\rceil$ with $\sigma=7/50,3/25,
  1/10,3/40$ starting at 240,300,500,1000. star/finite.py needs
  support $\le\lfloor N/4\rfloor$ at every gap on 15–239 and the
  $b_j$ sieve/run comparisons at 10–239. At 32–239 generate every
  feasible ordinary deficit group from sizes $s_*$ through $N$.
  finite.rs must bound the minimum priced excess strictly below
  100 hundredths for every root split, with and without ordinary
  omitters, in the four nonunit modes. angles.py must certify the
  wheel constants, every split $3\le h<288$ and pivot, the nine
  cumulative price bounds, the primitive and crossing bounds for
  $288\le h<1600$ and the two endpoint regimes for all nine columns.
  scale.py requires the smaller excess at most zero over both parities
  on $\sigma_*\le\sigma\le1/2+15/(n_0-1)$, $0\le x,z\le1$,
  $x+z\le1$ for all four starts $n_0$. Prove both halves of every
  unresolved box and the monotone extension beyond each start.

## Occupancy, Sixth, Fifth, Fourth and Large

Put $D=\binom n3-\lfloor(n-1)^2/4\rfloor$. five/tariffs.py must
bound the gain after activation over all pivots up to reflection for
each kind, using rows20–38 and rows49, with both kinds at 26.
The following envelopes specify the corresponding comparisons.

| Sites | Kind | Gain bounds in order |
|---|---|---|
|20–23|4|integer at most 425,476,519,563|
|24–26|4|strictly below 1481,1611,1739|
|26–27|5|strictly below 1561,1765|
|28–34|6, price 14|integer at most 1381,1558,1698,1896,1640,1793,1756|
|35–38|6, price 15|integer at most 2273,2208,2151,2517|
|49|6, price 21 with §20 restrictions|integer at most 5213|

- For the 24–27 moment comparisons use the §17 tariffs at
  $(u,v)=(17,5),(17,5),(21,6),(8,0)$, with the separate kind-5
  pricing at 26. For every $9(n-2)<h\le\lfloor nA/4\rfloor$ require
  the p. 81 slope tests and either $e>(3(n-2)+3)h$ or
  $\mu h-\lambda e\le16Z$ for $Z=579,604,578,841$. The low branch
  uses $27(n-2)$. At 26 it uses kind 5 with $12q+3g$ instead of
  $9q+3g$, $g$ genuine quartets. Check the stronger §18 applications
  too. The aggregate short-order tests alone need not give each
  printed gain. Lemmas 17.2–3 are the inputs to four/check.py and
  three/prefix.py, including *each* of the first ten kind-6 entries.
- five/patterns.py on 36 sites requires the diagonal obstruction,
  crossing maxima $10,7,4$, one-less failures at $9,7,4$, partner
  caps $3,2,3$, no compatible 18 or nine disjoint remainders in the
  respective lists, and the geometric and degree-ordered assignments
  on p. 84. five/quintuples.py and prices28–33 need caps
  $82,91,95,105,110,120$ and margin $pB-D-\lfloor\Phi\rfloor-A\ge1$
  at every required pivot. Tag 0 covers the simple cases, 1 at 33
  the centers 15,16 and reflection. Tag 2 must rule out off-list
  repeated AP4s before 3 uses a maximal one on the list. Cover all
  eligible pivots separately for each support. palette.py needs
  excess at most $3,12,0,6,0$ over the board size for size intervals
  $[4,5],[4,6],[5,5],[5,6],[6,6]$ respectively.
- six/root.rs and holes.py must give $(k-3)\min(2,\delta)$ at
  $k=6,7,8,9$ on boards 200,200,200,240 and the additional unit at
  one deletion for six and augmented seven on 200. At 49 the price
  exceptions in six/prices.py need debits $\le88,88,60,30,14,12$
  by gcd 1–6 and none beyond, so $21(M-X)-D-5213-292>0$ on
  37–49 with $X=X(n,7,4)$ of (20.2). Require all six rows of
  raises.py TABLE on every rooted 79-site catalogue exception,
  $j(\mathrm{price}-f)\le iA_R+B_R$. Preserve the raised-price
  debit and the strips and nonunit losses of Lemmas 17.10–11.
- six/prefix.py needs positive margins on 50–65 at cutoff eight,
  66–79 at nine, and 66–72 for minimum eight. The short sweep on
  50–79 must eliminate $m=4,5$, $r=7$ or also 8 from 66, except
  $m=5,r=s=7$. For minimum at least six, the order-37,38 occupancy
  margins are 558,99. On 50–79 coverage.upper must close minimum
  eight from 73, $r=8$ from 66, and $m=r=7$, including every
  distinguished overlap alternative. seven.py must close both cases
  $m=6,r=s=7$. On 39–79 coverage.tall uses thresholds 7,8,9,10,11
  starting at 39,41,51,62,74. Its residual $s=6$ at 39–59 and
  $s=7$ at 41–61 must close in narrow.py for every lower-half pivot,
  with all phases when needed. Include area, vacancy and pitch
  refinements on surviving bins.
- five/seven.py must close $m=5,r=s=7$ on 50–79 including extensions.
  At 34–38 the required quintuple floors at targets $B,B,B,M,M$
  are $37,36,37,38,7$. retained.py must close all undistinguished
  $r=5$ and applicable $r=6$ tails on 38–79. middle.py and
  distinguished.py must close distinguished $m=r=5$ on 34–79
  in the four initial $s$ bands ending at 5,7,10 and the height cap.
  Use fresh count ceilings in subdivisions involving synthetic counts.
- four/contacts.py small_prices at 79 and tiny.py through 25 must
  give the §21 grid savings including gap-six exceptions, compatible
  terminal checks with excess at most one for $0\le x\le9$, and
  site 24 forced in each clip-two exception. At 28–79 put
  $s_{\max}=9,13,14,15$ starting at 28,31,61,71. Exclude A,B at
  four, U,V,N,D for $5\le s\le s_{\max}$, F there from 37,
  S,K from six and order 38. At 24–27 exclude L from four through
  7 at 24 or 8 thereafter, A at four and U,V at five, plus B at
  four, N,D at five and T at 5–8 at 27. Across these 3221 cases
  close every ordinary/nonunit box, pivot and required phase.
  Use $M-4$ in the prescribed-triple cases. This includes the
  21.2(i) restriction to at least 14 quartets below 27 and (ii)
  at 27 to 2–14 quartets, at most four on each triple, with a
  partial quintuple hit on a common triple.
- large/check.py uses lower, inner, nearby, middle, center, west,
  east in order over 80–102,103–151,152–200,201–249,250–349,
  350–479,480–999. The interval counts are 23,26,25,25,50,65,109.
  At each split restrict inherited facts to its branch. An order
  split restarts with no facts. Use height on original orders,
  including $s<28$ at 152–249 and $s\le47$ at 576. Each direct or
  contrary combination must have negative bill or a positive least
  coefficient and sufficient cap. ID 9 needs its exact contrary
  hypothesis. Each pivot leaf needs the recomputed cap plus ordinary
  ceiling at most the local target. Check all threshold and empty
  leaves. The inventory distinguishes 204052 direct, 153116 conditional
  and 175 pivot tests. Coverage ends immediately before 1000.

## Transversal and triple computations

- pairs/star.rs and two.rs at 13–27 must exclude every center and
  exterior pair, unique-pair witnesses, extra and triangle patterns.
  At 28–57 exclude all multiple-pair excesses for endpoints and
  intervening pivot and every reflected unique witness with both
  further contacts. long.py needs the stock inequality through 2499
  from 58, (14.8) through 2499 from 80 and two-way minimum below
  $497/1000$ on the $100^2$ squares with the analytic tail. both.rs
  needs no feasible tuple on 28–999 ($4\le a\le b\le N$, $a\le9$
  through 79 and 8 thereafter). Through 27 transmit every survivor
  after removing the pair to early.py for a color cap below $B$.
  one.rs needs excess nonpositive at 28–51 for $4\le d_h<s_*$,
  all root orientations, leaves, empty or nonempty ordinary union
  and all feasible lengths after (14.17).
- three/links.rs requires reserve tests through 64, the weighted
  grid at 96, no surviving long orientation or extent at 28–239
  and coverage by padded bins at 240–999, without crossing 300
  or 500. At 1000 onward the normalized bound uses
  $329/800+3/40+13/1000<1/2$ and decreasing harmonic error.
  Short mode tests $4\le d_h\le n-3$. For a unique pair exclude
  20–27 directly and require color below $M-1$ on residuals at
  13–19. Without pairs at 20–27 require color below
  $M-(k-3)d_h$ in the applicable cases, allowing matching only
  from 24 with $d_h\ge5$.
- three/empty.rs must exclude all three empty patterns at 28–73
  and (T2) must have positive margin throughout 74–999. Above,
  $5/12+2/\sqrt{999}+8/999<1/2$ bounds decreasing errors.
  For the sole or common-pair branches at 106–999, ranges.py uses
  the second height cutoff, weakened to 22 at 134–151 and
  $\lceil n/12\rceil$ from 676. The latter dominates since
  $\sqrt n\ge26$. Pad through endpoints 121,151,249,299,349,450,
  575,699,849,999 with maximum widths 1,2,3,5,7,9,10,15,19,24.
  Require all $4\le r\le s$ below the group's maximum threshold,
  both types, all ordinary counts and remaining displacements excluded.
- For $r\ge6$ the short-prefix gain caps in three/prefix.py for
  28–31,32–34,35,36,37 are 444,480,531,544,557 for a sole triple
  and 450,485,537,549 for several through 36. Check
  $D+U+\mathrm{cap}<qM$ using the actual order's kind-6 gain
  $U$ and price $q$. Unit excess ceilings 8 and 5 on sizes 3–5
  and 4–5 give removal allowances $n+6,n+4$. At 37–53 for
  $(r,s)=(6,6),(6,7),(6,8),(7,7)$ require all applicable
  three/positions.py six sweeps to close at effort 2 or 3 with
  those allowances and the corrected $n-1$. Original minimum three,
  retained minimum six, witnesses in the original family. At 37
  the sole case is already excluded. For 28–105 cover every other
  $(r,s)$ below threshold in scan. Require every retained position
  to survive intact to the next bound or be excluded. Marking ends
  at 57. Close L,M,T,Y with the four respective schedules of §19.6
  at every required pivot and phase.
- three/check.py short_books must close M from four and Y from five
  through 5,8,9 at 20–22,23–24,25–27 respectively. Suppress pressure
  requiring $r=5$ in Y when only $r\ge5$ is given. Use at least
  five labels, all genuine counts, every ordinary bin and pivot.

## Teen, Repeat and Middle

- teen/center.rs 13–27 and tetra through 19 need every reflected
  witness and pivot bounded below $M$. In teen/charts.py cover every
  eligible support and pivot. B,D,G,M use 13–19, L 13–14, Q,W 15–19.
  B,G,M,L require strict separation below price times $M$, D below
  $15B$, Q below $8M-205$, W below $15(M-j+1)$ where $j=n+7$
  through 18 and 29 at 19. Check DUO15–19 in twins.py over all
  reflected AP pairs meeting once with omitter floors 22,23,24,25,29.
  The worked pivot at 13 alone does not cover the order.
- twenties/matching.py must rule out eleven words. repeat.py requires
  positive local difference on all 1275 degree multisets, the nine-site
  excess at most five and the two-label price at most 257 in its
  relaxation. To transfer this last bound, embed the board into 27
  sites without moving the two labels. Retain the actual repeated
  exterior sites in the enumeration. The three omitted support sites
  and the labels leave at most $n-5$ available sites. The term
  $8(22-|S|)$ for the unused part of the 27-site board therefore
  drops by $8(27-n)$. The internal choices and positive surcharges
  can still be bounded on the larger board. This gives 217 at 22
  and 225 at 23 even without a sharper numerical maximum.
  In census.rs require complete masks
  at cutoffs 15 on 20–22, 14 on 21–27 and anchored 10 on 20–23.
  light.py needs (18.5) at $D_n=2447,2774,3149$ on 20–22.
- double.py for 20–23 needs both branches at every applicable pivot
  of every support pair, floors at most 191,212,233,255 and a
  terminating dependency removal with no circular seed. The required
  omitters are 29,29,25 then a quartet or 23 quintuples.
  support.py level one requires deficits 240,166,12,17,30 from
  $14M$ on 23–27. Level two requires 519,528,537 from $14(M-4)$
  at 21–23 with at most 75 quartets. Level three requires 370,455
  from $14(M-4)$ at 21–22 with cap 44 and 562 from $14M$ at 23
  with no cap. At 23 level five requires 181 from $10M$.
- twenties/cover.py must close DN,DF at 27 with $r=s=5$ and target
  $M$, and TN,TF at 25–27 with $r=5$, $5\le s\le8$ and target
  $M-4$. These are 26 extensions before pivots and phases. For
  deferrals use a single possible common triple compatible with
  all retained genuine rows, with at least 5 or 15 labels as required.
  Test the separate minimum floors and smallest requested ceiling or
  split until proved. No unresolved singleton is admissible.
