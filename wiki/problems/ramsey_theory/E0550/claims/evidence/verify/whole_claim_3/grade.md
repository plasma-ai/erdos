---
name: problems/ramsey_theory/E0550/claims/evidence/verify/whole_claim_3/grade
title: "Grade of the combined proof for Problem 550"
desc: |
  PASS on 22 December 2026 for the refutation-failed verdict on the
  combined proof of the fixed-part inequality. No correction was required.
created: 2026-12-22T05:15:50Z
updated: 2026-12-22T05:15:50Z
---

# Grade of the combined proof for Problem 550

***

**PASS.** I accept the **refutation-failed** verdict in the adjacent
`report.md` (review completed 2026-12-22 at 05:06:18 UTC) for the whole
fixed-part assertion via Li v1 with the supplied replacement in §3.
The separate counterexample in the report is valid for the unrestricted
displayed implication that the replacement bypasses.

## Subject and independence

Graded 2026-12-22 05:09:24 UTC.

I am the independent grader (GPT-6). I had a fresh context, distinct
from the author and the independent reviewer (GPT-6), with no role in
developing the proof or the report. I read only the frozen extraction,
its verification contract, the reviewed argument, the supplied source
pages and the report. The reviewer records the refutation charge,
separation from authorship, allowed and actual reading, unaltered subject
and absence of excluded exposure. The extraction contains the disputed
argument itself and its intended application. I found no excluded
advocacy, previous verdict or evidence of contamination.

I checked the Statement and Formulation of
`wiki/problems/ramsey_theory/E0550/_index.md` and the Claim of
`wiki/problems/ramsey_theory/E0550/claims/2026_06_22_li.md` as frozen
on 2026-12-22 at 04:36:30 UTC. The combined proof frozen at 05:01:09 UTC
that day consists of Li, arXiv:2606.23659v1, §§1–9 and references, with
`wiki/problems/ramsey_theory/E0550/claims/evidence/assets/whole_claim/embedding.md`
at its designated path replacing the use of Lemma 3.1. I use the
supplied edition and freeze identifications. Filing of that exact
snapshot and the report in the repository is outside this examination.

The restatement preserves ordinary subgraph copies, color symmetry,
every fixed ordered tuple of positive part sizes with $k\ge2$, and one
eventual order threshold for all trees for each tuple. A transversal
and the part coloring give $\chi(F)=k$. The report covers all ten
problem-specific checks, seven canonical failure modes and twelve named
patterns, with explicit grounds for inapplicability. It gives three
independent derivations, concrete attacks and their outcomes, the source
interfaces and a scoped verdict. There is no numerical or executable
evidence to reproduce. I found no native claim, pending dependency, batch
ordering or unstated conditional premise in the proof or consequences.

## Independent checks

**Sources.** I checked the stated inputs at statement level. The
Erdős–Faudree–Rousseau–Schelp corollary (Combinatorica 5, 1985,
pp. 311, 316) is uniform in the tree and applies with the fixed
isolate-free $H=K_{a,b}$ of chromatic number two, $a=m_1,b=m_2$.
Thus $r=R(T,H)=n+o(n)$ uniformly. Füredi arXiv:1501.03129v1, p. 2,
(1) gives the bipartite edge bound with $p=1$. In (2) take the
forbidden family $\{F\}$ and $p=q=k-1$. The $O_q(N)$ difference in
reference counts is absorbed by the quadratic tolerance. Each red edge
internal to the resulting partition requires deletion. Hladký–Piguet
arXiv:0805.4834v5, p. 18, Theorem 5.11 with a single initial class
gives exactly the exceptional set, equal sizes, bounded cluster count
and per-cluster irregularity used here.

**Scope of the failure.** In the latter preprint, pp. 5, 12–13 and
18–20, the cut degree agrees on disjoint sets and after internal edges
are deleted for the whole-host count. With tree parameter $|T|-1$,
full heads, $D_1=D_X$ and the auxiliary matching, clusters, third
portion and other two families empty, the balances and positive sizes
in (i)–(ii) and both conditional degrees in (iii)–(iv) match Li's
translation. Conditions (v)–(vii) impose nothing. In the report's
star example even counting a cluster itself as irregular costs just
one of two allowed partners. All 2002 vertices can be cuts under
Definition 5.2, and $1/2000\le1/1000\le1/400$. There is no degree
requirement for an empty shrub family. Maximum degree 2000 forbids
the required 2001 leaves. This establishes **refuted-as-stated** for
Li's general Lemma 3.1 and the standalone preprint implication read
literally. It does not address additional hypotheses in other texts.

**Restricted replacement.** For fixed $\delta$ and $q\ge2$, the
average-degree surplus from (4) is $2\delta N+o(N)$ above $n$.
The deletion cost is at most $(4\varepsilon+1/m_0+\eta)N$.
Dividing twice the retained edge count by $\ell s$ gives the claimed
cluster mean. In an independent set of $p\ge\eta\ell$ clusters the
regular-pair count exceeds the clique-free bound by at least
$p^2/(4q)-\varepsilon\ell^2>0$. The resulting clique uses original
blue densities below $\eta$, so the sum of bad-edge probabilities is
below one. Thus the high-degree fraction of at least $20\eta$ gives
adjacent heads, and the unmatched clusters and heads cost less than
$2\eta N$ in degree. Both matching degrees exceed or equal $n+78\eta N$.

The bound on $\ell$ gives $s=\Theta(n)$, so both
$\tau=\lfloor\sqrt{s}\rfloor$ and $n/\tau$ are $o(s)$. Disjoint postorder charges bound
the marks by $m=n/(\tau+1)+1$. Adding branching vertices in the joining
subtree leaves at most one lower attachment per component. Each
two-cut component uses a distinct lower cut. Adding up to two path
neighbors there costs at most $4m-4$ further cuts. They are all of
type $X$, so new one-cut shrubs only increase the larger end-tree
total. All two-cut shrubs have both ends at $X$ cuts. The total
$6m$ bound precludes the star obstruction. The split follows these
cuts. The two required fractions sum to less than one when both
families are active, and the endpoint choices cover the other cases.
Rounding costs at most $N/s$, and regularity costs at most
$\varepsilon N$ in normalized degree for any such split.

I checked the embedding induction against adversarial free sets. At a
cut, summing bad incidences over at most $\ell$ sides excludes at most
$(\varepsilon/\beta)s$ images for excessive failures. Together with
$\varepsilon s$ for the opposite head and all earlier cuts this is less
than $(\eta-\varepsilon)s$. For $J$ pairs and at most $B$ large batches,
the prefix error in the loss of $\sum ph$ is bounded by
$J(5B+1)\tau$. Indeed on a two-positive-side pair the absolute free
count difference after a small shrub is the absolute difference of
the old imbalance and the shrub imbalance. Thus it grows by at most
$\tau$ over a whole stretch. A single positive side has $p\le1$.
For a large batch the two conserved quantities have columns
$(1,u-v)$, so at most two fractional choices need final rounding.
A zero weight for a forbidden side stays zero. The loads are at most
$L/p+2\tau$, giving loss at most $L+4\tau$. Both $J$ and $B$ are
bounded independently of the tree. The resulting slack
$(\eta-\varepsilon-4\beta)N-J(5B+1)\tau$ covers every skipped budget
remainder, whose total is at most $\ell\tau$.

The separate root bound $p_i(h-\beta s)+2$ leaves at least
$(\eta\beta-5\varepsilon)s-3$ slack after reserving the extra choices.
Unreserved free sets stay at least $\beta s/2$ on each side. A small
batch consumes less than $\gamma s$ even if concentrated on one side.
The nonroot candidate bound $(\eta-\varepsilon)\beta s/2-\tau$
exceeds $2\varepsilon s$. This permits both typicality tests even at
a terminal, which lies on the root side by parity and has a retained
pair to its head. A singleton shrub passes the same two tests. Only
one incoming edge must be honored at each later cut, and direct edges
have the opposite-head guarantee. This proves the embedding for the
constructed partition, uniformly in $T$, and hence Corollary 3.3.

**Remaining deductions.** Near-extremal red crossing counts force the
sum of squared part deviations to be $o(N^2)$. Both cleanings remove
$o(n)$ vertices by incidence counting. A red $H$ would extend through
the other parts since each previously chosen reservoir vertex excludes
$o(n)$ choices there. For the profile, outside an overloaded bin the
count capacity is at least $3\omega n/4$ with fewer than $\kappa n$
branches. Moving one branch of size at most $n/2$ strictly improves the
maximum. The resulting forest loads fit by minimum degree even with all
roots preassigned. This gives the uniform deficit bound.

In §5 the sum of intersection products is at most $a-1$. Away from a
minimizing coordinate the sum of deficits is at most its measure, so
these minima are summable. The expected absolute tail of the signed
count is bounded by twice the tail sum. This justifies passing to the
expectation and deleting the vertices missing at least two coordinates.
Countability permits simultaneous avoidance of all null blockers.
The finite-law limits preserve the fixed cylinders and minimizing homes.
A diverging label with impurity bounded below would force the same
lower bound on every fixed label. Fixed rank therefore makes the total
miss probability of escaping positions in the blocking coordinate
vanish whenever their actual homes equal the offending color. The empty
intersection would have probability one there, so the shadow is
nonempty. A failed transfer past the fixed cutoff would yield a
forbidden monochromatic shadow. The
report correctly limits this reasoning to relevant edges in §9.

The two intersection tests follow by greedy extension in fresh parts,
including a witness lying entirely outside the reservoirs. Minimality
bounds the rank by $a+b$. After deleting at most $a-1$ vertices, each
of the $q$ disjoint enlarged parts avoids red $H$ and blue $T$, hence
has at most $r-1$ vertices. They must cover at least $q(r-1)+1$,
a contradiction. For $k=2$ the asserted bound is immediate. I also
checked the lower coloring for $n\ge a$, the two excess baselines and
the all-ones case. The lower coloring has no all-orders implication
for $n<a$.

The grade covers the combined written proof only. It gives no verdict
on an unmodified proof of Theorem 1.1 in v1, a later edition, journal
Lemma 5.13, the underlying proofs of the external inputs, growing part
sizes, or a formalization.
