---
name: problems/ramsey_theory/E0550/claims/evidence/verify/whole_claim_2/report
title: "Independent review of Problem 550"
desc: |
  Review of 22 December 2026. The reviewer reported refutation-failed
  for the combined proof. The grade was VOID.
created: 2026-12-22T05:15:50Z
updated: 2026-12-22T05:15:50Z
---

# Independent review of Problem 550

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6). I was given the
frozen material in a fresh context under a refutation charge. I had no role
in constructing the proof and had not built on it. I received no previous
report, grading, private rationale, other research, or intervening mathematical
communication. I made no outside search. I examined the assignment on
2026-12-22 UTC, starting at 04:51 UTC.

**Subject.** The combined proof frozen 2026-12-22 at 04:50:57 UTC,
using the problem and claim extraction dated 04:36:30 UTC that day.
The native paths supplied are
`wiki/problems/ramsey_theory/E0550/_index.md` (Statement and Formulation)
and `wiki/problems/ramsey_theory/E0550/claims/2026_06_22_li.md` (Claim).
I checked Theorem 1.1 of Li, arXiv:2606.23659v1, p. 2, for fixed part
sizes and all sufficiently large trees, with the entire supplied
`embedding.md` replacing the use of Lemma 3.1 in §3. This is a single
written proof. My independent arguments and witnesses are in this report.
There is no computational claim, code, or rerun.

**Read set.** The only material authorized and read was the extraction in
`subject.md`, the contract in `verification.md`, the replacement in
`embedding.md` (lines 1–220), `li.pdf` (pp. 1–20, §§1–9),
`references.pdf` (bibliography), `efrs.pdf` (pp. 311 and 316),
`furedi.pdf` (p. 2), and `hladky-piguet.pdf` (pp. 5, 12–13, 18–20).
These are the file names within the supplied freeze. I used the copies
as received. I saw no changes to them during review. There was no excluded
exposure. I did not consult the live repository, the website, formal
conjectures, other editions, or the published version of the matching lemma.
The package supplies no repository-relative asset path for the replacement.
A durable filing needs the exact replacement preserved and identified there.
I cannot certify that archival step from the private copies.

## Restatement

For each integer $k\ge2$ and each fixed nondecreasing list of positive
integers $m_1,\ldots,m_k$, set $q=k-1$, $a=m_1$, $b=m_2$,
$F=K_{m_1,\ldots,m_k}$ and $H=K_{a,b}$. There is a threshold depending
only on the list such that for every integer $n$ at or above it and every
$n$-vertex tree $T$, every red–blue coloring of the complete graph on
$N=q(r-1)+a$ vertices has a red $F$ or a blue $T$, where $r=R(T,H)$.
Copies are ordinary subgraphs in finite simple graphs. Swapping colors
and using $\chi(F)=k$ gives exactly the requested upper bound on $R(T,F)$.
There is no bound on the tree degree, no claim uniform in growing part sizes,
and no all-orders assertion.

## Verdict and strongest attack

**refutation-failed** for this combined argument and its application under
the stated convention. The replacement is essential to this verdict.

**refuted-as-stated** for the unrestricted Lemma 3.1 of Li v1 and the
corresponding implication in Lemma 5.13 as printed on the supplied
Hladký–Piguet preprint pages. Here is a witness with a nonempty shrub family
and a nonvacuous degree test.

Take $\ell=2002$ clusters of size $s\ge2000$, no exception,
$\tau=1$, $\varepsilon=1/2000$, $\xi=1/2$, $d=1$. Then
$\tau/s\le\varepsilon\le\xi^2d/400=1/1600$. Put in all edges of the
pair $XY$, every pair of a perfect matching on the other 2000 clusters,
and every pair from $X$ to a chosen 1002 of those clusters. Put in no
other edges. Each cross pair is empty or complete and regular. The
maximum degree is $1003s$, attained in $X$. Use the whole matching union
as $V^X$, take $V^Y$ empty, and use the other empty auxiliary sets in
Li's dictionary.

Take a star with $1003s+1$ leaves, rooted at its center. Put the center
in $W_X$, all but one leaf in $W_Y$, and the remaining leaf alone in
$\mathcal D_X$ as an end shrub. Take $\mathcal D_Y$ empty. This satisfies
the partition, root, parity, attachment, size, end-tree and internal-tree
conditions in Definition 5.2. In particular $k_{\rm HP}=1003s+1$ and
even $1003s$ cut leaves are allowed by $12k_{\rm HP}/\tau$. The only
active margin is satisfied since
$$
\deg(X,V^X)=1002s\ \ge\ 1+\tfrac12(2002s).
$$
All positive portions have size $s$ and the heads are full. Yet there
is no vertex of degree $1003s+1$ anywhere in the host. This defeats even
the conclusion without prescribed images. The error is to allow more
cut vertices than fit in a head and exclude them from the degree tests.

This witness does not have $n/\tau=o(s)$ or the cuts made in the
replacement. To adapt it I tried to concentrate a linear number of leaves
at one cut, exhaust its neighbors on one side of a matched pair, then
force the remaining shrubs toward the other side. The joint root and load
bounds below prevent this. With $O(n/\tau)$ small batches, charging an extra $\tau$ per batch
could cost order $n$. I tested whether the pair could lose this much by
repeatedly using very unbalanced shrubs. The actual estimate charges
$\tau$ only over a whole run between large batches.

## Premises and source fidelity

There is no native claim consumed, no pending dependency, no batch order,
and no standing to infer from a ledger. The proof is unconditional given
the following external literature results in their indicated scopes.
I used the editions identified in the extraction. I inspected their stated
claims and checked the specializations. The external proofs themselves are
outside the supplied pages unless indicated.

- **Erdős, Faudree, Rousseau and Schelp**, *Multipartite graph–sparse graph
  Ramsey numbers*, Combinatorica 5 (1985), pp. 311, 316, corollary after
  Theorem 2. Claims checked. For a fixed graph of chromatic number $m$,
  every $\theta>0$ admits a threshold above which every tree of order $n$
  has $|r(F,T)/n-(m-1)|<\theta$. Page 311 excludes isolates. Both $H$
  and the trees used here satisfy that convention, and $\chi(H)=2$.
  Color symmetry and increasing the threshold by one if necessary give
  $r=n+o(n)$ uniformly. Li's Proposition 2.1 omits the isolate convention.
  For a graph with edges, deleting isolates preserves chromatic number and
  restoring them costs at most their fixed number of extra vertices. For a
  nonempty edgeless graph the Ramsey number is its order for large $n$.
  No extension is needed here.
- **Füredi**, arXiv:1501.03129v1, p. 2, (1) and (2). Claims checked.
  For a fixed forbidden family with minimum chromatic number $p+1$,
  (1) gives $(1-1/p)\binom u2+o(u^2)$ as the extremal size. For
  $\{H\}$ use $p=1$, giving $o(u^2)$. For $a=1$ one can also bound
  each degree by $b-1$. For every edit tolerance $\lambda>0$, (2)
  supplies $\delta>0$ and a size threshold such that a graph avoiding
  the family above that threshold with at least
  $(1-1/p)\binom u2-\delta u^2$ edges differs from a Turán graph by at
  most $\lambda u^2$ edge edits. For $\{F\}$ use $p=q$ and $u=N$.
  The difference between $t_q(N)$ and the binomial main term is $O_q(N)$.
  Thus the near-extremal lower bound suffices for every fixed tolerance.
  The minimum number of internal edges over the finitely many partitions
  is consequently $o(N^2)$. These two statements supply the bounds used
  at Li pp. 3 and 17. I did not check the historical proofs [10] and [13].
- **Hladký and Piguet**, arXiv:0805.4834v5, p. 18, Theorem 5.11 and
  definitions. Claims checked. Given $\varepsilon>0$, minimum cluster
  count $m_0$ and $r_0$ preclasses, all sufficiently large graphs with
  that prepartition admit $m_0\le\ell\le M_0$ equal clusters, each
  contained in a preclass, plus an exception of size $<\varepsilon N$. At most
  $\varepsilon\ell$ partners per cluster are irregular. Here $r_0=1$,
  the graph is blue, and all parameters are fixed before $N$ grows.
  Significance means strictly more than an $\varepsilon$ fraction, with
  density error strictly below $\varepsilon$. The elementary typicality
  bounds below use only this definition. Apart from the Ramsey
  asymptotic, this is the only external theorem required to obtain the
  regular pairs for the replacement.
- **Hladký–Piguet dictionary**, pp. 5, 12–13, 18–20. Definitions and
  lemma statements checked separately from accepting them. The degree
  on p. 5 counts edges from $C$ to $U\setminus C$, divided by $|C|$.
  The cluster weight on p. 18 uses the graph after the prescribed deletions.
  The relevant portions are disjoint from the heads. For $U$ the whole
  host, intracluster edges have already gone. Thus the denominator is
  $s$ throughout. Lemma 5.3 asserts a fine partition for every rooted
  tree of the indicated order with $1\le\tau<k_{\rm HP}$, eventually
  true here with $k_{\rm HP}=n-1$. I checked its statement and read
  its proof on p. 13. I rely on the direct construction below. Definition 5.2 specifies a partition into
  cuts and subtrees, root among cuts, parity, attachments to only the
  appropriate cut class, shrub order at most $\tau$, at most
  $12k_{\rm HP}/\tau$ cuts of each type, no internal $Y$ shrubs, at
  least as much $X$ end-shrub mass as $Y$ mass, and two $X$ contacts
  for each internal $X$ shrub. The direct construction ensures these
  properties with the shrubs actually the remaining components.
- In Lemma 5.13 take host order $N$, tree order $k_{\rm HP}+1=n$,
  the retained reduced graph, $XY$ an edge, $X'=X,Y'=Y$ of size
  $s\ge(1-d/2)s$, and a matching disjoint from both heads.
  The auxiliary cluster family, submatching and $V^Z$ are empty.
  The submatching neighbor restriction is then vacuous. Take
  $\mathcal D_1=\mathcal D_X$ and $\mathcal D_2=\mathcal D_3=\varnothing$.
  The portions are disjoint subsets of the matching union, balanced on
  each edge with positive sizes $>\varepsilon s$ as in (i)–(ii).
  Conditions (iii)–(iv) give the two normalized margins with $\xi N$
  exactly when the corresponding family is nonempty. Conditions (v)–(vii)
  disappear. Thus Li's translation of the displayed hypotheses works
  in this application. The implication under those hypotheses alone
  fails by the star above. The preprint appendix was unavailable, and
  I make no attribution of the defect to a different edition of [9].
- Li v1, §§1–9 and bibliography, and the replacement were examined at
  proof depth throughout the combined deduction. I did not assume Li's
  conclusion, the general matching lemma or any later version. I checked
  the theorem wording on p. 2 against the supplied claim. The historical
  attributions, dates of website text, comments on other editions,
  originality, and the formal-conjectures wording cannot be independently
  established from these pages. None supplies a mathematical inference.

## Reduction to the replacement

Assume $q\ge2$. For fixed $\delta>0$, $N=qn+o(n)$ uniformly and
$\binom N2-t_q(N)=N^2/(2q)-N/2+O_q(1)$.
The blue density assumption (4) gives mean degree at least
$n+2\delta N+o(N)$. Li's choices (7)–(9) therefore give
$n+200\eta N$ as a lower bound and $n+80\eta N<N$. Here
$\eta<\min(\delta/200,(q-1)/(200q),1/(100(e(F)+1)),10^{-4})$,
$d=\xi=\eta$,
$\varepsilon<\min(\eta^3/400,\eta^2/(8q),\eta/100)$,
$2/m_0<\eta$ and $\eta m_0>4q$.

The regularity conclusion gives $s\ge(1-\varepsilon)N/M_0$.
The exception, internal edges, irregular pairs and low-density pairs
cost at most $\varepsilon N^2$, $N^2/(2m_0)$, $\varepsilon N^2$ and
$\eta N^2/2$ edges respectively. Twice their sum divided by $N$ is
less than $100\eta N$. Dividing twice the remaining edges by $\ell s$
can only increase the mean over clusters, giving at least $n+100\eta N$.

I tried to leave many unmatched clusters using a large independent set
of the reduced graph. For $p\ge\eta\ell>4q$ such clusters, the graph
of regular pairs among them has more than $(1-1/q)p^2/2$ edges since
$p^2/(2q)-p/2\ge p^2/(4q)>\varepsilon\ell^2$. To check the clique step,
in a $K_{q+1}$-free graph take a maximum-degree vertex of degree $D$.
Its neighborhood is $K_q$-free. The other $p-D$ vertices account for
at most $(p-D)D$ further edges. Induction from the edgeless case bounds
the total by $pD-qD^2/(2(q-1))\le(1-1/q)p^2/2$. Thus a regular
$(q+1)$-clique exists. Its original blue densities are below $\eta$.
Uniform ordered samples without repetition, independent across clusters,
supply each required class once $s\ge m_k$. Each desired edge has
probability below $\eta$ of being blue. A union bound gives a red $F$,
contrary to the complement hypothesis.

If the fraction above the head threshold $n+80\eta N$ (including equality)
is $\theta$, the cap $N$ gives
$\theta(N-n-80\eta N)\ge20\eta N$. Hence $\theta\ge20\eta$ and two
such heads are adjacent. A maximal matching off them leaves fewer than
$\eta\ell$ unmatched clusters by independence. Removing these and the
heads costs at most $(\eta\ell+2)s<2\eta N$ normalized degree at either
head. The exception is already isolated. Both matching degrees are
at least $n+78\eta N$.

## Three weakest steps independently checked

### 1. Cutting the tree and controlling the loss on every prefix

Choose $\tau=\lfloor\sqrt{s}\rfloor$. Uniformly $s=\Theta(n)$,
$\tau=o(s)$, $n/\tau=o(s)$ and eventually $1\le\tau<n-1$,
$\tau/s\le\varepsilon<\xi^2d/400$. Each postorder mark consumes at
least $\tau+1$ previously uncharged vertices. Unmarked subtrees left
below a mark have size at most $\tau$. Adding the root gives at most
$m=n/(\tau+1)+1$ marks. The union of paths to them has at most $m$
leaves and hence at most $m-1$ vertices with two or more children there.
Add those vertices. Two first lower cuts below a single remaining component
would have a last common ancestor in it branching toward two marked
descendants. This ancestor was cut. Consequently each component has
one upper contact and at most one lower contact.

Color the cuts by tree parity, choosing $X$ by the greater or equal total
one-contact mass. On a path through a two-contact component cut the
inside neighbor of each $Y$ endpoint. These added vertices have type $X$.
If the two neighbors coincide, just one vertex is cut. Side branches
detached from the path meet only the new cut at which they separated.
The middle, if nonempty, still has at most two contacts, both of type
$X$. Old one-contact components are unchanged. This proves the end-mass
comparison and ensures that no two distinct shrubs are adjacent. There
were at most $2m-2$ two-contact components by their distinct lower cuts.
At most $6m$ cuts result, eventually at most $12(n-1)/\tau$ and $o(s)$.
An edge directly between cuts always goes to the other head. This is
stronger information than a mere bound on shrub order.

Now the two shrub totals $x,y$ satisfy $x+y\le n$. Dividing the requested
amounts $x+20\eta N$ and $y+20\eta N$ by the respective matching degrees
when both are active gives a sum at most $(n+40\eta N)/(n+78\eta N)<1$.
The fractions can sum to one and both be at least $20\eta$, since the
degrees are at most $N$. If only one family is active give it everything.
If neither is active the split is irrelevant. The same floor of the
$X$ fraction times $s$ on all clusters, and the remainder for $Y$,
give matched balance and positive portions larger than $\varepsilon s$.

For weights in $[0,1]$ from normalized head degrees and a uniform size-$u$
sample in a cluster, distinct inclusion indicators have covariance
$-u(s-u)/(s^2(s-1))$. Thus variance is at most $s$ per cluster,
also for the complementary sample. Independent clusters give at most
$N$ variance per head. The floor changes either expectation by at most
$N/s=O(1)$. The probability of either deviation exceeding $N^{2/3}$
is at most $2N^{-1/3}$ by the second moment bound. Hence both active
margins are at least $\eta N$. Independently, significance gives the
same conclusion deterministically up to $2\varepsilon N+O(1)$ error
from any such split by comparing with the full densities.

For a head write $c_C,c_D$ for the free counts in its portions,
$h=\min(c_C,c_D)$ and $p=p_C+p_D$ for the sum of the two full retained
densities to the head. At the start $P=\sum p h$ differs from the
normalized degree by at most $\varepsilon N$ by matched balance and
regularity. Deleted pairs contribute zero. With $\beta=\eta/100$,
$\gamma=\eta\beta/8$, I obtain the following explicit bound for every
completed batch prefix of that head, where $B$ is the number of its
large batches in the prefix and $L_{\rm tot}$ the order already placed.
$$
P_{\rm initial}-P\ \le\
L_{\rm tot}+\tfrac{\ell}{2}(5B+1)\tau,\qquad
B\le n/(\gamma s).
$$

For small batches on a fixed pair with one positive side, $p\le1$ and
the decrease of $h$ is at most the number placed. With both sides
positive, let $z=|c_C-c_D|$ and $w$ be the absolute class imbalance of
a shrub. Putting the larger class on the freer side gives $z'=|z-w|$
and $w\le\tau$. Over a run of any length $z$ increases by at most
$\tau$ from its starting value. Since $2h=c_C+c_D-z$, the loss of
$ph$ on that run of order $L$ is at most $p(L+\tau)/2\le L+\tau$.
Skipped pairs and batches for the other head do not change these counts.
A small batch can use even a pair with $h=\beta s$ because its entire
order is below $\gamma s$, as checked below.

For a large batch on a pair with $L\le p(h-\beta s)$ and $p>0$,
write $u_j,v_j$ for the two class sizes of shrub $j$, root in the first.
Initially let $t_j=p_C/p$ be the fraction rooted on $C$. The root
total there is $\sum t_j\le p_C L/p$. The load is
$\sum(t_ju_j+(1-t_j)v_j)\le L/p$, because both densities are at most
one. The reversed estimates apply to $D$. The two quantities on $C$
are linear up to a constant with coefficient rows $1$ and $u_j-v_j$.
Among any three fractional entries there is a nonzero direction in the
kernel. Moving to the first boundary keeps both quantities and their
complements on $D$ fixed and reduces the number of fractional entries.
Rounding the last two or fewer changes root counts by at most two and
loads by at most $2\tau$. An orientation fixed by a zero density never
moves. Thus the decrease of $ph$ is at most $p(L/p+2\tau)\le L+4\tau$.
There are at most $B+1$ small runs and $B$ large charges per pair.
This proves the displayed prefix bound using only the placements so far.

The additive term is $O(\tau)=o(N)$ with fixed $M_0,\gamma$. At the
next batch with $R$ remaining vertices for that head,
$P\ge R+(\eta-\varepsilon)N-o(N)$. Discarding pairs with $h<\beta s$,
discarding at most $\beta\ell$ failed pairs as justified next, and
reserving $\beta s$ per usable pair in the formula lose at most
$\beta N,2\beta N,\beta N$ respectively, since $p\le2$ and there are
at most $\ell/2$ pairs. The budget exceeds $R+\ell\tau$ eventually.
Thus there is a usable pair for a small batch. For a large one, moving
to the next pair when the next whole shrub does not fit leaves less
than $\tau$ unused on each abandoned pair. Exhausting all pairs before
success would contradict the budget. This closes the numerical induction.

### 2. Realizing the assignments with actual vertices

I tested adversarial free subsets, including ones left after earlier
biased choices. In an $\varepsilon$-regular pair of density $p_i>0$,
a fixed current free set of size $c_i\ge\beta s$ has at most
$\varepsilon s$ vertices on the head side with fewer than
$(p_i-\varepsilon)c_i$ neighbors in it. Any larger bad set violates
regularity. Across at most $\ell$ sides the sum of failure counts is
at most $\ell\varepsilon s$. Thus at most $(\varepsilon/\beta)s$
head vertices fail on more than $\beta\ell$ pairs. Also exclude at
most $\varepsilon s$ vertices atypical to the full other head.
The root starts with $s$ candidates. Every other cut has just one
earlier neighbor in ancestor order, supplying at least
$(\eta-\varepsilon)s$ candidates before removing used images. Since
$\varepsilon/\beta+2\varepsilon<\eta$ and only $o(s)$ cuts have
been used, some image works. This estimate holds afresh at each step,
without a union bound over possible histories.

For a large batch on a positive side $i$ the chosen image has at least
$p_i h-\varepsilon s$ free neighbors. The rounded root count plus
$\lceil4\varepsilon s\rceil$ is at most
$p_i(h-\beta s)+3+4\varepsilon s$. The difference is at least
$(\eta\beta-5\varepsilon)s-3>0$ eventually. Reserve the rounded root
count plus $\lceil4\varepsilon s\rceil$ neighbors for roots only. Because total load includes the roots, the remaining
unreserved space even after all nonroots is at least
$\beta s-2\tau-\lceil4\varepsilon s\rceil\ge\beta s/2$ per side.
The zero-density side needs no reservation. Unused reservations are
released, so no extra loss enters the prefix calculation. In a small
batch no reservation is needed. At any point the free neighborhood on
a permitted root side has size at least
$((\eta-\varepsilon)\beta-\gamma)s>2\varepsilon s$ and each side
has at least $(\beta-\gamma)s>\beta s/2$ free vertices.

Complete each shrub before the next. When choosing a vertex exclude
at most $\varepsilon s$ images atypical to the opposite current free
nonroot set. This set is significant because $\beta/2>\varepsilon$.
For a terminal adjacent to a lower cut exclude at most another
$\varepsilon s$ images atypical to the full head. Both endpoint cuts
are of type $X$, so the root and terminal have even distance and are
on the same positive-density side, even if they coincide. A reserved
root has more than $2\varepsilon s$ choices when needed. The small
case was just checked. A nonroot has at least
$(\eta-\varepsilon)\beta s/2-\tau>2\varepsilon s$ candidates from
its parent, because only this shrub intervenes since the parent's
typicality test. The inequalities follow from
$\varepsilon<\eta^3/400$, $\eta<10^{-4}$ and $\tau=o(s)$.

This also proves the promised candidate bound at later cuts, either
from a terminal or from the typicality of a direct parent cut to the
opposite head. The head clusters and matching portions are disjoint.
No edge between different shrubs is owed. Each choice uses a fresh
vertex and each tree edge is covered. This proves the required instance
of Theorem 3.2, uniformly over $T$.

### 3. Rounding and transfer when obstructions move

In Li §§5.1–5.2 the exact system has a finite or countable vertex set,
$q$ event coordinates and nonempty finite edges. For each vertex write
$h$ for any minimizing coordinate, $e=\rho_h$, and $t$ for the number
of event memberships when the coordinates are sampled independently.
By (N1), $\sum_{j\ne h}(1-\rho_j)\le e$. Hence for $j\ne h$,
$\rho_j\ge\max(e,1-e)\ge1/2$. The probability of all memberships
is at least $2^{1-q}e$. For any finite set of labels at most $a-1$
can have all memberships almost surely by (N2) and the union bound.
Taking expectations on finite prefixes gives
$\sum_x e(x)\le2^{q-1}(a-1)$ independently of prefix size.
Countability also gives the simultaneous bound on all labels and
avoidance of each edge in its blocking coordinate by (N3).

The probability of anything other than missing exactly the chosen home
is at most $2e$. Thus the expected number of exceptions is finite,
as follows by increasing finite counts, and the expected tail tends to
zero. This also gives absolute integrability of the sum of
$g_x=\mathbf1_{t\le q-2}-\mathbf1_{t=q}$. By $g_x\le q-1-t$ the
expected sum is nonpositive. If the finite integer sum were always
positive outside a null set its expectation would be at least one.
So with positive probability at most as many vertices miss two or more
coordinates as have all memberships. Delete the former, at most $a-1$.
Give each vertex missing one coordinate that color, and the rest any color.
A set so colored $i$ is present throughout every coordinate other than
$i$ and cannot contain an edge by (N3). Only finitely many assignments
can differ from the chosen homes. There is no independence assumption
between different vertices or blockers.

Suppose finite failures existed for errors tending to zero with fixed
$q,a,r_*$. For bounded orders pass to constant size, hypergraphs and
convergent pattern laws on the finite label set. The minima in the
conditions commute with this limit over finitely many coordinates.
The exact coloring works unchanged in the stabilized hypergraphs.
Otherwise take a subsequence with orders tending to infinity. Sort
by decreasing minimum event probability and choose actual minimizing
homes, breaking ties arbitrarily. For each prefix, the finitely many
incidence probabilities lie in a compact simplex and the homes have
finitely many possibilities. Diagonal extraction gives simultaneous
limits and stabilization on every fixed prefix. Consistency follows
by summing over extensions. Independently of an extension theorem,
subdivide $[0,1)$ successively for each coordinate, giving each binary
prefix a half-open interval of length its limiting probability inside
the preceding interval. Consistency permits the subdivision, including
empty cells. Lebesgue measure and the bits of the unique successive
cells realize all the limiting events. This justifies the only
countable extension needed here.

(N1) and (N2) follow on each fixed finite label set and the stabilized
homes minimize. The preceding summability argument used neither (N3)
nor a coloring. Consequently a divergent label has vanishing minimum
probability along the finite sequence. A positive lower bound on a
subsequence would impose it on every fixed earlier label in the limit,
violating summability. This implication needs the ordering.

I tried moving an entire forbidden edge beyond every fixed prefix.
For a shadow of color $i$, every escaping vertex $y$ has actual home
$i$. For $j\ne i$, (A1) gives
$1-\rho_{j,\nu}(y)\le e_\nu(y)+\varepsilon_\nu$. Pass to a constant
blocking coordinate $j\ne i$ by (A3). The discrepancy between the
intersection on the stable positions and the intersection on the
whole edge is at most the sum of these deficits on at most $r_*$
escaping positions, hence $o(1)$. The stable intersection therefore
has limit zero in coordinate $j$. An empty stable part would have
probability one. This proves nonemptiness and (N3) for every shadow,
even though different shadows may use different subsequences.

There is an important qualification to the intuition in §9. Arbitrary
moving edges need not leave shadows. For example, take $q=2,a=1$,
events full in coordinate 1 and empty in coordinate 2 for every label,
and only the singleton of the last label as an edge of color 1 on
each growing set. The exact conditions hold, but that label has home 2.
The edge disappears and cannot obstruct the proposed tail coloring.
The actual home condition in §5 excludes disappearing obstructions
to transfer when combined with the rank bound.

Use the exact theorem on the countable shadows. Fix a prefix covering
all deletions and deviations from home. Color that prefix by the
limiting rule and the rest by actual finite homes. Infinitely many
failures would give one color and edge size on a subsequence, then
constant or divergent labels in every ordered position by finitely many
extractions. A constant position avoids the deletion set and has that
limiting color even above the prefix, by home stabilization. A divergent
position has the offending actual home. This is precisely a monochromatic
nonempty shadow, impossible. Thus the finite tolerance depends only on
$q,a,r_*$. The argument also covers tied minima, empty edge families,
$|X|<a$ and $a=1$.

## Remaining deductions and application

**Density and cleaning, §§3 and 6.** If $k=2$ the proposed upper bound
is $r+a-1\ge r$. Otherwise failure for fixed parts gives a sequence
$n\to\infty$ of trees and colorings on $N$ vertices avoiding blue $T$
and red $F$. For every fixed $\delta>0$ the contrapositive of the
restricted embedding gives $e(G_r)>t_q(N)-\delta N^2$ eventually.
A strictly increasing choice of uniform thresholds for $\delta=1/j$
gives the claimed uniform little-oh without varying the embedding
parameters inside an application.

Stability gives a partition $V_i$ with $o(N^2)$ red internal edges.
The red crossing count lies between $t_q(N)-o(N^2)$ and
$P_0=\sum_{i<j}|V_i||V_j|\le t_q(N)$. The last inequality follows
by transferring a vertex between parts differing by at least two to
reduce the sum of squares. Since
$2(t_q(N)-P_0)=\sum_i(|V_i|-N/q)^2+O_q(1)$,
every part has size $(1+o(1))n$ and only $o(n^2)$ blue edges cross.
Writing that count as $\beta_n n^2$, remove vertices with more than
$\gamma_n n$ blue neighbors in some other part, where
$\gamma_n=\sqrt{\beta_n}+n^{-1/2}$. At most
$2\beta_n n/\gamma_n=o(n)$ vertices go. In any remaining $U_i$ a
red $H$ extends to $F$ by taking one new class per other reservoir.
At most $|F|\gamma_n n$ vertices are excluded in each by all earlier
choices combined. Internal edges of an individual class do not matter.
This proves $H$-freeness before using the bipartite extremal bound.

The total red internal count in the $U_i$ is $\alpha_n n^2=o(n^2)$
by that bound and fixed $q$. Removing vertices of internal red degree
above $\zeta_n n$ with $\zeta_n=\sqrt{\alpha_n}+n^{-1/2}$ costs at
most $2\alpha_n n/\zeta_n=o(n)$. The resulting $W_i$ retain the
cross-blue bounds and $H$-freeness, have minimum internal blue degree
at least $|W_i|-1-\zeta_n n$, and leave $o(n)$ vertices in $X$.
The positive extra terms in the thresholds also cover zero edge counts.

**Profile, §4 and (32).** A centroid exists by moving into a component
larger than $n/2$ when one exists. After a move the reverse component
has size below $n/2$ and any new oversized component is strictly smaller
than the previous one. The resulting component orders sum to $n-1$ and
are at most $n/2$. For an outside vertex whose blue counts $c_i$ total
at least $(1+\omega)n$, each $c_i\le(1+\omega/4)n$ eventually.
An assignment respecting the counts exists since there are at most $n-1$
components. Minimize the maximum load among the finitely many such
assignments. If some load exceeds $(1-\kappa)n$, for
$0<\kappa<\min(\omega/8,1/8)$ the other bins have fewer than $\kappa n$
components together, yet at least $3\omega n/4$ slots. Moving any
one component to a spare slot there gives new recipient load below
$(\kappa+1/2)n<(1-\kappa)n$ and decreases the unique maximum.
So every assigned forest has order at most $(1-\kappa)n$.

Map the centroid to the outside vertex. Preassign the component roots
to distinct blue neighbors in their reservoirs. For a forest of order
$t$ in a reservoir the minimum blue degree is at least $t-1$ eventually.
When placing a nonroot after its parent at most $t-2$ already used
vertices other than the parent can be forbidden neighbors. This embeds
every assigned forest. Empty forests need nothing. Thus in a failing
coloring the normalized blue sum is at most $1+o(1)$ uniformly. A
fixed excess along any subsequence would give a fixed positive excess
in the unnormalized sum divided by $n$, by the minimum reservoir size.
Complementation gives (A1) on $X$.

**Blockers and capacity, §§7–8.** Take uniform probability on $W_i$
with events the red neighbor sets there. Failure of (A2) with vanishing
error would give $a$-sets in $X$ with common red density bounded below
by one fixed $\delta>0$ in every reservoir along a subsequence. Use
such a set as the first class and take the other classes in successive
reservoirs. At least $\delta|W_i|-|F|o(n)$ choices remain at each
stage, enough for its fixed class size. The forbidden red $F$ results.

A minimal exceptional set making a red $H$ with $W_i$ is nonempty and
every witness uses the entire set. Hence its order is at most $a+b$.
If (A3) failed in the same uniform sense, its red witness in $W_i$
plus that set has at least $\delta |W_j|-|F|o(n)$ common red neighbors
in each other reservoir. This uses the common-neighborhood assumption
for exceptional vertices and the uniform crossing bound for the rest.
The same estimate with all previous reservoir vertices counted extends
the witness by the $k-2=q-1$ remaining classes. This also works when
the witness lies entirely in $X$. Thus (A3) holds. Taking the supremum
of the positive deficit and the two minimum intersection errors, with
empty families contributing zero, gives a common error tending to zero.

Apply the finite result with $r_*=a+b$. The sets $W_i\cup X_i$ after
at most $a-1$ deletions are red $H$-free. Otherwise the exceptional
vertices of a witness contain a minimal forbidden set in $X_i$ by
finite descent. Since a blue $T$ is also absent, each such union has
at most $r-1$ vertices by Ramsey symmetry. They are disjoint and cover
$N-|Z|\ge q(r-1)+1$, exceeding their total capacity by at least one.
This contradiction has exactly the requested constant.

**Formulation consequences.** The $k$ nonempty classes give both a
proper $k$-coloring and a transversal $K_k$. For $n\ge a$ the blue
cliques of orders $n-1$ repeated $q$ times and $a-1$ once exclude a
connected blue $T$. With red crossing edges, a red $F$ would require
all $k$ classes in distinct cliques, impossible in the smallest one.
If $a=1$ there are at most $q$ nonempty cliques. This proves the canonical
lower bound on the stated range. For $2\le n<a$ the lower bound also
follows from $|F|\ge ka>q(n-1)+a$ and an all-red coloring on fewer
than $|F|$ vertices. A literal extension of “every $T$” to $n=1<a$
would fail since $R(K_1,F)=1$. Nothing in the large-tree deduction
requires that extension.

The difference between the upper and lower bounds is
$q(r-n)=q(r-(n-1+a))+q(a-1)$. For $a>1$ the bounds differ since the same canonical construction
for $H$ gives $r\ge n-1+a$. For all parts one, $H$ is an edge and $r=n$. The resulting
equality holds even for all orders. To see the upper bound directly,
induct on $k$ starting at $k=2$. At order $(k-1)(n-1)+1$, minimum blue
degree at least $n-1$ embeds $T$ greedily. Otherwise some vertex has
at least $(k-2)(n-1)+1$ red neighbors. Induction there gives a blue
$T$ or a red clique extendible by that vertex. This checks the stated
Chvátal value independently.

## Checklist verdicts

### Canonical failure modes

1. **Almost all upgraded to all — clear.** Uniform thresholds cover
   every tree. Probability-one statements are simultaneous only over
   countable families. The rounding chooses one outcome in a positive
   probability intersection.
2. **Induction assuming termination — clear.** Postorder is finite,
   the centroid walk strictly shrinks oversized components, orientation
   rounding reduces the fractional count, and allocation cannot exhaust
   its finite list of pairs prematurely. The loss estimate uses completed
   batches only.
3. **Heuristic probability or averaging — clear.** Mean degrees are
   converted to counts using an upper cap. The split has a second moment
   bound. Summable noncanonical probabilities justify the signed
   expectation.
4. **Equivalent target used circularly — clear.** The only Ramsey
   asymptotic is external and bipartite. The exact two-part number enters
   by definition. Summability precedes the shadow blocker check and uses
   only the first two event conditions.
5. **Dropped exceptional sets — clear.** Both the regularity exception
   and all deleted edge types are charged. The two cleanings retain all
   removed vertices in $X$. Only $Z$ is ultimately omitted.
6. **Finite verification overreach — inapplicable.** No finite test
   establishes the theorem. The star is a direct counterexample solely
   to an unrestricted universal lemma.
7. **Relaxation substituted for objects — clear.** Orientation rounding
   controls both counts and loads, and the subsequent greedy embedding
   realizes edges. The finite coloring is obtained by transfer with
   actual homes.

### Named audit patterns

1. **Model-class transport — inapplicable to classification.** There is
   no axiom-system extension. For the analogous implication issue, the
   parameter restrictions and constructive partition are verified
   directly. The unrestricted matching statement fails.
2. **Uniformity from finite instances — clear.** All embedding constants
   are fixed for the list and density tolerance. The prefix bound is
   uniform in the tree. The finite blocker tolerance depends only on
   $q,a,a+b$ here.
3. **Extremal claims in their own units — clear.** The comparison is
   in vertex counts, with the exact floor, deletion limit and final
   one-vertex difference. No general equality is inferred.
4. **Consequence sentences — clear within scope.** The density
   contrapositive, normalized profile, shadow transfer, canonical lower
   bound, excess identity and clique case were checked separately. The
   limits on “every $T$” and the intuition in §9 are recorded above.
5. **Inventory hypotheses — clear.** Bounded cluster count, linear
   cluster size, $o(s)$ cuts, significant free sets, fixed part sizes,
   bounded rank, finite coordinate count and countable labels all enter
   where required.
6. **Composition inherits missing premises — clear for the combined
   proof.** A direct argument discharges the precise matching implication
   needed. The unsupported general version is not used. External
   interfaces and limits are listed above.
7. **Reproducibility notes — inapplicable.** No numerical replay or
   coverage report is asserted.
8. **Verifier quotations — inapplicable.** No earlier verdict was in
   the read set.
9. **Verdict words — clear.** Full forms distinguish the combined proof
   and the failed unrestricted lemma.
10. **Certified brackets — inapplicable.** No numeric enclosures or
    capped computation.
11. **Failing harness inputs — inapplicable.** No harness.
12. **Cached gates — inapplicable.** No gate or cached evidence.

### Problem-specific audit

- **Quantifiers and scope — clear.** Fixed positive sizes, eventual
  order, all trees and both $k=2$ and $q\ge2$ covered. No assertion on
  moving part sizes.
- **Circularity — clear.** No use of the desired Ramsey bound or of a
  conclusion still being constructed.
- **Model and conventions — clear.** Color swap, non-induced copies,
  normalized cluster degree, disjoint portions, parity and actual
  finite embeddings were checked.
- **Finite and statistical overreach — clear.** Sampling within clusters
  uses the covariance sign. Correlated events across vertices require
  no independence. There is no inference from empirical samples.
- **Uniformity — clear.** Fixed regularity parameters precede the
  asymptotics. The three blocker errors are uniform by contradiction
  along arbitrary bad subsequences. The sum of expectations of absolute values is finite
  and the expected absolute tail tends to zero.
- **Extremal conclusions — clear.** The integer capacities and both
  Ramsey excesses agree with the supplied formula on its range.
- **Consequences and composition — clear.** The proof covers the whole
  extracted fixed-size question with the replacement. No missing native
  premise or implicit conditional step was found.
- **Computation — inapplicable.** All bounds and witnesses are analytic
  or exact integer arguments.
- **Reproduction — inapplicable.** There is no computational evidence
  to reproduce. The independent derivations above give the mathematical
  coverage.
- **Source and verdict fidelity — clear for the mathematical subject.**
  The supplied source statements support the exact external uses above.
  The false general lemma is separated from the proof. Bibliographic
  priority, off-package text and other versions are outside this verdict.

## Verdict and grading limits

**refutation-failed** for the frozen combined proof of Theorem 1.1 and
the extracted fixed-part question. I found no unresolved mathematical
step in that proof under the stated literature premises. This gives no
such verdict for Li v1 alone, v2, or an arbitrary fine partition. The
unused unrestricted lemma is **refuted-as-stated** on the supplied text.
This is an independent review only. A distinct grader must assess the
report, independence and durable subject identification.
