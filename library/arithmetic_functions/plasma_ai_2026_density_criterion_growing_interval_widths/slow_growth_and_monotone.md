---
name: arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/slow_growth_and_monotone
title: Slowly growing clustering functions, and no monotone ones
desc: |
  Below every nondecreasing bound tending to infinity there is a positive
  integer-valued clustering function tending to infinity, while no
  nondecreasing positive integer-valued function tending to infinity
  clusters; stated and proved in the separate Lean formalization.
created: 2026-12-02T23:15:00Z
updated: 2026-12-04T00:14:59Z
---

***

## Statement

With hits, admissible widths and clustering as on the
[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/width_classification|criterion's page]]:

1. Let $B:\mathbb N\to\mathbb R$ be nondecreasing with $B(n)\to\infty$. Then
   there is $f:\mathbb N\to\mathbb N$ with $f(n)>0$ for every $n$,
   $f(n)\to\infty$, and $f(n)\le B(n)$ for all large $n$, such that $f$
   clusters.
2. Let $f:\mathbb N\to\mathbb N$ be nondecreasing with $f(n)>0$ for every
   $n>0$ and $f(n)\to\infty$. Then $f$ does not cluster.

So a clustering function can grow as slowly as one likes, and the property is
not decided by how fast $f$ tends to infinity: the running minimum
$\min_{k\ge n}f(k)$ of the function of item 1 is nondecreasing, reaches every
level from the same index on, and by item 2 does not cluster.

**Source.** The separate formalization identified on the
[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/_index|source card]]:
`Solution.lean` exports `Erdos122.exists_clustering_below` and
`Erdos122.monotone_not_clustering`. In `Challenge.lean` "tends to infinity" is
written out: for every $L$ there is $N$ with the value at least $L$ from $N$
on.

**Proof pointer.** `Erdos122/Growth.lean`. For item 1, a block construction
gives many inputs the same shifted value while keeping the shifts in the block
below $B$; for any count bound, infinitely many stages contain a positive
fraction of starts whose windows force the count, which meets the criterion.
For item 2, $n\mapsto n+f(n)$ is strictly increasing, so an integer window of
width $w$ holds at most $w$ hits, and the widths $\lfloor\sqrt{f(u)}\rfloor$
give an integer counterexample. The source's README says that item 2 follows
from the same spacing that Erdős, Sárközy and Pomerance observed in 1985.
Sections 7 and 8 of the project's `blueprint/proof.md` give the prose proofs.

**Read depth.** Claims checked: the two target statements were read clause by
clause in `Challenge.lean` on 2026-12-02 against the Statement above. The proofs
were not read line by line. The
[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/replay_receipt|mechanical receipt]]
records the build, Comparator, the empty-environment kernel replay and the
standard-axiom closure. The
[[arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/statement_fidelity/grade|separate grade]]
passed the statement review on 2026-12-03. Together they support acceptance of
this external result, with no numerical tier.

**Bears on.**

- [[../wiki/problems/arithmetic_functions/E0122/_index|Problem 122]]: under
  the modified Statement, read with real locations and one exceptional set of
  density zero, some functions of arbitrarily slow growth have the property
  and no nondecreasing positive integer-valued one tending to infinity does.
