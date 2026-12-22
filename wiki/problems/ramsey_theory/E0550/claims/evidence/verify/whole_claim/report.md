---
name: problems/ramsey_theory/E0550/claims/evidence/verify/whole_claim/report
title: "Adversarial review of the written proof for Problem 550"
desc: |
  Review of 22 December 2026. The verdict for Li v1 alone was proof
  defective; statement unresolved. Lemma 3.1 was refuted-as-stated.
created: 2026-12-22T05:15:50Z
updated: 2026-12-22T05:15:50Z
---

# Adversarial review of the written proof for Problem 550

***

## Subject and independence

I reviewed this as an independent, non-author mathematical reviewer (GPT-6).
The freeze was 2026-12-22 04:36:30 UTC. I examined the following frozen
excerpts on 2026-12-22 from 04:38 to 04:45 UTC.

- The Statement and Formulation of
  `wiki/problems/ramsey_theory/E0550/_index.md`.
- The Claim of
  `wiki/problems/ramsey_theory/E0550/claims/2026_06_22_li.md`.
- Theorem 1.1 and its proof in Li, *A resolution of Erdős Problem 550 on
  tree versus complete multipartite Ramsey numbers*, arXiv:2606.23659v1,
  pp. 1–20, §§1–9, with the separate references extract.

The assignment allowed only the supplied packet. I read the two excerpts
and assignment in `subject.md`, the contract in `verification.md`, the
supplied `li.pdf` and `references.pdf`, and all supplied pages of the three
external extracts listed below. I treated the packet as frozen and made no
changes to its inputs. Dates, editions and relation to repository paths are
as supplied. I did not inspect a checkout or independently authenticate
the extraction. No other mathematical context, author discussions, prior
reports, standing information, search results or excluded communications
entered this fresh review. I did not help construct the subject. The
mathematical checks and witness are here in this report. No computation,
code or rerun is needed.

## Restatement and scope

For **each fixed** tuple of positive integers $m_1\le\cdots\le m_k$
with $k\ge2$, there is a single threshold such that for **every**
$n$ at least that threshold and **every** tree $T$ of order $n$,
the following holds. Set
$a=m_1,\ b=m_2,\ q=k-1,\ H=K_{a,b},\ F=K_{m_1,\ldots,m_k}$
and $r=R(T,H)$. Every red-blue coloring of $K_{q(r-1)+a}$
has a red $F$ or a blue $T$. Graphs are finite and simple.
Subgraph copies are injective and need preserve only edges. Color
interchange gives the claimed order of Ramsey arguments. Since one
vertex per part gives a clique and the parts properly color $F$,
$\chi(F)=k$. This is the full fixed-parts reading of the supplied
question. There is no uniformity in growing parts, or restriction on
the degree of $T$.

The quoted theorem agrees mathematically with v1 p. 2. The arXiv stamp
says 22 June 2026 and the manuscript dateline says June 23. I did not
check the website, formal-conjectures wording, priority, historical
claims, or any later edition. Those are outside this mathematical review.

## Strongest attack and its scope

**Li Lemma 3.1 as printed is refuted-as-stated.** The same example
breaks the displayed Hladký–Piguet Lemma 5.13 in the supplied preprint
under its listed hypotheses. This is a defect even with **both** degree
conditions active.

Take $s\ge40000$ even, $40000$ clusters of size $s$, no exceptional
vertices, $M=40000s$, $\tau=1$, $d=1,\ \xi=1/10$ and
$\varepsilon=1/40000$. Then
$\tau/s\le\varepsilon=\xi^2d/400$.
Make the first 10000 clusters one side and the next 10000 clusters
the other side of a complete bipartite graph. Isolate all remaining
vertices. All distinct cluster pairs are perfectly regular of density
zero or one. Even counting the cluster itself as irregular costs only
one partner. Choose $X,Y$ on opposite sides, match the remaining
9999 pairs across the two sides and give each of $V^X,V^Y$ half
of every matched cluster, disjointly. These are significant equal
portions since $s/2>\varepsilon s$. Each head has normalized degree
$9999s/2$ to its own portion.

Take the path on $20000s+2$ vertices, rooted at vertex two. Use all
interior vertices as cuts, alternating between $W_X,W_Y$, starting
at $W_X$. Use its two endpoint singletons as the two end shrubs,
one in each family. This partitions the tree, has the required parity,
adjacencies and root, no internal shrubs, end totals $1=1$, and
$10000s$ cuts per side, within $12(20000s+1)/\tau$. Thus it satisfies
the fine partition conditions, including the size bound. Both required
degrees are at least $1+\xi M=1+4000s$. Take the full heads, the
first shrub family as $\mathcal D_1$, and the extra matching, extra
clusters and other two subfamilies empty as in Li's dictionary.

No connected component has more than $20000s$ vertices. Even the
weaker conclusion that the path embeds anywhere in the host fails.
The margins pay for shrubs while the hypotheses put no adequate bound
on cuts relative to head capacity. The path can have more cuts than
both heads combined. The example persists for arbitrarily large hosts.

**The example does not disprove Theorems 1.1 or 3.2.** The complement
contains every fixed $F$ for large $s$, using the isolated vertices.
At the actual use on pp. 7–8, $\tau=\lfloor\sqrt{s}\rfloor$,
there are boundedly many clusters, and the number of cuts is $o(s)$.
A match to the printed hypotheses alone cannot establish the needed
implication once the lemma fails. Below I give a separate derivation
for exactly this regime. It identifies what the written reliance on
the broad lemma leaves to prove.

## Premises and reading limits

There are no consumed local claim rows, pending dependencies, batch
order or conditional hypotheses in the subject. This follows from the
statement and the chain of proof, including the excess comparison.
All literature readings below are of supplied extracts. I did not
read the other originals listed in the bibliography, including [4],
[5] and [14]. The lower bound and clique case are checked directly
below. For regularity I use the supplied statement of Theorem 5.11.
There is no implied coverage of unprovided versions or proofs.

- **Erdős–Faudree–Rousseau–Schelp**, *Multipartite graph–sparse graph
  Ramsey numbers*, Combinatorica 5 (1985), 311–318, Li [6], supplied
  `efrs.pdf` pp. 311, 316. **Claims checked**. Page 311 specifies
  no isolates, first graph red, second blue. The p. 316 corollary gives
  $|r(Q,T)/n-(\chi(Q)-1)|<\theta$ for fixed $Q$, each $\theta>0$,
  all trees of order $n>N(\theta)$. Here $H$ is fixed, has no
  isolates and has chromatic number two, and $T$ has no isolates for
  $n\ge2$. Color exchange, multiplication by $n$ and increasing the
  threshold yield precisely $r=n+o(n)$ uniformly. Li Proposition 2.1
  says arbitrary fixed graphs. The source convention does not directly
  cover that wording. For a nonempty graph with edges one can drop and
  then restore isolates once $n$ exceeds its order, using ordinary
  copies and $R(T,Q_{\rm core})\ge n$. For a positive number of
  isolated vertices alone the Ramsey number is bounded by their count.
  No such extension or null graph convention is needed here.
- **Füredi**, arXiv:1501.03129v1, `furedi.pdf` p. 2, (1) and (2).
  **Claims checked**. For a forbidden family with least chromatic
  number $p+1$, (1) gives $(1-1/p)\binom N2+o(N^2)$ extremal
  edges. Use $\{H\},p=1$. For every tolerance, (2) gives a fixed
  $\delta>0$ and threshold above which a forbidden-family-free graph
  with at least $(1-1/p)\binom N2-\delta N^2$ edges has edit
  distance at most the tolerance times $N^2$ to a balanced complete
  $p$-partite graph. Use $\{F\},p=q$. Replacing the leading term
  by $t_q(N)$ changes it by $O(N)$. Internal red edges are among
  those edits, so the minimum possible internal count is $o(N^2)$.
  These statements suffice for Li's two uses on p. 3. I did not read
  the originals [10], [13]. In fact $e_r(U_i)=o(n^2)$ also follows
  by containment in the original parts with few internal red edges.
- **Hladký–Piguet**, arXiv:0805.4834v5, `hladky-piguet.pdf` pp. 5,
  12–13, 18–20. I checked the statements and conventions in this
  preprint. I did not compare the journal version cited in [9].
  Page 5 defines average degree from $C$ into $U$ with
  $U\setminus C$ as target. On p. 18 the weight is the degree in
  the graph after deletions. The sets are disjoint in the application
  of Lemma 5.13, and internal cluster edges have been deleted even in
  the total degree calculation. Thus the denominator is $s$.
- **Theorem 5.11**, p. 18, **claim checked**, used externally. For
  every $\varepsilon>0$, minimum number $m_0$ of clusters and
  number of preclasses, all sufficiently large hosts have a refining
  regular partition with between $m_0$ and a fixed $M_0$ clusters,
  equal sizes, exceptional size $<\varepsilon N$ and at most
  $\varepsilon\ell$ irregular partners per cluster. One preclass
  suffices. All nonexceptional clusters refine it. The graph at
  density $d$ keeps just regular intercluster pairs of density at
  least $d$.
- **Definition 5.2 and Lemma 5.3**, pp. 12–13, **claim checked**.
  I read the cutting argument but do not certify its proof. For a
  rooted tree with $k_{\rm HP}+1$ vertices the lemma requires
  $1\le\tau<k_{\rm HP}$, met eventually for $k_{\rm HP}=n-1$.
  The unrestricted last sentence of Li p. 4 must be read with that
  condition. The terms for internal and end trees are used but not
  separately defined in these extracts. The independent construction
  below uses connected components after removing cuts and states
  exactly what is needed about them.
- **Lemma 5.13**, pp. 19–20, **displayed claim checked and disputed**.
  The appendix proof is unavailable here. The host order is $M=N$,
  the tree has $k_{\rm HP}+1=n$ vertices, the two full heads have
  sizes $s\ge(1-d/2)s$, and the matching avoids them. The union of
  its clusters contains the three disjoint portions, the third empty.
  Conditions (i) and (ii) require balance for each matched edge and
  every portion either zero or strictly above $\varepsilon s$.
  Conditions (iii) and (iv) require the normalized degrees at $Y$
  and $X$ to exceed or equal the corresponding shrub orders plus
  $\xi M$ for nonempty families. The submatching is empty, so
  removes nothing and satisfies the neighbor restriction. Taking
  $\mathcal D_1=\mathcal D_X$, $\mathcal D_2=\mathcal D_3=\varnothing$
  makes (v)–(vii) inactive, including the balance parameter there.
  The extra cluster set is empty. Empty parts are consistent with
  the conditional clauses and the allowed zero sizes. The conclusion
  would place the cuts in their heads and the shrubs in their portions.
  Li translates the displayed specialization accurately. The displayed
  statement itself fails. No additional size hypothesis was
  supplied that could warrant reliance on that broad formulation.

## Weakest steps and independent checks

### 1. From density to a valid tree embedding (§3)

First check the reduction before the disputed step. For fixed $\delta>0$
choose $\eta,\varepsilon,m_0$ in the order and ranges of (7)–(9).
In particular $d=\xi=\eta<10^{-4}$,
$\varepsilon<\min(\eta^3/400,\eta^2/(8q),\eta/100)$,
$2/m_0<\eta,\ \eta m_0>4q$. With $N=q(r-1)+a=qn+o(n)$,
(4) gives average degree at least $N/q-1+2\delta N+O_q(1/N)$.
The choice $\eta<\delta/200$ absorbs the uniform $o(N)$, and
$80\eta<(q-1)/q$. Thus (10) holds. Regularity with fixed parameters
gives $s\ge(1-\varepsilon)N/M_0$, hence $s$ grows linearly with
$N$. Exceptional vertices, intracluster edges, irregular pairs and
low-density regular pairs cost at most
$(4\varepsilon+1/m_0+d)N<100\eta N$ in average degree.
The mean cluster degree divides twice the retained edges by
$\ell s\le N$, so is at least $n+100\eta N$.

An independent set of $p\ge\eta\ell>4q$ clusters has at most
$\varepsilon\ell^2$ irregular pairs. The number of regular pairs
there exceeds $(1-1/q)p^2/2$, since
$p^2/(2q)-p/2\ge p^2/(4q)>\varepsilon\ell^2$.
This forces a regular $(q+1)$-clique. Indeed a clique-free graph
in this comparison has at most $(1-1/q)p^2/2$ edges by induction
on $q$. For maximum degree $D$, apply the preceding bound to
the neighborhood, then add at most $D(p-D)$ edges for its
complement and the cut. Maximizing the resulting quadratic gives
the stated bound, starting with the edgeless case. All these regular
pairs have blue density below $d$. Choose the prescribed distinct
vertices in each cluster uniformly and independently between clusters.
The individual required edge probabilities are below $d$ without any
independence assumption on the edges. Their sum is below $e(F)\eta<1$.
This constructs a forbidden red $F$.

The fraction of clusters with degree at least $n+80\eta N$ is at
least $20\eta N/(N-n-80\eta N)\ge20\eta$ by the cap $N$.
So there is an edge $XY$ among them. A maximal matching after
removing $X,Y$ leaves an independent set of size $<\eta\ell$.
Even including the two heads, the omitted clusters cost at most
$(\eta\ell+2)s<2\eta N$ at each head. The exceptional class
costs nothing further. Both degrees to the union are at least
$n+78\eta N$.

For shrub totals $x,y$ with $x+y\le n$ the two lower bounds on
fractions sum to at most $(n+40\eta N)/(n+78\eta N)<1$ when both
are positive. Both fractions can be taken at least $20\eta$ since
the degrees are at most $N$. Use the whole matching for the one
active family in a boundary case, and either split at an endpoint if
both are empty. Rounding down $\lambda s$ in every cluster
preserves matched balance and leaves each positive size $>\varepsilon s$.
For a uniform $u$-subset and weights in $[0,1]$, single inclusion
has probability $u/s$, and two distinct inclusions have probability
$u(u-1)/(s(s-1))$. The covariances are nonpositive, giving variance
at most $s$ for the weighted sum. Apply to the weights
$d_{G_b^*}(v,A)/s$ for either head $A$, independently across
clusters. The complementary subset has the same type of estimate.
The degree expectation loses at most $N/s=O(1)$ by rounding.
Chebyshev at $N^{2/3}$ and a union bound give simultaneous deviations
$o(N)$ with positive probability. Both nonvacuous margins are
therefore at least $\eta N$. Finally
$1\le\tau=\lfloor\sqrt s\rfloor<n-1$ and
$\tau/s\le\varepsilon<\xi^2d/400$ eventually.

#### Independent proof of the restricted embedding used here

The following argument is my own check of the missing implication.
It only concerns the above parameter regime, and does not establish the
general lemma. In particular it makes essential use of
$\ell\le M_0$, $\tau=o(s)$ and $n/\tau=o(s)$.

**Cut the tree before splitting the matching.** Root it. In postorder
mark a vertex whenever its remaining descendant subtree, including
itself, has more than $\tau$ vertices. Stop counting that subtree
above a mark. This charges disjoint sets of size at least $\tau+1$.
Include the root too. There are at most $m=n/(\tau+1)+1$ marks
and all remaining components have size at most $\tau$.
Add the branching vertices with at least two children in the minimal
rooted subtree joining the marks. There are at most $m-1$ such
vertices by counting leaves. Each remaining component has one parent
cut and at most one descendant cut, since two first descendant cuts
would have a branching ancestor in the component.

Use the bipartition classes of cuts as $X,Y$, choosing $X$ to
have the larger or equal total order of components attached only
to one cut. For each component between two cuts, mark the neighbor
inside it of each endpoint of type $Y$. Any residual component
there now meets only cuts of type $X$, at most two, since the
new marks lie at the ends of the connecting path. The old one-cut
components have not changed. Thus between-cut components meet only
$X$ cuts, and the new one-cut components add only to the $X$
total. There were at most $2m-2$ between-cut components, each
corresponding to a different lower cut. The total cut count is at
most $6m$, eventually $\le12(n-1)/\tau$ and $o(s)$.
This gives disjoint component shrubs, the parity and all needed
attachments. Direct cut-to-cut edges run between opposite heads.
Assign each shrub to the head of its parent cut and use the resulting
component totals $x,y$ for the preceding split.

**Account for both sides of each matching edge.** Work separately
for each head $A$. Its assigned portions and the other head's
portions are disjoint. For a matched pair $C,D$, let $p_C,p_D$
be the densities to $A$ after deletion, each either zero or at
least $\eta$. Write $p=p_C+p_D$. Let $c_C,c_D$ be the counts
of free vertices in the respective assigned portions and
$h=\min(c_C,c_D)$. Use the sum $P=\sum_{CD}p h$.
Initially $h$ equals both portion sizes by matched balance.
Each nonempty portion is significant. In a retained pair its density
to the whole head is within $\varepsilon$ of the full-pair density.
In a deleted pair both densities are zero. Summing errors weighted
by portion size shows that the initial $P$ differs from the
normalized degree by at most $\varepsilon N$. If there are shrubs,
$P$ is at least their total size plus $(\eta-\varepsilon)N$.
After each batch the cumulative decrease will be at most the
number of shrub vertices placed for this head plus $o(N)$, uniformly
over all prefixes.

Process cuts in ancestor order. When placing a cut, embed all the
shrubs immediately below it as one batch, leaving any child cuts
for later. Take $\beta=\eta/100,\ \gamma=\eta\beta/8$.
For this batch ignore pairs with $h<\beta s$ and pairs with $p=0$.
In a regular pair of density $p_C>0$, all but at most
$\varepsilon s$ possible cut images have at least
$(p_C-\varepsilon)c_C$ neighbors in a given free set of size
$c_C\ge\beta s$. Otherwise the bad set and the free set violate
regularity. By summing failures, all but at most
$(\varepsilon/\beta)s$ possible images fail on at most
$\beta\ell$ pairs, counting a pair as failed if either positive
side fails. Also require typicality to the entire opposite head for
direct cut edges, losing at most another $\varepsilon s$ images.
The root has its full head as the initial candidate set. Every later cut
has at least $(\eta-\varepsilon)s$ candidates from its already
placed neighbor, as ensured below. The exclusions and $o(s)$
previous cuts fit since
$\varepsilon/\beta+\varepsilon<\eta-\varepsilon$.
Ignore the failed pairs for this batch only.

For a nonempty batch, let $R$ be the number of shrub vertices
still to embed for this head, including this batch. The asserted
cumulative bound gives $P\ge R+(\eta-\varepsilon)N-o(N)$.
The usable pairs have total budget
$$
 \sum_{\rm usable}p(h-\beta s)\ \ge\ P-4\beta N > R.
$$
Indeed small pairs cost at most $\beta N$, failures at most
$2\beta N$ and subtracting the buffer at most $\beta N$.
As $\eta-\varepsilon-4\beta>0$, the slack exceeds
$\ell\tau=o(N)$. The following placement rules
and cost estimates prove this invariant by induction.

- For a batch of total order below $\gamma s$, use any one usable
  pair. If only one side has positive density to the head, map
  each shrub root there. Then $p\le1$, so the decrease in $ph$
  is at most the order placed. If both sides are positive, orient
  each shrub's bipartition to put its larger class on the side with
  more free vertices. The absolute difference of free counts after
  a shrub is at most the larger of its previous value and $\tau$.
  Over any stretch of small batches on this pair of total order $L$,
  the loss in $ph$ is $p(L+\Delta |c_C-c_D|)/2\le L+\tau$,
  from the formula for the smaller free count.
- For a batch of order at least $\gamma s$, allocate whole shrubs
  successively within the usable budgets. Moving on when the next
  shrub does not fit wastes less than $\tau$ per pair, covered
  by the slack. For a pair receiving total order $L\le p(h-\beta s)$,
  fractionally put each root on side $C$ with weight $p_C/p$
  and on side $D$ with weight $p_D/p$, reversing the two classes
  accordingly. The fractional root count on side $i$ is at most
  $p_i(h-\beta s)$. The fractional vertex load on either side
  is at most $L/p$, since both densities are at most one.
  Preserve the root count and vertex load on $C$ while rounding
  all but at most two variables. Indeed any three fractional orientation
  variables admit a nonzero direction preserving those two linear
  quantities. Move until one reaches an endpoint and repeat. Round
  any remaining fractional variables arbitrarily. Already integral
  orientations stay fixed, so no root uses a zero-density side. Both sides incur at most two
  extra roots and $2\tau$ extra vertices each. Thus the loss of
  $ph$ is at most $L+4\tau$.

There are at most $n/(\gamma s)=O(1)$ large batches. The number of
small-batch stretches per pair, breaking at each large batch, is
bounded as well. With boundedly many pairs the total additive loss
at **any prefix of batches** is $O(\tau)=o(N)$. This bound uses
only already assigned batches and constants fixed before embedding,
so the budget induction is valid.

**Realize the orientations.** On each pair allocated shrubs of a
large batch, reserve free neighbors of the cut image in each side
with positive head density. Reserve the planned number of roots
there plus $\lceil4\varepsilon s\rceil$.
This fits since the available count is at least $p_i h-\varepsilon s$
and the requested count at most
$p_i(h-\beta s)+2+\lceil4\varepsilon s\rceil$.
Indeed $\eta\beta>5\varepsilon$ with fixed strict slack.
Only roots use these sets. Even after all planned nonroots, the
unreserved free sets on each side have size at least
$\beta s-2\tau-\lceil4\varepsilon s\rceil\ge\beta s/2$.
Release unused reservations after the batch. For a small batch no
reservation is needed. Each permitted root side starts with at least
$(\eta-\varepsilon)\beta s$ free neighbors of the cut and the
entire batch costs less than $\gamma s$, leaving more than
$2\varepsilon s$ root choices throughout and free sets of size
at least $\beta s/2$.

Embed each shrub completely, parent before children, starting at
its root adjacent to the cut. When selecting a vertex, insist that
it be typical to the current opposite free nonroot set in the matched
pair. If it is the terminal vertex adjacent to the next cut, require
typicality into the full head $A$ as well. This terminal lies on
the root side since the two endpoint cuts have even distance, and
that side has $p_i>0$. The terminal can itself be the root.
At most $2\varepsilon s$ choices are excluded. Root choices
survive by the preceding bounds. For each nonroot, typicality of
its parent gave at least $(\eta-\varepsilon)\beta s/2$ candidates,
and at most $\tau$ disappear during this shrub. The remaining
number exceeds $2\varepsilon s$ since
$\varepsilon<\eta^3/400$ and $\tau=o(s)$.
This gives the promised candidates for every later cut, including
direct cut edges by the opposite-head condition. All chosen images
are unused and the head and matching sets are disjoint. This proves
the exact embedding needed for Theorem 3.2 using the partition above.
It supplies a separate argument for the disputed step, without any
general assertion about arbitrary fine partitions.

### 2. Countable rounding and escape of moving edges (§5)

For the exact system take the finite product of the $q$ probability
spaces and sample one point per coordinate. Write $t_x$ for the number
of memberships of $x$. The event $t_x=q$ has probability
$P_x=\prod_i\rho_i(x)$. By (N2) the simultaneous occurrence for any
specified $a$ distinct vertices has probability zero. Countably many
such tuples suffice, so at most $a-1$ events occur almost surely,
also when $|X|<a$. Applying the bound to finite partial sums and
taking their supremum gives $\sum_x P_x\le a-1$.

Choose any minimizing home $h(x)$ and write $e_x=\rho_{h(x)}(x)$.
By (N1) the sum of nonhome deficits is at most $e_x$. Thus for
$e_x\le1/2$ we have $P_x\ge e_x/2^{q-1}$, and otherwise
$P_x>2^{-q}$. Consequently $\sum e_x<\infty$. The probability
of anything other than missing exactly the home is at most $2e_x$.
The probability of any such failure after index $L$ is bounded by
the tail of this convergent sum. This proves eventual agreement
without independence across vertices.

Let $U=\{x:t_x\le q-2\}$ and $Y=\{x:t_x=q\}$.
Both are exceptional, and
$$
 1_{x\in U}-1_{x\in Y}\ \le\ q-1-t_x .
$$
The expected right side is nonpositive. The expected absolute
tail on the left is bounded by the summable exceptional probabilities.
Thus $E(|U|-|Y|)\le0$, so $|U|\le |Y|$ with positive probability.
One cannot simply compare the two counts pointwise. For each incidence
$(i,E)$ choose a blocker $j\ne i$ as in (N3), even if the same
set occurs in several hypergraphs. Almost surely none of these
countably many edges is wholly present in its chosen coordinate.
Intersect with the positive-probability event. Delete $U$, costing
at most $a-1$, and color by the missing coordinate, arbitrarily
when there is none. Color $i$ implies presence in every other
coordinate, so no color-$i$ edge survives there. For $a=1$
no deletion is possible or needed.

For the finite approximation, a hypothetical sequence with error
tending to zero has either a bounded-size subsequence or a subsequence
of sizes tending to infinity. In the first case fix the size and the
finite list of hypergraphs, and take limits of the incidence laws.
All intersections converge, as do the finite minima. An exact
coloring works on the fixed hypergraphs, irrespective of their laws.

In the second case order labels by decreasing minimum probability.
Fix all actual home choices before taking limits. For each fixed
prefix, the $q$ probability vectors on binary patterns lie in
finite-dimensional compact simplexes and the homes have finitely
many possibilities. Diagonal selection gives consistent limiting
laws and stable homes on each fixed prefix. The laws can be realized
by splitting a unit interval recursively into half-open subintervals
of the prescribed cylinder lengths, including empty intervals for
zero probabilities. This gives every needed intersection and avoids
any extension assumption beyond countable labels. Finite minima
preserve (N1), (N2) and the minimizing property in the limit.
The preceding product bound gives summable limiting minima.
If some diverging label had minimum bounded below along a subsequence,
then every fixed earlier label would have at least that limiting
minimum. This contradicts summability.

I tried to lose an entire edge by moving every label to infinity.
For a color-$i$ obstruction of fixed size at most $r_*$, pass to a
subsequence with one blocker $j\ne i$ and each position constant
or divergent. If every divergent vertex has actual home $i$, its
absence probability in $j$ is at most its minimum plus the system
error by (A1). The sum of these probabilities is $o(1)$, since
$r_*$ is fixed. Thus the common $j$-probability of the fixed
positions is bounded by the full edge probability plus $o(1)$,
hence tends to zero by (A3). An empty fixed part has probability
one and is impossible. These are precisely the shadow edges needed
for (N3). An arbitrary moving edge need not satisfy the home condition.
Only edges threatening the transferred coloring require it, which
qualifies the informal closing description on p. 20.

Apply exact rounding to the shadows. Take a finite prefix containing
the deletions and all deviations from the limiting homes. Copy the
prefix coloring and use actual homes beyond it. Any infinite sequence
of violations has a subsequence of fixed color and size and stabilizing
or diverging positions. Fixed positions in the prefix avoid the
deletions and have that color. Fixed positions past it have that same
limiting color by stabilization. Diverging positions have that actual
home. Hence the nonempty shadow is a forbidden monochromatic edge.
This eliminates the moving-edge attack without assuming simultaneous
home stabilization over a growing prefix.

### 3. From stability through the exceptional vertices to capacity (§§4, 6–8)

For $k=2$ the proposed bound is $r-1+a\ge r$. Otherwise,
failure of the uniform threshold gives a sequence $n\to\infty$
of bad trees and colorings. For each fixed $\delta>0$, the
off-Turán implication excludes blue density (4) eventually. Taking
complements yields $e_r\ge t_q(N)-o(N^2)$. This use requires
the embedding implication addressed above. The sequence of thresholds
for $\delta=1/j$ may be made strictly increasing and unbounded.
No loss depends on the shape of a selected tree.

Stability gives parts $V_i$ with $o(N^2)$ internal red edges.
For $P=\sum_{i<j}|V_i||V_j|$, counting red crossing edges gives
$t_q(N)-o(N^2)\le P\le t_q(N)$. Since
$t_q(N)-P=\tfrac12\sum_i(|V_i|-N/q)^2+O_q(1)$,
each size is $n+o(n)$ and crossing blue edges number $o(n^2)$.
If their number is $\beta_n n^2$, at most
$2\beta_n n/(\sqrt{\beta_n}+n^{-1/2})=o(n)$ vertices exceed the
stated threshold in any other part. Remove them. A red $H$ in
a surviving part could be extended by choosing one new class in
each other part. Every already chosen vertex costs $o(n)$ candidates
in any fresh part, and the total number chosen is bounded by $|F|$.
This forbids $H$ there. The second deletion has the identical
handshake bound with normalized internal red count $\alpha_n=o(1)$.
The final $W_i$ have minimum internal blue degree at least
$|W_i|-1-(\sqrt{\alpha_n}+n^{-1/2})n$. The cross bounds and
absence of red $H$ persist. Both deletion sets go into the common
exceptional set $X$, of size $o(n)$.

A high-degree exceptional vertex must support both enough roots and
enough room for their components. A centroid exists by moving into
a component larger than half whenever one exists. Such a move makes
the reverse side smaller than half and strictly decreases the size
of any next oversized component. The sizes after removing the centroid
are positive, sum to $n-1$, and are at most $n/2$. Suppose the
exceptional vertex has at least $(1+\omega)n$ blue neighbors in
total across the $W_i$. The individual counts are eventually
at most $(1+\omega/4)n$. Among assignments respecting the counts,
minimize maximum total order in a part. A feasible assignment exists
by the total count. For $0<\kappa<\min(\omega/8,1/8)$, a load above
$(1-\kappa)n$ is unique and leaves fewer than $\kappa n$ occupied
slots elsewhere, against at least $3\omega n/4$ available in total
there. Moving one component into a vacant slot creates load below
$(\kappa+1/2)n$ and strictly reduces the maximum. This rules out
the heavy load even for a star or a component of order $n/2$.

Now send the centroid to the exceptional vertex and distinct component
roots to the assigned blue neighbors. A forest of total order $t$
in one part has host minimum degree at least $t-1$ eventually.
After preplacing all roots, each parent has at most $t-2$ previously
used potential neighbors at any placement. This realizes every
nonempty assigned forest. Hence blue tree-freeness bounds the sum of
normalized blue degrees by $1+o(1)$ uniformly over $X$, since
a fixed violation gives the preceding total bound with some fixed
$\omega>0$ by $|W_i|/n\to1$. Taking complementary profiles gives
(A1).

For (A2), if any $a$-set in $X$ has fixed positive common red
density in **every** part, take that set as one class and select
the remaining $k-1=q$ classes in the $q$ fresh parts. The
candidate sets have size at least $\delta|W_j|-|F|o(n)$ at each
step. For (A3), an inclusion-minimal exceptional set creating a red
$H$ with $W_i$ is nonempty and every witness uses all its
exceptional vertices. Thus its size is at most $a+b$. A fixed
positive common red density in all **other** parts lets that witness
be extended by $k-2=q-1$ classes in those parts, with the same
bound. This works even if the witness lies entirely outside $W_i$.
No internal color restrictions on a class are imposed. A sequence
of single violating sets would suffice in either argument, so the
suprema vanish uniformly. Empty families contribute zero, and an
edgeless hypergraph satisfies the edge size bound vacuously.

The rounding threshold is fixed by $q,a,a+b$. Apply it to the
maximum of the three errors with each $W_i$ uniform and the red
neighborhoods as events. A red $H$ in $W_i\cup X_i$ would contain
a nonempty exceptional subset from which a minimal obstruction can
be selected, violating independence. Thus every $W_i\cup X_i$
has at most $r-1$ vertices by Ramsey symmetry and global absence
of blue $T$. The sets partition exactly $N-|Z|$ vertices, and
$N-|Z|\ge q(r-1)+1$. This contradicts their combined bound.
The one-vertex margin is exact. Deleting $a$ instead of $a-1$
would lose the contradiction.

## Consequences and boundaries

For $n\ge a$ the lower coloring has $q$ cliques of size $n-1$
and one of size $a-1$ in the tree color. All components are too
small. In the other color each host part can meet at most one target
class, so $k$ nonempty classes would require a class fitting in
$a-1$ places. This proves the advertised lower bound throughout
the eventual range. An unrestricted reading of the introductory
phrase “every” requires care. That particular coloring need not avoid
the tree for $n<a$, and $T=K_1,a>1$ even makes the all-orders
lower inequality false under ordinary copies. This does not affect
the fixed-parts large-$n$ question.

Subtracting $q(n-1)+a$ from the proposed upper bound yields
$q(r-n)=q(r-(n-1+a))+q(a-1)$, with the extra term essential.
For all parts one, $r=n$ in the relevant range. One may also
check the clique equality directly. At order
$(k-1)(n-1)+1$, absence of a blue tree implies some vertex has
blue degree at most $n-2$ by the rooted greedy bound. Its red
neighborhood has at least $(k-2)(n-1)+1$ vertices. Induction
on $k$, starting with the trivial one-vertex clique, supplies a
red $K_{k-1}$ there. Together with the lower coloring this checks
the quoted special case without assuming the main assertion.

## Checklist

The entries separate the frozen proof from the additional mathematical
derivation in this report. This is one noncomputational review, with
no assertion of repeated independent cycles.

| Check | Verdict and basis |
| --- | --- |
| Quantifiers, scope, almost all versus all | Sound for each fixed tuple and all sufficiently large orders, uniformly in the tree. The universal auxiliary embedding lemma fails. No probabilistic restriction on the trees is introduced. |
| Induction presupposing termination | Clear. The centroid move decreases the oversized component, the assignments are finite, and the independent orientation argument reduces the number of fractional variables. |
| Circularity or equivalent assumption | Clear. The Ramsey-number inputs are the two-class definition and a uniform fixed-graph asymptotic, which by itself does not give the required excess bound. |
| Exceptional sets dropped | Clear in the main reduction. Both cleanings feed into $X$, the matching loss counts the heads, and the final deletion allowance is exact. The failed auxiliary lemma overlooks cut capacity. |
| Probabilistic or averaging heuristics, correlated evidence | Clear. The union bounds, sampling covariances and summable tails justify the uses. There is no inference from sampled successful instances. |
| Finite or statistical overreach | Clear. Compactness treats both bounded and diverging orders. No finite experiment is used as a universal proof. |
| Relaxed system or model and convention change | Clear for the shadow transfer and color exchange. The reduced graph alone does not imply the embedding by the invalid general lemma. The separate proof realizes actual vertices. |
| Model-class transport versus entailment | No classification of axioms or certificates occurs. The relevant entailment from the displayed matching hypotheses fails by the explicit path. |
| Uniformity over infinite families | The constants are fixed before increasing $n$. The matching argument additionally uses bounded cluster count and sublinear cuts and shrubs. The rounding error depends on fixed $q,a,r_*$. No uniformity in varying parts is established. |
| Extremal conclusions and attainment | The finite load minimum exists. Edge and Ramsey counts and the excess arithmetic are checked in their own units. No new optimal threshold or general equality is asserted. |
| Consequence sentences | The clique case, two-class case, excess, final strict capacity and restricted interpretation of §9 are checked above. The unqualified introductory lower-coloring statement needs the order qualification. |
| Hypotheses carried through quantified arguments | Defect in the broad matching result. In the application all printed inputs match, and the additional size control has been proved from the parameter choices. The transfer uses the rank bound, fixed label limits and the home condition. |
| Composition and inherited premises | The frozen inference to Theorem 3.2 via Lemma 3.1 lacks a reliable external premise. The separate restricted proof supplies that exact link. The remainder composes as shown. |
| Computation, exact ranges and certified brackets | Inapplicable. This is a symbolic proof and witness with no numerical bracketing, iteration cap or software certificate. |
| Failing inputs for harness legs | Inapplicable. There is no harness. The finite path construction is a mathematical disproof. |
| Reproduction, rerun claims and cache gates | Inapplicable. No computation, replay claims or cached results support the verdict. |
| Source fidelity and verifier quotations | The theorem matches the supplied v1. The external extracts, scope limits and disputed lemma are identified above. There is no verifier quotation or prior ruling in the allowed subject. |
| Verdict words | Spelled out below. No independent grading is asserted. |

## Verdict and grading

**Frozen written proof alone — proof defective; statement unresolved.**
This verdict concerns what follows from the supplied argument on its
own. The displayed general regular-matching lemma is
**refuted-as-stated**, even though the dictionary of its inputs is
accurate. Its invocation is the missing justification for the final
embedding on Li p. 8, hence for the density bound used on p. 16.
I found no independent defect in the rounding or final capacity
argument.

**Fixed-parts mathematical conclusion with the separate restricted
derivation.** I find no counterexample to Theorem 1.1. The argument
under weakest step 1 gives the required embedding for the actual
parameters, so together with the checked remainder it yields that
conclusion on the stated literature inputs. The unresolved designation
above is confined to the frozen proof alone. This new derivation is
not in the frozen source and has not itself received an independent
review. It cannot be attributed to the source or counted as a
successful review of the unrestricted lemma. Assessment of this
report and of any repaired proof belongs to separate review and
grading.
