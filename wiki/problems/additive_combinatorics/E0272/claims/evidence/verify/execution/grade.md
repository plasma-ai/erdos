---
name: problems/additive_combinatorics/E0272/claims/evidence/verify/execution/grade
title: "Problem 272 · Grade of the execution review"
desc: |
  The grader checks the conditional finding and the individual bounds.
created: 2026-12-22T08:49:14Z
updated: 2026-12-22T08:49:14Z
---

# Problem 272 · Grade of the execution review

***

**PASS** for the focused report's conditional finding. I found no missing
programmed comparison or instance where the numerical conclusion used
in the two schedules is stronger than the checked bound together with
the stated mathematical premises. This grade does not establish those
premises or authenticate the run.

## Subject and independence

Independent mathematical grader, GPT-6, 22 December 2026 UTC. I graded
`verify/execution/report.md`, the supplied completed text of 08:35:50 UTC,
with paths relative to
`wiki/problems/additive_combinatorics/E0272/claims/evidence/`.
I used the execution scope and assignment, the frozen subject and execution
packet including `verification.md`, and `assets/whole_claim/computations.md`
and `assets/whole_claim/composition.md`. The statement excerpts, schedules
and execution packet are respectively the 04:56:43, 07:24:41 and 08:16:04
UTC subjects of 22 December 2026 identified in the report. The source is
O'Keefe v1, 14 December 2026, Zenodo 25211062, Theorem 1.1 and the
corresponding `Erdos272-verification-v1.zip`. No native L-claim is used.

I had a fresh isolated assignment, distinct from authorship, preparation
of the run and the execution review. I saw no earlier assessment other
than the report being graded and had no outside mathematical input.
I left the supplied files unchanged, treated the programs and records as
text or data, and did no build, network lookup or replay. I read the
report, both schedules and all three streams, checked source paths and
selected derivations against the paper, including rendered pp. 79–81,
84–85 and 124. My independent arithmetic is given below.

The reviewer's disclosure and supplied assignment satisfy the focused
independence requirement. The two schedules identify the demands on the
run. The explicit prompts about pp. 81 and 85 identify comparisons to
challenge and supply no prior judgment. I found no material exposure.
The report gives a refutation attempt, conditional findings and explicit
limits for all thirteen stages and their shared machinery.

## What I checked

The convention is distinct subsets of $n$ sites. A singleton or pair
is a permissible nonempty arithmetic progression. Write
$B=1+\binom n2+\lfloor(n-1)/4\rfloor$, $M=B+1$ and
$D=\binom n3-\lfloor(n-1)^2/4\rfloor$. The execution question is about
excluding $M$ or the indicated reduced size, including calls from
other stages.

**Receipts.** I matched the inventory to driver line 2 and the 246
reading-copy files to the corresponding inventory entries after allowing
for the text suffixes. The other 56 entries are under `article/`. The
streams have 49, 49752 and 722 bytes. The observed zero statuses, 13
start and completion pairs, terminals and timings agree. The 26331.9
stage seconds fit the four concurrent slots, including the sequential
large and three stages at 6949.3 seconds within 7576.5 seconds. I get
$45+14+26+7=92$ compressed inputs and 93 receipts because the worked
L13 chart recurs. I checked `inventory.py`, the full-driver selection,
result collection, child completion and the transcript test. Single
stream decoding and a successful structural check do not prove a
price inequality. The transcript test would still succeed if the degree
line were dropped. The actual line is present and the stage compares
the worker's entire expected result. The same distinction matters for
the short prefixes. I did not independently decode the certificates.

**Prices on pp. 79–81.** I checked the deductions from driver lines
32–38 against `five/tariffs.py` and the printed prices. The positive
truncated rational gains imply strict upper endpoints 1481, 1611,
1739 for kind 4, and 1561, 1765 for kind 5. At 26 both are essential.
At 27 the argument here omits quartets. With $d=n-2$, the per-weight
discounts in sixteenths are $48,48-u,48-v(t-1)_+/2$ for quartet,
core and other crooked quintuple. Against slopes $21,3d+3,12+8t$
respectively I obtain zero core slack, worst quartet slacks $62,17,0$
where applicable and least remaining slacks $0,0,1,0$ after multiplying
by the respective common denominators $50,56,18,17$.

I substituted (17.3) with $K=25d/2$, $L=5d-10$, $R=16LK$ and
$k=d$ except $k=0$ at 27. My coefficients of $Re$ in descending
powers of $h$ are
$$
R-4K^2,\quad 320Kd-16L(25d^2-250d-625),\quad
-Rd(d-10)-6400d^2-16L(25[n(n+4)d+9k]+100dk).
$$
For $(\lambda,\mu)=(a/b,c/b)$ I checked both convex quadratics.
$R(e-(3d+3)h)$ changes from negative to positive at consecutive
integers ending at $296,310,324,337$ respectively, so all later
integers are excluded. From $9d+1$ through the preceding integer,
$R(16bZ-ch+ae)$ has minima $133314100,376031100,78559200,131700000$
at $269,290,261,336$ for $Z=579,604,578,841$. These can be checked
by substitution at each minimizer and its in-range neighbors. The
last minimizer is an endpoint.

On the low branch at 26, $15q+3(h-q+g)$ leaves $12q+3g$ above
$3h$, with $3h\le27d$. Using the separate kind-5 result here gives
the correct strict bound. With no quartets the worst endpoints are
3967, 4388, 4761, 5362, each below $15B$. At 26 with a common pair,
the high endpoint $2444+1739+578+9(24)+3(6)=4995=15M$ works only
with strict separation. At the reduced size I get 4183, 4532, 4905
against 4185, 4560, 4935 and, under the two-pair bound, 4250, 4687,
5046 against 4560, 4935, 5325. This checks the stronger §18 uses.

**Degree test.** I counted the lists independently. Subtract one
from each degree. The five weakly ordered parts lie in $[0,66]$
with sum 77–264. Reflection sends sums above 264 to sums at most 65.
Let $F(j)$ be the coefficient of $x^j$ in
$1/((1-x)\prod_{i=1}^5(1-x^i))$, the cumulative count without
the upper cap by successive differences. I get $F(76)=288507$ and
$F(65)=142704$. For the first count only, a largest part at least
67 must be removed. After subtracting 67 it is free up to the
remaining sum 9, with the other four parts ordered. This gives
$[x^9](1-x)^{-2}\prod_{i=1}^4(1-x^i)^{-1}=233$.
Thus $\binom{71}5-288507+233-142704=12588931$.

I compared `five/degree.rs` with the ordered assignments on p. 84,
the seven printed entries on p. 85 and driver line 73. The upper
bracket for $t$ goes in $(w-17tS)_+^2$, the lower in the positive
linear and $(stS-w)_+^2$ terms. Changing $s$ from 1 to 5 subtracts
the base term at the same lower endpoint. Nonnegative divisions round
down and the signed final division uses floor. The integer scale
and $S\le269$, $w\le67^2$ leave ample signed 64-bit range.
In worker order the entries are $62240,-33007,-252223,-327744,
-216943,-151931,-229616$. I recover
$$
88(62240)-17(33007)-\max(8(314463+279183),3(314463)+14(214171))
=4916001-4749168=166833.
$$
The count alone cannot check the seven minima.

## Joins and exceptions

* I checked the small-order graph thresholds, the gap-36 exception
  and the shared coloring rules. At $u=18$ room one survives. The
  zero coefficient comes from the strict multiple or prime-2 choice.
  In mixed graphs a genuine lower bound can be subtracted only from
  a mixed count. An inconclusive unrestricted pass requires all six
  phases where specified.
* In the height bridge I count $137+6+6+66+4=219$ fine solves.
  Equal cutoffs use the stronger $B-(n-1)$ test. The extra four
  $B-4$ tests start at 8, 9, 9, 9. The middle bins charge the
  increase of contact cost and use the smaller target through 675.
  I checked the switch at 676 and the separate nonmonotone star
  schedule through 239. Pair and link tests use the limited
  hypotheses before the general replacement rule. In the report's
  `pairs/long.py` discussion the two diagnostics mean excess and
  order pairs $(-1,61),(-79,81)$, as on driver line 471.
* At 19, Q and W peak at 1210 and 2234 against 1211 and 2235.
  At 20–23 the first quartet floors after four deletions are
  43, 36, 27, 16. Level five raises the last to
  $\lceil(181-40)/6\rceil=24$. At 23 levels one and three lose
  56, leaving 184 and 506. The double-support dependencies start
  empty. The 27-site two-label allowance loses $8(27-n)$ only
  after fixing the actual repeated sites. The 26 extensions split
  into two at $M$ and 24 at $M-4$. In the deferred DF and TF tests
  one common triple must work for all actual genuine rows, with
  at least 5 and 15 labels respectively.
* I checked the separate support coverage before maximality,
  the ten imported gains at 28–37 and the change from price 14
  to 15. The least fourth and triple prefix margins are 6 and 1.
  At 37 the reserve $15(677)-7446-2151=558$ closes a sole triple
  with 557. The second slot supplies no several-triple bound.
  That case needs the separate retained-six test with original
  witnesses. On p. 124 the repeated-site count is
  $n-2+\binom b2\le n-1$ for $b\le2$. At 38 the reserve is 99.
  The restricted 49-site gain 5213 needs all six debits totaling
  292, leaving minimum margin 27. The exceptional $(5,7,7)$
  passes from the sixth to the fifth stage. The fourth-stage
  schedule totals $1020+1435+728+19+19=3221$.
* The position and padded triple sweeps meet at 105/106. The
  large trees cover 323 intervals on 80–999. I get
  $357168-(77970+9248+54244+11654)=204052$ direct tests, 153116
  conditional tests and 175 pivot leaves. I checked the reset at
  order splits, the $w-1$ contrary charge and addition of only the
  ordinary ceiling at a pivot. The short calculation from 1000
  takes only the first local cap with the retained ordinary floor.
  Its 167 bands end at 14399. The next calculation covers
  $162\cdot257=41634$ boxes including the last column.

## Limits of the grade

Separate operator confirmation is needed for the authentic extraction,
the files actually loaded, fresh compilation, enabled assertions,
correct platform arithmetic and libraries, complete worker I/O and the
controller's exits and capture. Child output is partly consumed or
merged and reprinted. The probe and transcript cannot supply this
confirmation. Without it the result concerns reported data alone.

The remaining mathematical check is that every actual family enters
the models and survives every applicable relaxation until a valid
exclusion. This includes unprinted pruning, cache and witness
invariants, charge and graph inequalities, the structural restrictions
on the degree lists, intermediate cuts for the smaller quadratic root,
and the analytic extensions of the finite grids. I found no additional
numerical gap in the stated composition. This grade does not supply an
independent rerun, a proof of all such transfers or a whole-theorem
judgment. The proposed evidence paths still require a separate check
for durable filing.
