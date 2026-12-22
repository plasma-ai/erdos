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
