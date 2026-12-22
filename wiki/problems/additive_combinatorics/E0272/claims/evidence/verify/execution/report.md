---
name: problems/additive_combinatorics/E0272/claims/evidence/verify/execution/report
title: "Problem 272 · Examination of the numerical premises"
desc: |
  The reviewer tests the numerical premises against the observed execution.
created: 2026-12-22T08:49:14Z
updated: 2026-12-22T08:49:14Z
---

# Problem 272 · Examination of the numerical premises

***

## Subject and independence

Independent mathematical execution reviewer, GPT-6, 22 December 2026 UTC.
This is a focused examination of the finite premises of Theorem 1.1
in *A sharp bound for families with arithmetic progression intersections*,
v1, 14 December 2026 (Zenodo 25211062), for distinct subsets. I did not
construct the argument, the programs, the mathematical schedules or the run.
I received this as a fresh isolated assignment. I saw no author working
context, assessment, sibling report or verdict, and received no mathematical
communications during the examination. The scope itself drew attention to
pp. 81 and 85. I had no access in this examination to the operator channel.

The evidence paths below use `wiki/problems/additive_combinatorics/E0272/`
as problem root and `claims/evidence/` there as evidence root.

* The statement is in `_index.md` lines 25–32 and
  `claims/2026_12_14_okeefe.md` lines 24–28 as supplied in the subject
  excerpt frozen at 04:56:43 UTC. The two mathematical interfaces are
  `assets/whole_claim/computations.md` and `assets/whole_claim/composition.md`,
  frozen at 07:24:41 UTC. All freezes here were on 22 December 2026.
* `assets/execution/` denotes the execution subject and records frozen at
  08:16:04 UTC. It holds `scope.md` and `subject.md`. It does not hold
  the platform record or the complete probe, driver and review streams.
  These are the proposed evidence locations, not a
  check of the eventual filing. The inventory is `SHA256SUMS` in
  `library/additive_combinatorics/okeefe_2026_sharp_bound_families_arithmetic_progression_intersections/evidence/assets/Erdos272-verification-v1.zip`.
  Names below are archive paths, normally relative to `check/`. The
  frozen reading copy adds `.txt` to the programs. The printed reference
  is `Erdos272-v1.pdf`, supplied as `okeefe.pdf`.
* I used only the scope, both schedules, the supplied assignments and
  verification contract, the frozen paper and supplement and the execution
  evidence. I left all inputs untouched. I read the full three streams,
  observations, inventory names, driver, inventory parser, transcript
  test, all stage entry points, and investigated the arithmetic, subsidiary
  sources and paper interfaces described below. I inspected rendered
  pages where typeset notation mattered. I checked the compressed files'
  identity without independently decoding their contents. I did not
  consult the live repository or other research. I did not execute any
  supplied code. This report preserves my reasoning and reproducible
  arithmetic, with the supplied run as a premise. There is no independent
  solver or rerun here.

## Question and answer

On the integer board from 0 through $N=n-1$ for any $n\ge1$, take distinct
rows whose intersections for different rows are nonempty arithmetic
progressions (APs), including singletons and pairs. Write
$B=1+\binom n2+\lfloor N/4\rfloor$, $M=B+1$.
The question concerns the exclusion of $M$ rows. Does this particular
execution supply **every** finite bound of `computations.md`, at each
required input, including calls across stages and the actual strengths
used in `composition.md`? I distinguish three issues.

* I find a complete execution of the scheduled tests **conditional on**
  the platform, input and transport premises below. I find no missing stage,
  failing diagnostic, omitted required numerical output or contradiction
  between the tested bounds and the numerical interfaces examined.
* Some quantities require a deduction from the printed diagnostics and
  the algorithms. I give these deductions below. In particular the short
  occupancy assertions by themselves are insufficient.
* Execution settles comparisons over the cases the programs actually
  generate. It cannot certify all the claimed transfers to actual
  families. I do not regard the full mathematical interface as established
  by the run alone. I specify the remaining assumptions below. This is
  neither an independent replay nor a whole-proof assessment.

## What evidence the run provides

I take as explicit premises the operator's confirmation that the described
clean extraction of the identified release was used throughout, that the
driver, child processes, imports and freshly compiled executables were
those intended, that the asserted modes and normal language, arithmetic,
library and machine semantics held, and that the controller recorded the
identified phases, bytes and exit statuses faithfully. The records report
Python 3.12.10, Linux on the Rust x86-64 GNU host, Rust 1.99.0,
LLVM 23.1.1 and Debian cc 12.2.0. I assume CPython as specified.
The helper and separate compiler sites
use edition 2021, optimization and overflow checks. I assume correct
compilation, 64-bit pointer arithmetic, successful I/O and no transient
substitution, corruption or foreign imports. The probe's two success
lines cannot prove the environment, the isolation of later subprocesses
or the behavior of sockets. The top-level statuses, all zero as reported,
are observations from outside the driver. The controller's trustworthiness
and the equivalence of the printed paper to the source used for the
manuscript checks cannot be derived from these streams.

For reproduction the supplied procedure uses `python -I -B -S verify.py --jobs 4`
at the extracted archive root and `python -I -B -S review.py --log replay.log`
with `replay.log` a saved complete driver stream. The reading copy is
unsuitable as a runnable replacement. To check identity as I did, compute
SHA-256 on the supplied inventory bytes and compare to driver line 2.
Compute the same digest on each reading-copy supplement file, stripping
only the added final `.txt` from `.py.txt` and `.rs.txt` when matching
relative names. All 246 matched. The remaining 56 inventory paths are
under `article/`. There are 302 entries, also the opening and closing
driver counts. This checks correspondence, not release authenticity or
which bytes were actually loaded between inventory checks.

The three streams have 2, 1037 and 22 lines and 49, 49752 and 722 bytes
in probe, driver and review order. The reported 06:00:43 to 08:07:19 UTC
window is 7596 seconds. The phase durations add to about 7590.15 seconds.
The driver interval of 7576.5 seconds excludes its initial checks and is
within its enclosing 7589.24 seconds. The review repeats the following
driver times exactly. Parallel durations sum to 26331.9 seconds, below
four times the interval.

| Stage | Seconds | Distinct XZ receipts |
|---|---:|---:|
| four | 7576.5 | 0 |
| five | 6101.0 | 26 |
| large | 3796.1 | 7 |
| six | 3856.0 | 0 |
| three | 3153.2 | 0 |
| twenties | 330.6 | 14 |
| pairs | 529.0 | 0 |
| teen | 388.3 | 45 |
| initial | 17.6 | 0 |
| common | 0.8 | 0 |
| bridge | 44.9 | 0 |
| infinite | 512.8 | 0 |
| star | 25.1 | 0 |

The first four starts permute the first four tasks. The other starts
fit the slot released by large (three ends near 6949.3) and that released
by six (twenties through star end near 5705.1). At no point is a fifth
slot needed. Every stage's output follows its start, precedes its unique
pass, and ends at its specified terminal, including all five subchecks
of six. There is no failure, warning, traceback, replacement character
or unaccounted diagnostic in the supplied text. Times constrain plausibility,
not the truth of calculations. The driver merges and decodes child output
with replacement and line normalization. Some children have replies
consumed internally. This is not a byte record of every child channel.

`verify.py` completes both structural scripts before starting the pool,
takes all results from the mapped workers, checks plan equality and
inventory again and distinguishes a selected run. Its environment strips
Python overrides, uses fresh temporary and cache directories, leaves
assertions enabled and invokes scripts with no site initialization.
`common/launch.py` checks one-shot exits. `finish` closes registered
workers' input, rejects unread output and waits for zero status before
success. I traced the registrations in `large/runtime.py`, `five/runtime.py`
and `six/prices.py` to the shared `common.launch` in their consumers.
The separate graph, quartet, census, early-pair and position processes
also check exit and drain on normal completion. Exit handlers alone
would be inadequate. The infinite short-order use of `large/near.py`
is pure arithmetic and needs no Rust child. A missing reply where a
number or fixed tuple is read cannot silently supply zero.

### Strongest attack on the receipt

The final transcript test is not a proof of execution. For example,
deleting the degree diagnostic or the order-37 short-prefix line alone
would leave `review.py:transcript`'s tests satisfied. It checks selected
messages, stage bracketing, terminals, inventory identity and multiplicities,
but neither recomputes numbers nor even interprets the durations as
numbers. Nor is its consistency check of a declared dependency graph a
proof of that graph's sufficiency. I therefore required the original
full driver stream, agreement with the executable paths through the
sources and trust in the actual execution. The identified lines are
present. The attack defeats reliance on the review summary in isolation.
It does not invalidate the observed driver on those premises.

`inventory.py` demands a complete single XZ stream per file and compares
decoded sizes and counts to `DATA.tsv`. The stage totals in file, record
and term order are teen (45, 5804, 2491294), twenties (14, 4882, 4068801),
five (26, 648, 2366187), large (7, 323, 357168). The last pair of
columns for large counts intervals and price combinations. There are
70770288 compressed bytes and 93 completion receipts for 92 files.
The extra receipt is exactly `L13.xz`, once for the worked chart and
again for the general proof. I matched individual names and repetitions.
Structural decoding does not validate a dual, a tree branch or a pivot.

## Three delicate deductions

### Occupancy and moments, §§17–18

The quantity checked in `five/occupancy.py` is a scaled gain **after**
charging active hulls. The gaps of a triple already formed by increasing
sites cannot be filled by a later site. This validates pruning at the
tariff ceiling in `shapes`. Translation restores all sites, and `reaches`
tests span intersection with the pivot interval, including its endpoints.
A non-AP triple costs its gcd hull exactly once. A selected row containing
the hull activates it. A row intersecting an active AP has empty or AP
trace, since the AP is contained in an owner and can be intersected with
the true pairwise intersection. Two active APs need not meet. The code
respects this distinction. For actual genuine rows a common residue
exists modulo the least common multiple of their pitches by pairwise
consistency. This explains the single phase and the progression implications.

For a multiplier $m$ subtract $m$ on the left, add it on the right
and charge $m$ times the constant. Thus the lower bound of two owners
contributes $-2m$. After all inequalities a binary variable contributes
at most its positive residual. The checker requires positive scale,
divisibility by the price denominator and positive multipliers. It checks
coefficient lists against reconstructed variables and conflicts, with
distinctness where required. The pivot test uses set union. In
`five/tariffs.py` the positive rational denominator means that a positive
printed integer $v$ from `int(g)` gives $g<v+1$. This matters because
`check_short` does not explicitly assert all the printed gain caps.

| Sites | Kind | Observed integer gains, in order |
|---|---|---|
|20–23|4|425, 476, 519, 563|
|24–26|4|1480, 1610, 1738|
|26–27|5|1560, 1764|
|28–34|6|1381, 1558, 1698, 1896, 1640, 1793, 1756|
|35–38|6|2273, 2208, 2151, 2517|
|49|6, restricted|5213|

All corresponding triple counts equal
$D=\binom n3-\lfloor(n-1)^2/4\rfloor$. For 20–23 the amounts
$9M-D-v$ are 289, 247, 193, 127, one more than $6Q$.
With four deletions the ceilings force at least 43, 36, 27, 16 quartets,
respectively. The stronger 23-site result needs level five below.

I read the printed pp. 79–81 including (17.2) and (17.3). At 24–27
the tariff inputs $(u,v)$ are $(17,5),(17,5),(21,6),(8,0)$
and separately $(0,0)$ at kind 5 for 26. Without a four-term core
a crooked quintuple has $t_R=10-f$ AP triples, so the code's
$(9-f)_+$ is exactly the indicated premium factor. The use of the
half-unit grid at kind 5 is exact for these inputs. Put $d=n-2$,
$k=d$ except $k=0$ at 27, $L=5d-10$, $J=25d=2K$, $R=8LJ$.
For $(\lambda,\mu)=(a/b,c/b)$ the slope slacks
$b(\mu-c_R/w_R-\lambda a_R)$ in order core, worst quartet,
then noncore $t_R=0,\ldots,4$ are

| $n$ | $(a,c,b)$ | Slacks |
|---|---|---|
|24|(19,2861,50)|0, 62, 233, 81, 54, 27, 0|
|25|(19,3104,56)|0, 17, 188, 36, 24, 12, 0|
|26|(7,1011,18)|0, 0, 63, 7, 5, 3, 1|
|27|(4,992,17)|0, omitted, 128, 96, 64, 32, 0|

Here is an independent way to verify the whole $h$ loop by substitution.
The integer $E=Re$ is
$$
R(h^2-d(d-10))-(Jh-80d)^2
-16L\{25[n(n+4)d+9k]+100dk+(25d^2-250d-625)h\}.
$$
Set $P=E-R(3d+3)h$, $W=R(16bZ-ch)+aE$. A positive $P$ excludes
the input. Otherwise $W\ge0$ suffices. Both quadratics are convex
since $8L>J$. At the first excluded integer $j$ the pair
$(P(j-1),P(j))$ has opposite signs. All later values are positive.
On the earlier range check the integer minimum by its two neighbors,
using only the earlier neighbor at the upper endpoint.

| $n$ | $Z$ | $h$ range | $j$ | $P$ pair | Minimizer | $W$ there | Adjacent $W$ |
|---|---:|---|---:|---|---:|---:|---|
|24|579|199–660|296|−35320100, 7958400|269|133314100|134097600, 137755600|
|25|604|208–718|310|−44713225, 5438900|290|376031100|377433725, 380418725|
|26|578|217–780|324|−54922400, 2793600|261|78559200|79331200, 80139200|
|27|841|226–843|337|−6175000, 59459375|336|131700000|261637500, excluded|

This gives the high branch using the printed moment inequality.
In the low branch $3h\le27d$. At 26 the separate deletion of quartets
uses $15q+3(h-q+g)$, hence $12q+3g$ beyond $27d$. With no quartets
the strict upper endpoints for $15|\mathcal F|$ from the worse branch
are 3967, 4388, 4761, 5362, below $15B$ in each case. With
$q\le22,19,19$ respectively and $g\le q$, or $q\le d,g\le6$,
the combined worst endpoints are 4231, 4616, 4995. Equality at the
last endpoint with $15M$ is safe only because the gain inequality is
strict. At 26 the other branch with a common pair gives 4959.

For the application at $M-4$ the strict endpoints are 4183 at 24
and 4532, 4905 at 25, 26 for $q\le14$ there. The last is
$2444+\max(1739+578+126+18,1561+648+168+18)$.
On removing all quartets at 25–27 take $D+\Phi$ strictly below
3767, 4183, 4521 respectively. Adding at most $15d+6d$ under
the two-pair hypothesis gives 4250, 4687, 5046 below 4560, 4935,
5325. The argument needs the pair and moment estimates of the paper
as premises. The run checks their numerical use.

### The printed degree inequality, pp. 83–85

The 36-site tests in `five/patterns.py` use all reflected choices of
the special site, both diagonals, and every four-element difference
list. The signature keeps multiplicity of exterior sites with the same
adjacencies. For $k=4,3,2$ the largest $k$ weights sum to at most
10, 7, 4, the first $k-1$ fall short of 9, 7, 4, and the numbers
of qualifying choices summed over difference subsets are bounded by
3, 2, 3. The log gives 5379 crossings and 1653 signatures. Translation
of the normalized five-sets precedes the clique tests on 234 heavy
rows and 280 triple lists. Including the first candidate restricts
later ones to its neighbors, while removing it retains the alternative.
Reaching need zero would fail. This excludes 18 compatible heavy rows
and nine disjoint remainders. The 54 geometric patterns yield 171
ordered ones. The pair assignment uses indices in **increasing**
degree order, so componentwise smaller indices give smaller products.
It tests both padding minima 2 and 3 with distinct pairs.

In `five/degree.rs` the nested loops give every nonincreasing positive
list bounded by 67 with $82\le S\le269$. These endpoints follow from
ten pair degrees in $[1,17]$ and excess at most $4\cdot4+11=27$.
For $8t^2=4,5,6,7,8,10,12$ the squared bracket check bounds
$1000t$ on both sides. The upper endpoint belongs in
$(w-17tS)_+^2$ and the lower one in the linear term and
$(stS-w)_+^2$. In the latter term the extra for changing $s=1$
to 5 subtracts exactly the corresponding base term at the same lower
endpoint. Its minimum over the two product lists is safe by the
nonincreasing gain in $w$. The slope $250000(8t^2)S^2$ already
includes the factor $10^6$. All products fit signed 64 bits, for
example $w\le4489$, $1000w\le4489000$ and
$17\cdot1225S<5602000$. Even ten squared differences times two
and the remaining terms sum in absolute value to less than $10^{16}$.
The final division is Euclidean, including for negative values.

The seven slots use $(l,e)=(3,0),(4,0),(3,11),(4,11),(2,11),
(3,7),(4,7)$, with limits $4l+e$. The exact expected worker output
is compared, not just the sign of a pooled bound. The observed 12588931
lists give respectively 62240, −33007, −252223, −327744, −216943,
−151931, −229616, matching the printed table when put in that order.
The baseline is $88(62240)-17(33007)=4916001$.
Full loss is $\max(314463,294737)=314463$, reduced loss
$\max(214171,196609)=214171$, and the two-assignment loss 279183.
Thus the two possible deductions are 4749168 and 3941783, leaving
at least 166833. The proof still requires the structural bounds on
degrees, multiplicities and frequent triples used to restrict these lists.

### Support maximality and transfer to short prefixes

For `five/quintuples.py` tag 0 covers the lower half for each of
28–33. The computed common-site caps are 82, 91, 95, 105, 110, 120.
At 33 a count of 118 or more restricts the center to 15–17, so tag 1
must cover **all** pivots at 15 and 16. For tag 2 the two outward
sweeps preserve any previous hole through the root. All four-site
support owners are added even at nonpositive gain. For tag 3 only
listed supports are admitted. A row meeting the support has weighted
cost at least $3f-2\binom{|R|-1}3$ and a quintuple there with $f\ge9$
is regular and costs at least 19. Missing quintuples are charged
separately including premiums over subsets avoiding conflicts.
The all-owner test precedes the pivot restriction. The code groups
coverage by support, allows reflection of a pivot only for fixed
supports and cannot fill an off-list gap using tag 3. Thus an off-list
repeat is excluded without maximality. One may then choose a maximal
repeat on the list. Using maximality in the first exclusion would
have been circular.

The support counts are 61, 65, 70, 75, 80, 85. In tag order the least
integer margins $pB-D-\lfloor\Phi\rfloor-A$ are
(21, absent, 1, 18), (15, absent, 6, 18), (13, absent, 1, 18),
(7, absent, 1, 18), (1, absent, 1, 18), (1, 1, 1, 1).
Here $D$ uses the current triple weights. At 33 the interval counts
are 3, 2, 89, 56. A margin of zero would fail.

I compared all ten imported gains in `four/check.py:short` and
`three/prefix.py` to the observed kind-6 values at 28–37.
Subtracting the four-case allowances from $qM-D-U$ leaves
525, 378, 240, 30, 258, 75, 50, 20, 19, 6. The additional short
assertions use only the five-extension exception at 31. For triples
the computed sole and several allowances are respectively 444/450
through 31, 480/485 through 34, 531/537 at 35, 544/549 at 36,
557 for the sole case at 37. Subtracting the applicable maximum leaves
479, 344, 218, 20, 225, 54, 41, 9, 9, 1. In particular the zero in
the second slot at 37 supplies **no** several-triple estimate.
The unit optimizations give excesses 8 and 5 on the two size ranges,
so with $n-2$ exterior sites the allowances are $n+6,n+3$ before
restoring a sole triple in the latter case, giving $n+4$ after it.

## Coverage and failure tests

### Initial, common, intrinsic and shared graph calculations

`initial/check.py` takes exact reciprocal squares over the primes through
120 plus $1/120$, with strict comparison to $46/100$. It finds only
$(2,2),(4,4),(6,6)$, each at −1, in the 1275 rectangles
$a+b\le49$. In the sign check non-AP minima at sizes 3–8 are
1, 1, 1, 1, 2, 1. In the search the candidate set is colored by
successive independent classes. A clique needing $k$ vertices must
contain a vertex from class $k$ or later. Selecting the last such
vertex restricts remaining choices to its earlier neighbors, and
reaching need one with a nonempty pool fails. Targets are $B$ in
each large-row neighborhood and $M$ under each window list. The
large-row totals at 9–12 are 1, 11, 67, 299. At 8–12 the list counts
are 1, 1, 4, 10, 20. Zero lists through 7 agree with
$\binom{\max(0,n-6)}{\lfloor N/4\rfloor+1}$. Those orders depend on
the sign and rank implication in §13, not a vacuous clique search.

`common/check.py` visits gaps 1–38 at 39. `grids.ideals` grows a
divisor only after all proper divisors have been included, retaining
ideals with two or more primes. The retained-progression loop adds
pure chains, tests divisibility by 2 or 3 up to gap 78 and requires
the boundary plus twice the cover sum within totient credit. Observed
counts are 80 and 235 with just the gap-six exception of value three.
At $g=36,u=18$, room is $\lfloor2\cdot18/36\rfloor=1$, but there
is at most a single vertex in the strict-multiple graph and the
only possible prime multiplier is 2, omitted in the prime-2 choice.
I used no general vanishing of this room. The program checks both
support caps at every order 28–39, the two-gap base when $2g\le38$
and the integer inverse for $1\le p<1600$.

`common/root.py` starts at a primitive two-set, adds the full hull
for a reduced ratio of sites, and normalizes gcd and reflection.
It tests the extra shapes for $k+1\le z\le8(d_k-1)^2$ and
$\max(k-1,\lceil z/2\rceil)\le A\le z-2$, screening by the coprime
count. The connected counts at 5–9 are 13, 45, 172, 673, 2759.
The combined lists needing premiums have sizes 9, 3, 8, 10, 18.
A weighted deficiency below $d_k=\max(3,k-3)$ would fail.
`common/blocks.py` enforces $m+e+a+b\le n$ and takes a minimum
over admissible multipliers with the width of that same bound.
Pair-list ordering maximizes over both first choices. `saving` uses
the full list of widths. It still needs actual disjoint lists,
exclusions and simultaneous ordinary counts. A numeric inequality
on the lengths alone cannot prove these properties.

`four/tariff.py` tests $9U(k)\ge2k^2$ at 2–127 and the tail comparison
at 57. It scans $4\le a\le56$, $1\le b\le a-2$, using column
$\min(b,5)$. All residual jobs must have $a\le30$. The response
count is checked against the generated list, 199 jobs of which 28
use the global table. The rest require $b\le11$ and the reported
search visits 803378 nodes. The reduction to that diameter and the
analytic tail remain mathematical premises.

In `four/graph.rs` an AP is nonzero and every site after the first
has a predecessor at the first gap. Pitches with a fixed phase keep
every compatible residue modulo the gcd with 6. Phase 6 keeps them all.
For each other pitch a joint rank sums the **maximum** per residue,
allowing a single actual residue. Genuine rows survive their own
trace. In the full search the walk expands an interval about the
pivot. A crooked nonempty trace cannot recover by extending an
interval. On the exclusion branch an empty trace is forbidden for a
genuine row only when all its sites are exposed. Without a limit
the list instead consists of AP cores plus one exterior site and
genuine rows, deduplicating equal crooked masks. Empty phase bins
are permitted and contribute zero.

In the edge test a quick acceptance adds a possible edge. A rejection
uses actual intersection or an upper bound on jointly compatible
genuine counts. Thus a true clique uses at most one vertex per
greedy color. Sorting first by decreasing rank makes the stored first
rank an upper bound for that color. `four/placements.py` uses a
saved coloring only with weak enough count floors, size cutoff and
site restrictions, for a fixed board, pivot and phase. It subtracts
the genuine floor only for a mixed graph. A limit failure gives
`0 0`, which is unavailable for an exclusion. The caller can skip
totals at a cutoff only following a successful complete coloring.
The interval traversal advances a lower endpoint or partitions the
nonunit counts or the site mask. Its exact refinement uses the
step-dependent allowance and every deferred singleton must pass a
separate check. `meter.charge_limit` reduces a contradicted integral
threshold to threshold minus one. The finite number of `screen`
passes returns remaining ranges on exhaustion. It cannot declare a
contradiction just for reaching that limit.

### Height, infinite and star

The two step functions of `bridge/fine.rs` reproduce the schedule.
Where equal, one strong check suffices, and where distinct both
checks run. The strong solve subtracts $n-1$, the extra four solves
subtract 4 starting at 8 for 24 and 9 for 25–27. The fine sweep
reports 219 solves, 510 bins and 22977 detailed displacements.
`base.rs` computes the nonnegative sieve through 675, signed-arm
prefix maxima, both extents in the distant test and the debt. Fine
tests all displacements not already closed, optimizing the allowance
over prices **before** taking the minimum over ordinary states and
parities. A zero coefficient gives unlimited allowance only when
the remaining budget is nonnegative. Other signed quotients use
Euclidean division. A bin extends only while
$V(r)=r(n-2)-\binom r2$ fits. This function is nondecreasing through
$n-1$. The middle calculation considers both arm orders on the upper
board with target $B(l)-l+1$ at the lower order. It charges the
increase of $V$ on extending the size bin. A failed group shortens
and a failed singleton aborts. The five consecutive intervals
152–249, 250–379, 380–450, 451–575, 576–675 have thresholds
28, 30, 32, 34, 48 and group/bin counts 50/342, 34/231, 9/71,
12/87, 8/39.

`infinite/omitter.py` checks the prime and stronger sieves on
16–255 and 32–255, both small-regime endpoints, the strip and
$112(224-14)=23520$ rational boxes. The endpoint upper bound
including rounding is $734134793891/1478412000000<1/2$.
The maximum at $(1,64)$ is
$1448485973897/2985900044400<329/676$, leaving the prescribed
$9/676$ allowance. `rates.py` starts at $\lfloor19i\,256^2/100\rfloor$,
includes core lengths 2 through $a-i$ and checks $50t\ge9ia^2$
on 30–255 and positive ordered suffix prices on 7–255.

`short.py` uses the 167 successive ends in `bands.txt`. It starts
at 1000 and requires the next start to be 14400 at exit. It loops
from 4 through $\lfloor\sqrt{729n-1}/20\rfloor$ and requires
$\min(S(n,4), B(l)-l+1-G_*-c)\ge p$ before advancing to one past
that endpoint, starting at zero. The reported counts are 31669
intervals and 97132 near calls. Only component zero of `near.cap`
is used there, with $r\ge2j+2$, $1\le j\le4$, and ordinary floor
$(p-S(n,4)+S(n,r))_+$. This uses stock and per-pitch functions
independent of the 80–999 trees. `scaled.py` computes the maximum
over ten surplus fractions and the tail, $7/576$. It checks all
$162\cdot257=41634$ boxes including column 256. Its peak at
$(80,216)$ is $1167158005813381/2347820384256000$,
below $1/2-5/(4\cdot14400)$. The uniform bounds extending the
sieves, the price from 256, the surplus tail, the monotonic envelope
and the continuous-to-grid arguments do not follow just by sampling
those boxes.

`star/thresholds.py` uses $\lceil2n/3\rceil$ on 15–31, first
applicable endpoint through 239 (including decreases) and the
ceiling of the specified ratio times $N$ thereafter.
`finite.py` tests supports on 15–239 and the sieve/run comparisons
at 10–239. Its bins group adjacent deficit intervals only while
the same omitter ceiling and size floor hold. `finite.rs` reads
the order and positive bin count in sequence at 32–239, considers
the root splits and requires excess below 100 in hundredths.
There were 63213 bins with maximum 84 at 42. The four modes are
tried for every root position, with the ordinary-omitter branch
when the right arm can contain one. Without ordinary omitters
the direct proof is needed for mode zero at $y\le N$.
I checked the maximization in the ordinary branch. Before the
binomial term reaches the fixed deficit, gain is nondecreasing.
Thereafter its increment at $b$ is
$100-p(l+\lfloor b/2\rfloor)$. Thus the value just before the
change and the clamped last nondecreasing endpoint suffice,
using the upper end at $p=0$.
`angles.py` checks the wheel, then the splits and pivots through
287 (4022870 configurations), all nine cumulative bounds, medium
primitive and crossing bounds through 1599 and the two endpoint
regimes. For example the column at threshold
8 gives $106097/792<140$. `scale.py` starts with all strips between
adjacent price thresholds and both parities, skips a box only if
its lower corner has $x+z>1$, and puts both halves back for every
unproved parity. Too small an unresolved width raises. The four
starts 240, 300, 500, 1000 with ratios $7/50,3/25,1/10,3/40$
report 2282, 1537, 1017, 1199 terminal comparisons and strictly
negative maxima. This only extends to intervening and larger orders
using the analytical majorants of §11.

### Sixth and Fifth

In `six/root.rs` a reflected row can start at positive displacement.
The other displacements have increasing absolute value with a fixed
tie break. The hull sites of a new pair with zero and an earlier
displacement have already been visited. The assertion on every
nontrivial hull index checks this fact. Thus the charge for a skipped
site cannot be repaired. For each remaining candidate the charge
against previous sites is a lower bound, and the sum of the cheapest
required number is also a lower bound. Stopping at charge $2(k-3)$
is sufficient, including with the unit bonus. Every smaller charge
of sufficient row size faces an AP and single-deletion test. The
observations in $(n,k)$ order $(200,6),(200,7),(200,8),(240,9)$
and then augmented $(200,7)$ are 135302, 189452, 239831, 419360,
187842 visits. I checked the extra unit in the six and augmented
seven comparisons. These are visits including APs.

`six/shapes.rs` tests sizes from the cutoff to the board size, and
pitches of a longest progression of length $\ell\ge3$.
Length two alone gives no nonintrinsic triple and cannot have $f<p$.
The two initial screens use the maximum running ratio of good triples
to $\ell-2$ and the lower bound $(t-1)(t-\ell)-(t-2)$ of §7.
Relative to the chosen run, a triple with one or two extra points
cannot have a good hull when it would extend the run, exceed its
length or need too many extras. The two charges are disjoint.
At a leaf, summing $\varphi(j)$ for each contained run of $j+1$
sites charges all middle indices coprime to $j$ once at their exact
hull. The actual longest run and cost are then used, ties allowed.
Duplicate normalized masks give the same $f,\delta$.
`six/color.rs` restores translations and uses descending positive
weight before opening incompatible classes. There is no independent
list of those shapes or classes in the transcript. Correctness here
depends particularly on the initial screens and complete worker I/O.

At 49 the 38 normalized exceptions with $\delta>1$ all have size
seven. In any one gcd class intersecting rows have the same residue.
Translate its leftmost point to zero and choose an owner there.
`prices.debit49` tests every possible first owner and all compatible
translates in descending charge. The first empty span list excludes
all larger gcds by monotonicity. The observed charges
$88+88+60+30+14+12=292$ give successive differences
$21(M-X)-D-5213-292$ at 37–49 of
27, 135, 228, 304, 384, 424, 424, 424, 424, 380, 313, 221, 104.
The two separate minimum-six margins at 37,38 are
$15M-D-U=558,99$.

`raises.verify` checks the four and two respective price rows of
`TABLE` over every root of the 79-site exceptions, using the
one-deletion price exactly at $\delta=1$. It checks $3f$ total rooted
terms per row before testing $j(\mathrm{price}-f)\le iA_R+B_R$.
The cutoff and root counts are 15/24606 and 22/42994. The six
test also appears in five, consistent with a separate process cache.
The debit calculation takes the lesser of the clipped increment and
a joint-denominator bound, with increases truncated only where the
priced difference is integral. `pitch.rs` uses the divisor assignment
with period dividing 30. Reflection preserves the divisibility tests
since the tested primes divide the distance. A descending suffix
maximum on the previous row of the rectangle accounts for every weakly
decreasing choice of successive widths. Profit is made nondecreasing
in line length. `prices.ord_pr` uses the upper count for a nonnegative
adjustment and lower count for a negative one.

`prefix.verify` includes ordinary count zero through stock in bins of
at most ten. For the bands 50–65 at $(8,4)$, 66–79 at $(9,4)$
and 66–72 at $(8,8)$
the debit/least-margin pairs are 915/1532, 1129/8235, 1860/950.
`coverage.short` uses both initial minima, $r=7$ and also 8 from
66, with $s=r,r+1$ and a bound 15 using common prefix through
$r+1$. Only $(5,7,7)$ is left. `upper` adds the minimum-eight cases
from 73, $r=8$ from 66, and $m=r=7$, splitting overlaps 3–5
and the two edges below 68. A restriction on the overlap under
test alone does not remove other overlaps in the population bound.
`bands.offers` rechecks those against the charge floor. `tall` starts
at 7,8,9,10,11 on 39,41,51,62,74, with an upper size of 15 in
the last group. It also covers undistinguished cases. The residuals
in `narrow.initial` are $s=6$ at 39–59 and $s=7$ at 41–61 with
two modes below 50. `six/seven.py` uses both splits for $(6,7,7)$
throughout 50–79 and verifies an empty catalogue at price six.

I checked the handling of surviving boxes in these calls.

* `bands.sweep` partitions all ordinary counts, returns survivors at
  its resolution limit, and does not discard an inconclusive iteration.
  Small allowance is deducted from the target. The floor
  $w\ge\max(C,2C-J)$ and the converse $C\le\min(W,(W+J)/2)$
  use $J$ on the appropriate retained sizes. `seven.locate` uses
  componentwise weaker grouped floors and larger ceilings, checks the
  reply length before any zip, and assigns the price to every covered
  lower endpoint.
* `area.top` forms an independent set of needed pivots and phases using
  ordinary slots and the necessary deficits at pitches 2 and 3. It
  removes each returned pair, and requires the set to end empty. This
  catches repeated or lost responses, including a mistaken empty
  result at positive demand. Group refinement returns unresolved boxes
  at its depth limit. I count 125 general area calls on 41 orders,
  105 seven calls on 30 orders and 4396 narrow chart calls on 23 orders.
  For example a zero chart count at 60 means no chart is required
  after the preceding tests at that order.
* `holes.raw` and `five/marks.raw` descend through vacancy intervals
  left first, retaining a lower endpoint of any unresolved interval.
  The subtraction of $\binom k2$ allows for intervals shorter than $k$.
  `marks.rs` sums the two strip orientations, rounds rates upwards
  at scale 10000, budgets the intersection of strips once and takes
  minima of alternative bounds for the same cell before combining
  cells by maxima. The Python caller uses the stronger second output
  only through seven. `five/native.pitch` tries segment length and
  position up to reflection, bounds both touching and missing groups,
  then subtracts unavoidable loss from stock. A candidate deficit
  budget admitting no sufficient charge can exclude all smaller
  budgets only by inclusion of their possibilities. These computations
  require the strip, assignment and pitch inequalities of §§17,20
  with the original witnesses and genuine ordinary intervals.
* In `five/chart.rs` the genuine masks and one-deletion masks straddle
  the stated pivot. For a covered cell an empty trace is possible.
  For a genuine row it is forbidden. The latter also has the prescribed
  short-row hit requirement if present. `narrow.simplify` can replace
  profile $b$ by $a$ only when both ordinary floors weaken and
  $g_a+\sum_d(B_d-A_d)_+\le g_b$. Thus even the maximum possible
  loss in clipping still leaves the new floor. At an edge at least
  one same profile must pass the joint ranks. The optional recoloring
  moves blockers to distinct permissible destinations and removes
  them in reverse slot order. A limit on those attempts opens another
  color. An unresolved group at the Python depth limit remains live.
  All remaining pivots in the lower half use all six phases after
  failure of the unrestricted calculation.

In `five/palette.py` the denominator $\operatorname{lcm}(1,\ldots,b-1)$
accommodates every position ratio for a repeated site on a hull
through the fixed pair. In units of this denominator the possible
extremes are $-(b-2)$ and $b-1$. The partition check uses all
indices exactly once, checks incompatible pairs within each part,
and checks distinct assigned coordinates. Those coordinates must
be in every row of their respective parts. Off this catalogue,
a row has an unrepeatable site, which cannot be used in another
selected row. In the specified five size ranges the shape counts
are 26,68,18,60,42 and labeled part counts 16,26,14,26,24.
The respective unlabeled allowances are 3,12,0,6,0.

At 34–38 subtract $\lfloor(D+U)/q\rfloor$ from $B,B,B,M,M$
to obtain 37,36,37,38,7. These floors matter in `five/retained.py`,
in particular at 38, where a sole quintuple or a class bounded
by six is insufficient. Its other cases use $r=5$ or $6$ through
the height caps 13,14,15. `middle.py` and `distinguished.py` start
at $[5,5],[6,7],[8,10],[11,\mathrm{cap}]$, split both size and
ordinary ranges inclusively and try both repeated and other cases.
The bound on sizes from six is applied only to the latter in the
six chart. `five/seven.py` addresses $(5,7,7)$, with partial,
core and crossing tests and the AP5 extensions. It decreases the
extension cap by testing the ordinary maximum over all pitches.
If positive, failure on a singleton is fatal. Both here and in
`retained.refine` the synthetic upper bound is reset to $2^n$
before using the smaller allowance. Keeping the larger inherited
charge floor is conservative. The 30 extension lines total 760
reported bins, the 42 retained lines total 2835 initial items and
4512 calls, and the 46 distinguished lines give 6044 and 12280.

### Fourth

`four/contacts.small_prices` checks the 79-site supports and bases
for gaps 1–78, allowing the stated gap-12 surcharge, separating the
exceptional ideal and checking two gaps where feasible. `tiny.py`
uses 25 sites, gaps through 24, both clips and the gap-six terminal
test. It forms unions of runs on 2,3,6 through the pair, discards
APs and visits cliques while updating the set of sites of multiplicity
one. The stronger bound is tested when this set is empty. Excess
is at most one. Reflection restores both orientations for $x<9$.
At 9 the loop already includes the reflected masks. There were
5795 terminal visits and 7,2 exceptions after orientation. Every
clip-two exception uses site 24, precluding it below 25.

`four/check.py` tests sorted equality of generated cases against
a separate schedule, and distinctness. There are 19 short L tests
ending at 7 for 24 or 8 through 27, and 19 other short cases, with
B,N,D,T added at 27. Above 27 I get 1020,1435,728 at retained
minima 4,5,6 by counting A,B at four, U,V,N,D from five to caps
9,13,14,15 starting at 28,31,61,71, F from 37 and S,K from six
and order 38. The 164 ordinary stage lines, four transversal lines
and one pair line give $3197+19+5=3221$, 725 graph cases and
$21670+569+90$ boxes. The nonzero maximum-color column is a
successful shortcut, not the required bound for each box.

Below 27 the strict minimum-four use at $r=4$ needs at least 14
quartets to eliminate the alternatives bounded by 13. At 27 the
D,T allowance is 14. The D matching loop starts at two, star
multiplicity stops at four and there is no extra contain-or-miss
case. This needs the partial-hit hypothesis. The prescribed-triple
L,T target at 24–27 is $M-4$, excluding the restored triple.
For V from 37 the quartet refinement retains a box if it could
still work at even one pivot and center. Early exit requires that
all remaining boxes be retained. In the main placement, failed
separate site masks are merged for further testing. A failed
restricted phase can restart on the full job list but cannot
pass without closing it. No inference of monotonicity of greedy
color count under deletion is needed.

### Large and the local inequalities used across stages

I tested the small-root interpretation in §22.5. Put
$A=n+1-2s$ and $Q=P-s(n+1-s)$. On the nontrivial branch
$A,Q>0$. For any number $j$ of cuts the same argument can be
applied to any prefix of these cuts. Each identification loses
at most $s$ intervals by the witness condition, with starts
remaining in order and the two sides of every pending cut still
separate. Thus $4Q\le(A-i)^2$ at every $0\le i\le j$.
At $i=A$ this fails, so $j\le A-\lceil\sqrt{4Q}\rceil$,
exactly `near.cuts`. A check at the final count alone would be
unsound. In `four/labels.broad` the first forbidden integer gives
the same type of obstruction. `near.local` tests positive surviving
ordinary floors before applying cuts and checks the edge-clique
length condition. `near.cap` uses the minimum over applicable
estimates at each pitch before summing. For the retained ordinary
floor the calls in both `bounds.price` and `infinite/short.py`
allow all shorter genuine intervals to disappear. Larger boards
use no table of finite cases from `large/check.py`.

I checked these further restrictions on shared prices.

* `four/labels` and `large/labels` require $k\ge\max(5,m)$
  on selected one-deletion rows. The destination range ends at
  $\lfloor N/(k-2)\rfloor$. The chain calculation maximizes over
  distinct divisibility alternatives and passes $2s-z$ to the
  next doubled pitch. Separate midpoint versus common-corner
  estimates cover the low and high pitches without a gap.
  `corners.rs` requires $p>0$ and slack at the actual pivot after
  subtracting $p$ and the extra credit. It passes only $p$ to
  the hitting calculation. The support calculation tests a downward
  closed area at each fee. Any tested nonnegative fee gives an
  upper bound after adding the fee on the slack, so failure to
  choose an optimal fee would only weaken the result.
* `large/triples.py` uses rational fractions and rounds coverage
  down at $10^7$. A negative initial coefficient abandons credit.
  The ordinary-only bound uses $D=1,d=1$. For simultaneous estimates
  `tight.ceiling_t` compares **complete** sums, without picking
  different assignments independently at different pitches.
  `two.py` reconstructs the one- and two-extra-site patterns,
  computes cost from hull containment, retains the greatest refund
  on a duplicate mask and includes both orientations. Alignments
  straddle a common pivot. Within a class of incompatible translates
  one may charge only the greatest value among spans that fit.
  The successive increases times $\lfloor N/\mathrm{span}\rfloor$
  sum those maxima over possible dilation factors.
* `centers.losses` checks length and range of the entire response.
  It uses the omitter tables at original thresholds with the
  specified retained minimum. The Rust position-free and positioned
  routines bound all longer untested central lengths by the balanced
  area. In the positioned routine the initial deficit allowance is
  one less than the excess of area over best. Replacing it by a
  smaller probe preserves the earlier upper estimate for the cases
  now outside the probe. A failed probe implies deficit at least
  probe plus one. The ordinary credit used for coverage remains
  separate from actual ordinary contacts. These inferences need
  §22.6's per-gap saving and endpoint hypotheses.
* The availability of each label, refund and cut bound requires
  the paper's local combinatorics. In particular one cannot take
  several mutually incompatible enlargements to supply original
  short omitters together. Extra coverage must consist of distinct
  cells covered by actual intervals and must never supply another
  hitting witness.

The tree reader enforces consecutive orders and tests the maximum
applicable height bound over each interval. Its initial ceilings
15,16,17,29,33 and $\lfloor\sqrt{4n-1}\rfloor$ start at
80,130,141,152,380,576. These only weaken the first height column,
including 47 at 576. A threshold leaf is allowed only with upper
order 152–249, local target at least $B(152)$ and lower threshold
at least 28. Since $B$ is strictly increasing the original orders
in that branch are also at least 152. An order split requires the
target at $n-1$ and empty facts. It trims after removing the
padding site on one branch and starts the other at $B(n)$. The
minimum, two thresholds and two genuine counts split into disjoint
integer children. The only legal empty node is for a contradicted
state. The ordinary bound in trimming counts short rows through a
pair, and the nonunit term takes a maximum over one **same** gap.

`bounds.evaluate` recalculates both sides at every instruction with
positive integral multipliers. Classes split at 31 and the two lower
thresholds, with distance clipped to five. Thus the uniform long-row
lower bounds and monotonicity of the price at the least represented
size are needed. The costs include both genuine excess columns.
With nonnegative column coefficients a negative bill is impossible.
Otherwise the least coefficient must be positive and the population
bound is $p+g+\lfloor\mathrm{bill}/\mathrm{least}\rfloor$.
ID 9 is legal only for the exact contrary charge, with right side
$w-1$. A contrary exclusion proves a lower bound only for this
branch. `w` copies the facts, takes maxima of lower bounds, minima
of ceilings and credits only holes beyond $\binom k2$. `c` checks
the ordinary floor used and requires a strict improvement of the
nonunit cap. A pivot leaf uses flags for no quartets, common pair,
common point or unrestricted quartets. `pivot.py` checks cyclic
discrepancies first. `pivot.rs` uses the 1,2,3,6 modes for the
active pitch subsets, both conservative endpoints on a missing-cell
bin, and a large failure value $10^9$ if the width bound fails.
This cannot pass. The leaf adds **only** the upper ordinary count
to the returned total and tests against its local target.

The seven consecutive files lower through east cover 80–102,
103–151,152–200,201–249,250–349,350–479,480–999. Differencing
the cumulative statistics gives 23,26,25,25,50,65,109 intervals
and 65379,92856,62287,45237,55571,19124,16714 combinations.
Methods 3 and 2 contribute 77970 and 9248 implications, and
levels 0 and 1 contribute 54244 and 11654 center steps, together
153116. This leaves 204052 direct tests. There are $120+55=175$
pivot leaves. The final next order must be 1000. The log does
not print the individual branch prices, empty leaves or choices
of parameters. Counts here corroborate the traversal. Only the
executable predicates and successful run supply their inequalities.

### Transversals

For each order 13–27 `pairs/star.rs` tries
$\lceil n/2\rceil\binom{n-1}2$ center/exterior-pair placements.
The avoiding APs of minimum three are sorted by decreasing usable
price, so each prefix tests the weakest admitted price with that
many available rows and the ordinary correction. Fallback and best
are both compared with $B$ and all failure counts are zero.
For `two.rs` I checked the two exclusive counts against
$(n)_5/2,(n)_4/4$ and the extra and triangle counts against
$(n)_4/2,(n)_3/6$ where $(n)_j$ is falling factorial. When
the two extra sites coincide, exchanging that site with the shared
one does not change either witness, accounting for the second
factor of two. All four types require zero surviving pivots.

At 28–57 `empty.rs` and `direct.rs` agree order by order on the
excess and three refinement counts. The largest excess is −4
at 28 and 29. The direct total 458955 equals
$\sum_{n=28}^{57}\sum_{g=1}^{n-1}(n-g)(g+1)$, counting both
endpoint pivots. The 617 hard positions give 14028186 witness tests,
with 29986 further refinements. Both marked triples are tried
without imposing a pivot and their two further sites may coincide.
One code counts APs explicitly and tests every remaining ordinary
common count, the other uses rectangle counts and a lower floor.
They share mathematical estimates.

`long.py` checks the stock identity and the inequality for size four
on 58–2499 and (14.8) for nine from 80–2499. Peak excess/order
is −1/61 and −79/81. The integral breakpoints use 100 times the
least common multiple through 50. The two-way estimate includes a
remaining $1/50$ before dividing by four. Its largest value on
10000 cells, at $(12,33)$, is
$38150517747183018042004810193377302899957261621/
76832614714378523984020461046077182407680000000<497/1000$.
Application beyond the grid requires the uniform tail inequalities.

In `both.rs` the first counter through 999 is independently
$\sum_{n=28}^{999}n\sum_{b=4}^{n-1}(\min(b,a_*)-3)=1649294702$
with $a_*=9$ through 79 and 8 thereafter. The class nine uses
the larger contact ceiling at $b$ and only a lower size bound at
nine. The two endpoints are at $x,x+g$ and pivot $x+w$ for
$0\le w\le g$. After the aggregate bounds, both exclusive
counts and the joint ordinary count vary to their ceilings.
The remaining counters end at 735668,9117966,139112587,80377540,
521613,30996051,9050. A final feasible tuple would fail above 27.
For smaller orders each such tuple emits a rank request.
`early.py` consumes every line through the 15 ordered end markers,
groups only at fixed position with an extra split at 13, and
takes **separate minima** of ordinary, nonunit and total floors.
After removing the pair the required bound is below $B$.
The common site below four and the pair-hit constraint are
retained. An incomplete list at 200000 gives no saving. The maxima
in order are 79,94,107,118,134,144,163,167,196,206,230,245,275,
297,314, all strictly below their respective targets.

In `one.py` and `one.rs` at 28–51 the last value is $s_*-1$,
including decreases in the schedule. With the leaf to the right
at gap $g$, right arm $R$, and $0\le w\le g$, I get
$\sum_n(s_*-4)\sum_{R=1}^{n-1}R(R+3)/2=5191512$ trials.
The empty ordinary union has arms $(0,0)$ even for positive
displacement. Nonempty choices must reach $w$ and have at least
three sites. The leaf enumeration separates a possible multiple
case and all indicated single cases. The ordinary intersection
length runs from $g-w+1$ to $R$ with the union-length test before
the crossing comparison. The other three counters end at
807699,20871561,74850647. This test cannot assume the two-point
replacement rule whose proof depends on it.

### Triples

`three/check.py` checks the reserve inequalities through 64,
support through 39 and every eligible ideal through gap 95 with
the weighted room on 96 sites. The nonzero fees are at
6,10,12,18,20,24,30,36,42 with values 3,1,3,3,1,3,7,1,1.
The short `links.rs` calculation tries $4\le d_h\le n-3$
for a unique pair on 13–27 and without a pair on 20–27.
Matching is enabled in the latter only from 24 with $d_h\ge5$.
A surviving unique case on 20–27 would abort. The others use
the floors over the whole surviving range, not just a single
result of bisection. At 13–19 the rank counts are 16,13,12,14,
12,2,4. The first four orders needed 12,3,3,1 tests with the
pair specified. The code then considers each other endpoint
whose pair spans the pivot. An unsuccessful unguarded test can
short-circuit because all relevant guarded cases still have to
pass. At 20–27 the counts are 67,65,56,42,14,27,9,3, with
11,4,3,0,0,4,0,0 needing phases. The comparisons are strict
at $M-1$ with the pair and $M-(k-3)d_h$ otherwise.

Long mode takes exactly 212 arguments, the inclusive last sizes
on 28–239. The detailed extent counts by successive differences
through 29,51,96,239 are 7279,110480,143709,52824. The neighbor
bounds requiring the completed pair argument are restricted to
51 and below. From 52 a two-slot survivor requiring more than
$n-3$ crooked omitters can be eliminated by retrying with at most
one pair, since two pairs would force the smaller sparse bound.
The 87 padded groups at 240–999 cannot cross 300 or 500. The
upper endpoints use $(7N-1)//50,(3N-1)//25,(N-1)//10$ for the
last unexcluded integer, where // denotes floor division. Failure
shortens a group and is fatal on a singleton. The normalized tail
sum $329/800+3/40+13/1000=1997/4000<1/2$ needs the decreasing
error bound of the paper.

`three/empty.rs` uses the three overlap types. In masks their
witness lists are $(11,21,38),(7,11,28),(7,11,13,14)$.
The shared pair in the second type can be reflected and the three
single contacts in the first can be ordered up to reflection.
The tetrahedron uses all four faces at ordered sites. The abstract
test checks that every allowed trace contains a chosen pair except
the stated three-site alternative. Later tests use all eligible
pivots and maxima over twelve phase classes for nonunit ranks.
All 46 order lines are present through 73. A low or zero detailed
pivot count reflects pruning at earlier bounds. For 74–999 the
minimum (T2) margin is asserted to be 29 at 74. For the tail
$5/12+2/\sqrt{999}+8/999<1/2$, already using $\sqrt{999}>31$.

`three/ranges.py` uses the second height bound, allowing 22 at
134–151 and $\lceil n/12\rceil$ from 676 since
$\sqrt n\ge26>12(27/20)$. Each padded group uses the largest
threshold minus one and the smallest $B$. All $4\le r\le s$
up to that limit and both types enter with ordinary range zero
through the appropriate pair-restricted stock. Every interval
survives until an exclusion or an inclusive split. A surviving
singleton fails. I checked the optimization in `mode` by taking
the forward difference in root position $a$. It is
$$
\min(t-e-a-1,t-3)-\min(a+1,t-3)
-\min(f,\max(0,t-s-a)).
$$
The last term can increase by one only while the preceding term
decreases by one, since $s\ge4$. Thus the search for the maximum
is valid. The line missing the root is tested separately.
At endpoints 121,151,249,299,349,450,575,699,849,999, widths
1,2,3,5,7,9,10,15,19,24 give group counts 16,15,33,10,8,12,13,
9,8,7 and interval counts 14595,17073,54820,16191,11458,16204,
15242,26796,38973,47013.

`three/positions.py` fills the preceding range, 28–105.
The upper pruning in `first_remaining` advances to one past
a **proved** ceiling, returning all skipped failures to the
position test. At $r=4$ modes 0 and 1 apply, above four modes
1,2,3 apply. For $r\ge6$ the prefix test covers both types
through 36 and only a sole triple at 37. For $(6,6),(6,7),(6,8),
(7,7)$ at 37–53 every other applicable mode has a separate sweep
at effort 2, then 3 if needed. Its original minimum is three,
retained minimum six. The losses are $n+6,n+4,n-1$ in that
order. For the last, the only possible repeated exterior sites
are two end extensions of a triple. For $b=0,1,2$ such sites,
$b+\binom b2$ nonempty subsets give at most $n-2+\binom b2$
short members including the triple. Using $n-2$ regardless of
$b$ would miss a case.

For each surviving ordinary singleton the exact positions are saved
even on early convergence. `positions.rs` uses $h\le c$ by
reflection and reduces $h$ only at equality. It flushes each
survivor through marking and requires an empty buffer at EOF.
`marked.rs` reflects both coordinates together, sieves genuine
candidates against the retained floors, and evaluates deletion
labels in decreasing order of ordinary floor, counting each label
once per slot and nonunit threshold. Four unsuccessful sharpening
passes retain the case. The following are sums over orders.
The first count has to match the Python count **before** the
marking reduction. A positive first count past 57 would fail.

| Orders | Saved | After marks | Reaching bands | Groups | Split phases |
|---|---:|---:|---:|---:|---:|
|28–34|2319582|837767|756462|3654|2|
|35–39|1326386|138549|114786|311|0|
|40–45|680871|1550|1072|22|0|
|46–57|148438|0|0|0|0|
|58–79 and 80–105|0|0|0|0|0|

`lists` uses L,M at four and Y,T,T at five. At five up to six
genuine quartets can be lost. For retained genuine total $t$,
initial ordinary count $p$ and nonunit interval $[g,u]$, the
new nonunit count lies between $\max(g-6,t-p)$ and
$\min(u,t-p+6)$. The code intersects this with each total's band
and takes an enclosing union over positions. `finish` requires
a full six-phase retry after an unresolved unrestricted job.
The smaller `short_books` covers M from four and Y from five
through 5,8,9 on 20–22,23–24,25–27. At these orders M uses
three opposing sites and the last size at least five. Y allows
the second list to have size $s$. Both `meter` and `placements`
suppress the pressure needing exact $r=5$ there. This application
requires at least five labels and the small-omitter argument
before calling the short-order bound.

### Teen

`teen/center.rs` uses the two three-witness types on 13–27.
It reflects the ordered contacts and breaks reflection ties with
the remaining sites. Counts sum to $(n)_6/12$ and
$((n)_5/4+f)/2$ with $f=0$ for even orders and
$\lfloor n/2\rfloor(\lfloor n/2\rfloor-1)$ otherwise.
Each pivot between the greatest minimum and least maximum is tested.
The weakening by compatible residues modulo 12 precedes the ordinary
interval search. The surviving witness lists pass a pivot bit mask
to `terminal.rs`. A private triple cannot coexist with a different
owner containing it, so its color may also take mutually incompatible
literal rows containing that triple. The fallback uses all legal
physical masks at the pivot, checks the actual number assigned and
the compatibility of every color class, and returns $M$ on failure.
Including the witnesses, the maxima are
82,95,109,124,141,158,176,194,214,234,252,272,296,315,338,
all below $M$. For tetrahedra through 19, the reflected counts are
365,511,693,924,1204,1548,1956. Zero literal checks means no
physical fallback after the token bounds including four held rows.
The upper values are 81,93,105,117,132,146,161.

In `teen/charts.py` the unrooted catalogue uses a subset sum of
hull multiplicities subtracted from the number of triples, keeping
cost below 15. At most three intrinsic edges on at least four
exterior vertices yield a vertex of degree at most one, so all
but possibly one extra site lie in a union of hulls through a fixed
pair. The four-edge case needs five vertices, with sizes four and
five directly supplied. The chart recomputes gains, activation costs,
rule indices, conflicts and residuals. A support and a pivot cannot
be independently reflected. The exact sets checked for the 40
chart files are as follows.

* At 13–19 B uses unordered pairs $a<b$, $a+b<n$, G uses ordered
  distinct pairs before their reflected pair, D uses a lower-half
  center. Each uses every pivot. M uses a triple no greater than
  its reflected mask and every pivot in its span. The least-rank
  restriction on other matching edges requires choosing the initial
  triple by the indicated rank.
* L at 13–14 and Q at 15–19 need just lower-half pivots. W at
  15–19 takes lower-half centers and all pivots. All set equalities
  held. The worked L13 calculation $18578<18592$ at one pivot
  alone would miss six others.
* The comparisons are strict below price times $M$ for B,G,M,L,
  below $15B$ for D, below $8M-205$ for Q and below $15(M-j+1)$
  for W, with $j=22,23,24,25,29$. The Q integer peaks are
  641,767,924,1065,1210. The W peaks are 1253,1482,1760,2022,2234.
  Even the final W comparison leaves a positive strict gap.

`teen/twins.py` checks exactly one unrestricted record for each
reflection representative of two AP triples meeting once. It
computes the witness charge at zero-based index $j-1$, keeps
all support owners, prices intrinsic triples meeting both once,
chooses one pair of owners for each support and charges residual
slack at its actual upper bound $n-3$. The exceptional restrictions
refer only to pairs outside the critical set, all checked first.
The five DUO counts are 281,337,440,515,649 with upper bounds
109,124,141,158,176. The omission and support inequalities here
are inputs from §16, including the stated dependence on the
earlier quota and witness conclusions.

### Repeat and Middle

`twenties/matching.py` uses all $3^3=27$ ordered templates for
possible AP triples on five sites with the derived four-term runs.
For each of 590 distinct relabelings the common coordinates are
the complement of the differing bits. Translation fixes zero and
at most one word from each complementary pair is permitted.
The search carries a set of possible profiles for **each** chosen
word. It prunes insufficient remaining pairs and fails at eleven
words. There are 110351 partial states, zero at eleven.

`repeat.py` uses 1275 nondecreasing degree quadruples from 1–13
with sum minus three at least 21, subtracting the largest applicable
positive decreases in the relaxation. The least difference is 912.
Normalization at 0 and 6 realizes all separations one through three
in a run. There are nine possible extra sites and 21 closed choices
of two or three. Branching on inclusion with only compatible later
choices, or exclusion without restriction, gives excess five.
For two labels, on 27 sites the largest omitted gain is 238,
within 257. Embed the actual board preserving the two labels
and choose its actual repeated exterior set $S$. Repetition gives
hulls of size at most four and closure, so this $S$ occurs. There
are at most $n-5$ available sites after reserving the support and
the labels. Thus replace $8(22-|S|)$ by $8(n-5-|S|)$ without
decreasing the estimates for internal choices or positive single-site
surcharges. Even 257 gives 217 and 225 at 22 and 23.

In `census.rs` initialize with $+1$ at each triple and $-1$ at
its hull. The subset sum then counts precisely the triples present
whose hull is missing. For a marked center use triples through it
and delete its bit from both masks before the transform, restoring
the bit when emitting. Sizes start at three unmarked, four marked.
The respective cutoffs are 15 at 20–22, 14 at 21–27 and anchored
10 at 20–23, all exclusive. The signed partial sums have magnitude
at most $\binom{27}3=2925$. The little-endian encoding reserves
at least five bits for cost. A zero ends a table, applicable row
masks are nonzero and the parser checks uniqueness and expected
tables. The greedy completion of a compressed clique is followed
by checking its edges. In the batched path `edges` checks each
pair for distinctness and forbidden intersection, requires an end
marker and EOF, and the parent waits for successful exit.

`light.py` reports normalized maxima. Multiplying
$15667/96,88799/480,50399/240$ by 15 and taking floors gives
2447,2774,3149. The middle value before flooring is $88799/32$.
The actual check is strict below the next integer. At $M-4$
the three deficits $433,421,361$ give omitter minima 29,29,25.
For the matching application adding $10\lfloor N/2\rfloor+150$
leaves 253,231,171 below $15M$ respectively. Adding $10(n-2)$
instead leaves 313,291,221. These are the two distinct small-omitter
uses. At 23 level five below forces $6q\ge181-40=141$, or
$q\ge24$.

`double.py` requires both omission branches at every pivot allowing
two owners on each support. Branch zero counts for both. I checked
`contacts.objective` for duplicated intrinsic triples. At the common
site the catalog counts through-site triples and remaining crossing
triples separately. Away from it each relevant triple contains a
cross pair. Seeing the same defective triple twice still costs only
half the price. Two **different** such triples already preclude
positive gain. Special owners stay even at nonpositive gain.
`occupy.py` constructs all unions of hulls through the two labels,
propagates occupied colors by inclusion in increasing size and
charges the spare sites separately. The conditional interval
bound considers one-private-site choices separately. Slacks have
cap $n-3$. The surcharge uses the listed omitter minima through
22, and a quartet or 23 quintuples at 23. The codes seen use prices
2,6,8. Of 748,917,1040,1248 pairs the maxima are 191,212,233,255,
all $B-4$. For a later exclusion each required disjunction must
have an already completed member. The loop starts empty, requires
progress and stops only when every pair has been discharged.
A self-reference or cycle without other support cannot succeed.

`support.py` reconstructs the pivot sets by level. At level three
at 23 it uses **all** AP triples and lower-half pivots, with no
repeated-triple exclusion in the clique rule. The other rooted
tests reflect supports and use every pivot. Each required pivot
gets the best certified bound there, then a minimum over the
required set. The observations give the following deficits.

| Level | Orders | Reference | Quartet cap | Deficits |
|---|---|---|---|---|
|1|23–27|$14M$|none|240,166,12,17,30|
|2|21–23|$14(M-4)$|75|519,528,537|
|3|21–22|$14(M-4)$|44|370,455|
|3|23|$14M$|none|562|
|5|23|$10M$|none|181|

At 23 deduct 56 in the reduced family at levels one and three.
The remaining 184 requires 17 small omitters, or 23 if all are
quintuples. The remaining 506 exceeds 383 and 461 in the two
cited applications. At 21,22 the five-or-more comparison is
365 against 370 and 374 against 455. The smaller-label residual
451 at 22 also falls short. These comparisons require the
linearization and degree restrictions *after* double repetition
has been excluded.

Finally `cover.py` takes DN,DF at 27 for $r=s=5$ against $M$
and TN,TF on 25–27 at $r=5$, $5\le s\le8$ against $M-4$.
That is $2+3\cdot2\cdot4=26$ before pivots and six phases.
The deferred graph test needs one common AP triple with at
least five labels in DF or fifteen in TF, with compatible genuine
candidates for that same triple. The caller uses separate minima
of the three floors and the smallest ceiling. A failed group must
split or fail at a singleton. The TF deferrals at 25 are
$226+3+86+90=405$ in 15 queries, DF at 27 has 10 in two queries,
and the other six lines have no deferral.

## Integer semantics and limits of the checks

I used exact integer inequalities, cross multiplication and counts here.
The Python comparisons rely on arbitrary precision integers, exact
fractions, integer square roots and the indicated floor or ceiling
directions. I did not use printed timing decimals as numerical
certificates. Rust overflow checks are important but insufficient on
their own. A cast can discard high bits, a shift can lose a significant
bit even at a legal shift count, and ordinary signed division truncates
toward zero. For a negative numerator and a positive denominator the
latter can weaken an upper bound. It cannot in general be used as
floor division on a lower bound. I checked the relevant directions,
including the signed allowance in the height tests.

Some specific bounds used in challenging the machine representation
follow. These are checks on the called domains.

* The early pairs, teen and census boards through 27 fit 32-bit masks.
  The teen table bounds the slot before setting the bit in its 256
  positions. In `four/graph.rs` the guard is 62 sites. Isolating the
  low bit with wrapping negation is valid modulo the word size.
* In `three/empty.rs` at most 73 sites fit 128 bits. Even $73^2$
  interval counts fit a signed 16-bit difference sum. At a site at
  most 36 nonunit pitches contribute, with at most $37^2$ intervals
  on a line, so $36\cdot37^2=49284$ fits unsigned 16 bits.
  In `three/marked.rs` the site guard is 63, the actual range ends
  by 57, the number of distinct labels fits a byte and the clipped
  count plus one fits unsigned 16 bits by the strict limit on `gmax`.
* In `five/chart.rs` at most $\lfloor78/4\rfloor=19$ pitches occur.
  A fixed residue line has at most $40^2$ intervals across the pivot.
  Even the sum of 19 such maxima fits unsigned 16 bits. In
  `six/area.rs` the floor is bounded by $79^2=6241$ and the
  interval counts fit signed 16 bits. The maximum pitch index 26
  fits the 32-bit residue mask. In `six/shapes.rs` even
  $\binom{120}{3}\lfloor119^2/4\rfloor$ fits signed 32 bits.
  In `six/root.rs` the displacement range needs at most 479 bits
  including zero, within four 128-bit words.
* In the large-order Rust checks I checked the corner products
  against $150\cdot49\cdot1000$ and $151^2\cdot1500/4$ and
  the pivot scale against $4\cdot375^6<2^{63}$. These estimates
  concern the integer products in those tests. They do not justify
  interpolating the inequalities to the next regime.

I found no failing conversion or precision loss affecting a conclusion.
This is targeted source analysis, not a formal safety proof of every
cast or a check of the generated machine instructions.

## Premises and audit checklist

The external mathematical source is the stated O'Keefe v1 paper and
its verification supplement. I read the relevant arguments against the
two schedules and checked the numerical interfaces in detail above.
The remaining premises include the reduction to the case families,
contact, deletion, charge and coloring arguments of §§2, 4–8, 12,
the analytic inequalities and tail transfers of §§9–11, the pair
and link reductions of §§14 and 19, the support and slack rules
through §16, the moment and degree implications of §§17–18 and
the stock, vacancy and interval bounds of §§20–22. I used these
at their stated hypotheses. I tested particular derivations but
did not independently prove all these results. No native L-claim
or outside literature result is separately consumed here. There is
no batch acceptance order.

1. **Quantifiers and scope.** Covered conditionally. The strict target
   is exclusion at $M$ for every order, with the explicit reductions
   in family size where required. I find no gap at the transitions
   through 12, 13–19, 20–27, 28–36, 37–79, 80–999, 1000–14399
   and the tail starting at 14400. Only the indicated finite
   comparisons are observations of this execution.
2. **Circularity.** No cycle found at this interface. The unconditional
   link argument from 52 and the limited several-pair and unique-pair
   arguments precede the full replacement rule. Only then may one
   use the restricted links. Early occupancy and the local §22
   estimates precede their consumers. The §20 prefix bounds precede
   terminal §17. The double-repetition test precedes the restricted
   support uses. Parallel process order is immaterial.
3. **Model and convention changes.** Conditional. The checks above
   use the appropriate row identifications, scales, reflection,
   strict targets and relaxed bounds. Applicability of those relaxations
   to every real family still requires the mathematical transfers.
4. **Finite and statistical overreach.** No sampling argument needed.
   The record concerns exhaustive finite ranges, enclosures and
   certificates. Duplicate file receipts and overlapping checks are
   not independent confirmations.
5. **Uniformity.** The numerical parameter ranges agree with the uses
   examined. The analytic majorants, their monotonicity and extension
   to arbitrary order remain premises. No limit follows from a
   finite sweep alone.
6. **Extremal conclusions.** The numerical tests supply exclusions
   or upper bounds, with integer rounding as above. They do not
   exhibit an attaining family. Existence of a maximum on the finite
   board and the construction at $B$ are separate from this execution.
7. **Consequences and composition.** I found no missing numerical
   comparison for the specified composition. Pair exclusion precedes
   triple exclusion, and the replacement by an AP triple is available
   only after excluding the smaller minima. The separate mathematical
   reductions listed above are essential.
8. **Computation.** Conditional pass for the programmed predicates.
   I checked domains, arithmetic, witnesses, thresholds, termination
   conditions, worker status handling and failure paths. I found no
   unresolved case accepted merely on exhausting a bound or allowance.
   The transcript test alone admits the omissions described above.
9. **Reproduction.** The supplied fresh run covers the stated procedure
   on operator confirmation. I did not rerun it. The assignment
   requires all supplied code to remain inert. The records cannot
   authenticate that run independently of the operator or establish
   a second reproduction.
10. **Source and verdict fidelity.** I checked the scheduled comparisons
    against the supplied version, including the printed inequalities
    and the diagnostics at the cited orders. The scope excludes later
    versions, other reviews and any conclusion about current standing.

**Focused verdict.** Refutation-failed for the conditional claim that
this run discharged the programmed finite comparisons in the two
schedules. No additional numerical obligation emerged from the
specified composition. The operator premises remain unconfirmed by
the packet itself. Without them the logs establish only what was
reported. Even with them, program execution does not establish the
mathematical completeness of the reductions or the full theorem.
This report does not grade itself.
