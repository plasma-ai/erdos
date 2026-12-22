---
name: problems/ramsey_theory/E0550/claims/evidence/verify/whole_claim_3/report
title: "Independent review of the combined proof of Problem 550"
desc: |
  Review of 22 December 2026. The combined proof received the verdict
  refutation-failed. The unrestricted embedding lemma is refuted-as-stated.
created: 2026-12-22T05:15:50Z
updated: 2026-12-22T05:15:50Z
---

# Independent review of the combined proof of Problem 550

***

## Subject

**Reviewer.** Independent mathematical reviewer (GPT-6), in a fresh isolated
context. I did not write or help develop the argument, had no prior work
based on it, and tried to disprove the proposition or break an essential
deduction. My examination concluded on 2026-12-22 at 05:06:18 UTC.

**Frozen subject.** The statement extraction was frozen on 2026-12-22 at
04:36:30 UTC. The combined argument was frozen at 05:01:09 UTC the same day.

- `wiki/problems/ramsey_theory/E0550/_index.md`, Statement and Formulation.
- `wiki/problems/ramsey_theory/E0550/claims/2026_06_22_li.md`, Claim,
  specifically Theorem 1.1, with fixed positive class sizes and the threshold
  uniform in the tree.
- `wiki/problems/ramsey_theory/E0550/claims/evidence/assets/whole_claim/embedding.md`,
  the supplied replacement at its designated repository path. This is the
  restricted argument for §3, used **in place of** the appeal to Lemma 3.1.
- E. Li, *A resolution of Erdős Problem 550 on tree versus complete multipartite
  Ramsey numbers*, [arXiv:2606.23659v1](https://arxiv.org/abs/2606.23659v1),
  §§1–9 and bibliography. Other external inputs are identified below by
  edition and printed page. The private reading copies have no repository
  paths specified in the extraction.

The convention is for two colors on finite simple complete graphs with
ordinary subgraph copies. The question is the entire fixed-part problem.
All my checks, including a counterexample outside the replacement's scope,
are mathematical and recorded below. There is no computational proof,
independent program or rerun requirement.

## Independence and reading

I used the supplied frozen extraction and only its allowed documents. I read
the subject and review contract, the full replacement, Li v1 pp. 1–20 and its
separate references page, Erdős–Faudree–Rousseau–Schelp pp. 311 and 316,
Füredi p. 2, and Hladký–Piguet pp. 5, 12–13 and 18–20. I read the supplied
`subject.md`, `verification.md`, `embedding.md`, `li.pdf`, `references.pdf`,
`efrs.pdf`, `furedi.pdf` and `hladky-piguet.pdf`. The subject
remained the frozen text throughout. I did not consult a live checkout,
outside sources, author notes, prior reviews, status text or other reviewers.
There was no excluded communication or search exposure. Version identities
and freeze provenance are those of the supplied extraction. This review
does not authenticate a publication, a later edition, an external site's
wording or a formalization.

## Restatement

Choose any integer $k\ge2$ and fix integers $1\le m_1\le\cdots\le m_k$.
Write $a=m_1$, $b=m_2$, $q=k-1$, $H=K_{a,b}$ and
$F=K_{m_1,\ldots,m_k}$. There is a single integer threshold depending on
this tuple such that for **each** $n$ from that threshold onward and **every**
tree $T$ of order $n$, if $r=R(T,H)$, every red–blue coloring on
$N=q(r-1)+a$ vertices has a red $F$ or a blue $T$. Color interchange gives
$R(T,F)\le N$. The given classes color $F$ and a transversal is a $k$-clique,
so $q=\chi(F)-1$. There is no degree bound, exception for particular trees
or claim of uniformity in growing class sizes.

## Premises and source interfaces

I traced the deductions through the extracted statements, consequences,
replacement and source proof. They consume **no native L-claim**. There is
no live or pending standing to look up, no batch and no conditional
antecedent beyond the stated hypotheses. The target itself is never an
input. I rely on the following source-owned results at statement level.

1. **Claims checked.** Erdős, Faudree, Rousseau and Schelp, *Multipartite
   graph–sparse graph Ramsey numbers*, Combinatorica 5 (1985), 311–318,
   [published paper](https://doi.org/10.1007/BF02579245), p. 311 and the
   corollary on p. 316. With their no-isolates convention, for fixed $J$
   of chromatic number $m$ and every $u>0$, for all sufficiently large
   $n$ and every tree $T$ of order $n$,
   $|r(J,T)/n-(m-1)|<u$. The graph consumed in Li Proposition 2.1,
   (5) and (24) is $H$ with $m=2$. Both graphs have no isolates for
   $n\ge2$. Symmetry gives $r=n+o(n)$ uniformly. The strict threshold
   becomes a weak one by increasing it. The source convention is narrower
   than Li's general wording. Isolated vertices of a fixed graph with
   edges could be appended freely once the host is large enough, and a
   nonempty edgeless fixed graph has a bounded Ramsey number against
   trees with edges. Neither extension is needed here.
2. **Claims checked.** Füredi,
   [arXiv:1501.03129v1](https://arxiv.org/abs/1501.03129v1), p. 2,
   (1)–(2). For a forbidden family of minimum chromatic number $p+1$,
   (1) gives extremal size $(1-1/p)\binom{M}{2}+o(M^2)$. Take the
   singleton family $\{H\}$ and $p=1$ for the bipartite bound on Li p. 3.
   Independently, in an $H$-free graph of order $M$,
   $\sum_v\binom{d(v)}a\le (b-1)\binom Ma$ by common-neighbor counting.
   Positive density along a sequence would give linearly many vertices
   of linear degree and violate this, also when $a=1$. By (2), for every
   $u>0$ some $v>0$ and threshold suffice for any larger graph avoiding
   the family with at least $(1-1/p)\binom M2-vM^2$ edges to be within $uM^2$
   edge edits of a complete $p$-partite graph. Apply to $\{F\}$ with
   $p=q$ and $M=N$. The two reference edge counts differ by $O_q(N)$.
   Every internal red edge costs an edit. Minimizing the internal count
   over partitions and then taking $u$ arbitrarily small gives exactly
   Proposition 2.2 on the sequence in §6. These interfaces suffice without
   an independent inspection of Li's original [10] or [13].
3. **Claims checked.** Hladký and Piguet,
   [arXiv:0805.4834v5](https://arxiv.org/abs/0805.4834v5), p. 18,
   Theorem 5.11 and its definitions. For given $\varepsilon>0$ and
   positive minimum cluster count and prepartition size, there is a fixed
   maximum cluster count and an order threshold. Every larger graph
   admits equally sized clusters refining the prepartition, between the
   two counts, with fewer than $\varepsilon N$ exceptional vertices and
   at most $\varepsilon\ell$ irregular partners per cluster. Use one
   prepartition class, minimum $m_0$, host order $N$, cluster count
   $\ell$, size $s$. Regularity tests subsets of relative size strictly
   greater than $\varepsilon$ for density error strictly below
   $\varepsilon$. I use this statement and the definitions directly.
   The preprint and the journal reference [9] are distinct editions.

I did not verify the underlying literature proofs of these inputs. Li v1
is the proof under examination, with the §3 substitution as specified.
The compactness and probability steps below include elementary justifications
for their countable uses. Other historical references in the introduction
supply no step of the combined proof.

## Strongest attack and the scope of the substitution

The number of cuts can exceed the size of a head without using any
of the degrees promised for shrubs. I checked the source dictionary first.
On Hladký–Piguet p. 5 the numerator is $e(X,Y\setminus X)$. It agrees
with Li for disjoint sets and for the whole-graph degree after deletion
of intracluster edges. Page 18 uses the deleted graph for the cluster
degrees. The density threshold, host order $N$, tree parameter $n-1$,
full heads of size $s\ge(1-d/2)s$, head edge and matching avoiding both
heads agree. In Lemma 5.13, pp. 19–20, take $D_1=D_X$,
$D_2=D_3=\varnothing$, $M_X=\mathcal Z=V^Z=\varnothing$.
The matching restriction on $M_X$ is then empty. The disjoint portions
are inside the matching, balanced on each edge and of size zero or
$>\varepsilon s$, including the empty third portion. These are (i)–(ii).
The nonempty cases of (iii)–(iv) require the $Y$ and $X$ normalized
degrees respectively with margin $\xi N$. No $c$-balance or other
condition from (v)–(vii) applies. Lemma 5.3 on p. 13 is stated for
$1\le\tau<n-1$, which holds eventually here. I read its construction
but rely on the explicit cuts below.

**Witness against the general printed implication.** Let $s=2000$,
$\ell=2000$, $\tau=1$, $\varepsilon=1/1000$ and $d=\xi=1$. Use equal
clusters, no exceptional vertices, all edges of one complete pair $XY$
and no other edges. Every distinct pair is regular and
$\tau/s\le\varepsilon\le\xi^2d/400$. Take the matching and all portions
empty. Root the star with $s+1$ leaves at its center. Put the center
in $W_X$, all leaves in $W_Y$, and use no shrubs. In Definition 5.2
on pp. 12–13 the partition, parity and root conditions hold,
$\max(|W_X|,|W_Y|)=s+1\le12(s+1)/\tau$, and all shrub conditions
are vacuous or $0\ge0$. Every conditional degree test is vacuous.
Yet maximum host degree is $s$. Thus **refuted-as-stated** applies to
Li Lemma 3.1 and the standalone displayed hypotheses of preprint Lemma
5.13 read literally. This tests the provided statements, without a claim
about further conventions outside the supplied pages or the journal text.

The witness does not refute Theorem 1.1. In particular it cannot give
the replacement's $o(s)$ bound on used head vertices. I attacked the
restricted proof by trying to recreate this obstruction with many child
cuts, then with many roots on one side of a matching edge and repeated
imbalanced small batches. The counts below rule out all three.

## Weakest steps and independent derivations

### 1. Obtaining the heads, cuts and portions in the right order

For $q\ge2$ fix $\delta>0$ in Li (4). Since $N=qn+o(n)$ uniformly,
the average blue degree is at least
$N/q-1+2\delta N+O_q(1/N)$. Choose the constants in (7)–(9), in that
order. In particular $200\eta<\delta$, $80\eta<1-1/q$ and
$0<\varepsilon<\min(\eta^3/400,\eta^2/(8q),\eta/100)$. Thus (10)
holds eventually. The partition gives
$(1-\varepsilon)N/M_0\le s\le N/m_0$. In units of edges, incidences
with the exception cost at most $\varepsilon N^2$, intracluster pairs
at most $N^2/(2m_0)$, irregular pairs at most $\varepsilon N^2$ and
low-density pairs at most $\eta N^2/2$. Twice this loss divided by $N$
is less than $100\eta N$. The mean retained cluster degree is twice
the remaining edges divided by $\ell s\le N$ and is at least
$n+100\eta N$.

If $p\ge\eta\ell>4q$ clusters were independent in the reduced graph,
their regular-pair graph would exceed $(1-1/q)p^2/2$ edges because
$p^2/(2q)-p/2\ge p^2/(4q)>\varepsilon\ell^2$. Indeed a graph without
a $(q+1)$-clique has at most this many edges. Induct from $q=1$ and
use a maximum-degree vertex of degree $D$. Its neighborhood is
$K_q$-free and vertices outside it have total degree at most $(p-D)D$.
The resulting bound $pD-qD^2/(2(q-1))$ maximizes at $D=p(q-1)/q$.
So there is a regular $(q+1)$-clique, all pairs of original blue density
below $\eta$. For $s\ge m_k$ choose distinct representatives for each
part uniformly in its cluster, independently across parts. Each required
edge has probability $<\eta$ of being blue. Their union costs less than
$e(F)\eta<1$, contradicting the required absence of red $F$.
The use of the **original** pair densities here matters.

Capping degrees by $N$, the fraction at least $n+80\eta N$ is at least
$20\eta N/(N-n-80\eta N)\ge20\eta$. These clusters therefore contain
an edge $XY$. A maximal matching off $X,Y$ leaves an independent set.
At each head the degree lost outside the matching is bounded by
$(\eta\ell+2)s<2\eta N$ since $2/m_0<\eta$. The exception was already
deleted. Write $D_X,D_Y$ for these two degrees into the matching. Both
are at least $n+78\eta N$.

Now $s=\Theta(n)$, so $\tau=\lfloor\sqrt s\rfloor$ has
$\tau/s\to0$, $n/(\tau s)\to0$ and $1\le\tau<n-1$ eventually. In the
postorder marking rule each charge takes at least $\tau+1$ previously
uncharged vertices. After including the root there are at most
$m=n/(\tau+1)+1$ marks. Any remaining component lies in the residual
subtree of its highest unmarked vertex, hence has order at most $\tau$.
In the rooted subtree joining the marks, all leaves are marks, and
summing child counts minus one bounds the number of branching vertices
by $m-1$. Make these vertices cuts too. Two first lower cuts in one
component would have their branching common ancestor inside it. Thus
each component has one upper attachment and at most one lower attachment.
Each nonroot cut has a unique parent edge, so at most $2m-2$ components join cuts.

Name the parity with the larger or equal total order of one-cut
components $X$. Inside every two-cut component, turn the path neighbor of
each $Y$ endpoint into an $X$ cut. Removing the marked neighbors of the endpoints on that
path leaves at most one middle component with two $X$ attachments and
possibly hanging components with one $X$ attachment. If both neighbors
coincide there is only one new cut. No old one-cut component changes.
This proves the end-tree inequality as well as the restrictions on
internal shrubs in Definition 5.2. The root, partition, size, parity and
adjacency clauses now hold for the actual components, and the total cut
count is at most $6m=o(s)$ and eventually at most $12(n-1)/\tau$.
Each direct cut edge crosses parities. In a two-cut shrub the two
attachment vertices within the shrub have even distance, possibly zero.
Every later cut has just one parent-side attachment to honor.

Compute $x,y$ from these components **before** choosing the split.
For both totals positive the fractions $(x+20\eta N)/D_X$ and
$(y+20\eta N)/D_Y$ sum to at most
$(n+40\eta N)/(n+78\eta N)<1$. Choose complementary larger or equal
fractions $\lambda,1-\lambda$, each at least $20\eta$. With only one
active family assign it all matching clusters, and with neither use either endpoint.
In each cluster the $X$ portion has size $\lfloor\lambda s\rfloor$ and
the $Y$ portion is the remainder. These are balanced within every matched
pair and positive sizes exceed $\varepsilon s$ eventually. In fact
regularity already gives simultaneous control for **any** such split.
For each head, each retained side of positive assigned size $u$ contributes
$u$ times its density to the full head to the normalized degree, within
$\varepsilon u$ of its proportional share. Deleted pairs contribute zero.
The rounding error is at most $N/s$ and the total density error at most
$\varepsilon N$. This leaves more than the required $\eta N$ margin.
I also checked the stated sampling argument. Inclusion covariance for two
different vertices is $-u(s-u)/(s^2(s-1))$, so the nonnegative weighted
sum has variance at most $s$ per cluster. Independent cluster choices
give variance at most $N$. A deviation $N^{2/3}$ therefore costs at most
$N^{-1/3}$ per head by bounding the squared deviation on the bad event.
The two heads need no mutual independence.

### 2. Avoiding overload and actually embedding the shrubs

Fix a head $A$. Its assigned portions are disjoint from the other head’s.
In each matched pair use the full retained densities $p_C,p_D$ to $A$,
$p=p_C+p_D$, free counts $c_C,c_D$ in those portions and
$h=\min(c_C,c_D)$. Initially $P=\sum ph$ equals the degree predicted
from full densities because each pair is balanced. By regularity it
differs from the actual normalized degree by at most $\varepsilon N$.
For a head with shrubs this gives its total demand plus at least
$(\eta-\varepsilon)N$.

Set $\beta=\eta/100$, $\gamma=\eta\beta/8$. Process cuts in ancestor order,
placing all shrubs immediately below a cut as one batch before any
lower cuts. At a cut, all relevant free
sets with $h\ge\beta s$ are significant. For a positive side $i$, more
than $\varepsilon s$ images in $A$ with degree below
$(p_i-\varepsilon)c_i$ would violate regularity with that free set.
There are at most $\ell$ sides, so at most $\varepsilon\ell s$ incidences
of images with failed pairs. At most $(\varepsilon/\beta)s$ images can
fail more than $\beta\ell$ pairs. Also exclude at most $\varepsilon s$
for the opposite head and $o(s)$ used cuts. Even if all exclusions lie
inside the parent-supplied candidates, they cannot exhaust
$(\eta-\varepsilon)s$ since $\varepsilon/\beta+2\varepsilon<\eta$.
The root starts with the full head. These estimates apply at the time
of choice to arbitrary free sets and do not assert simultaneous
typicality for all future subsets.

For clarity, fix $B=\lceil n/(\gamma s)\rceil=O(1)$ and
$J=|M|\le M_0/2$. At any completed prefix a sufficient additive error
in the total decrease of $P$ beyond demand placed is
$J(5B+1)\tau=o(N)$. Given this bound for the preceding prefix and
remaining demand $R$ including this batch, the sum of usable budgets
$p(h-\beta s)$ is at least
$$
R+(\eta-\varepsilon-4\beta)N-J(5B+1)\tau>R+\ell\tau
$$
eventually. The pairs too small lose at most $\beta\ell s$, failures
at most $2\beta\ell s$, and the buffer at most $\beta\ell s$, since
$p\le2$ and $J\le\ell/2$. Zero densities lose nothing. Here are the
prefix estimates justifying that induction.

- A small batch has order below $\gamma s$ and fits by free counts on
  any usable pair. With one positive side, roots go there and $p\le1$,
  so the decrease is at most the order placed. With both sides positive,
  put the larger class on the freer side. Writing $z=|c_C-c_D|$, a
  shrub with class difference $d'$ sends $z$ to $|z-d'|$, never above
  $\max(z,\tau)$. Hence across **all** small placements on that pair
  between large batches the final $z$ exceeds the starting $z$ by at
  most $\tau$. Since $2h=c_C+c_D-z$, the loss over such a stretch of
  total order $L$ is at most $p(L+\tau)/2\le L+\tau$. Intervening use
  of other pairs or the other head cannot reset this calculation.
- A large batch can skip the unused remainder of a budget when the
  next shrub does not fit. Each skip wastes less than $\tau$ and the
  total slack covers all skips. On a pair receiving $L\le p(h-\beta s)$,
  give each shrub fractional root orientation $p_C/p$ toward $C$. For
  root-class order $u$ and opposite order $v$, its load on $C$ is
  $(p_Cu+p_Dv)/p\le(u+v)/p$, and likewise on $D$. Each side has load
  at most $L/p$ and fractional root count at most $p_i(h-\beta s)$.
  The two totals to preserve on $C$ are affine with coefficient columns
  $(1,u-v)$. Three fractional columns have a linear dependence. Moving
  only those variables to the first box boundary reduces their fractional
  count and preserves both totals, hence also both totals on $D$.
  Final rounding adds at most two roots and $2\tau$ vertices per side.
  A forbidden orientation was integral from the start. The minimum free
  count drops by at most $L/p+2\tau$, costing at most $L+4\tau$.

There are at most $B$ large batches and at most $B+1$ small stretches
per pair, including an unfinished stretch at a prefix. Thus the stated
bound follows by summing over already placed batches. It does not
accumulate a separate $\tau$ loss at each of potentially many cuts.

I tested saturation by singleton shrubs, for which vertex capacity alone
would overlook root scarcity. In a large batch, the selected cut has at
least $p_i h-\varepsilon s$ free neighbors on each positive usable side.
The proposed root count plus $\lceil4\varepsilon s\rceil$ fits with
slack at least $(\eta\beta-5\varepsilon)s-3>0$. Each reserved set is
for roots only. Even after all nonroots, the unreserved set has size
at least $\beta s-2\tau-\lceil4\varepsilon s\rceil\ge\beta s/2$ by
the total load bound. Unused reservations return after the batch.
In a small batch the entire load costs less than $\gamma s$ out of
at least $(\eta-\varepsilon)\beta s$ cut neighbors on a permitted
side, leaving more than $2\varepsilon s$ and still at least $\beta s/2$
free vertices on each side.

Embed one whole shrub at a time, parent first. At each vertex require
typicality into the current opposite free set
available to nonroots. An attachment to the lower cut requires one
more typicality test into the whole head $A$. The terminal is on the
root side by parity, so this latter pair is retained, even if the terminal
is the root. At most $2\varepsilon s$ images fail. Reserved roots or the
small-batch neighbors suffice. Nonroots have at least
$(\eta-\varepsilon)\beta s/2-\tau>2\varepsilon s$ choices before these
tests because the parent was typical and only this shrub has intervened.
This places each shrub injectively and leaves at least
$(\eta-\varepsilon)s$ raw candidates for its lower cut. Direct cut
edges have the same guarantee by the head-edge test. This closes the
ancestor-order induction, including cuts with no shrubs. The head sets
are disjoint from all portions. Thus the replacement gives Li Theorem
3.2 at the required strength. Taking its contrapositive for each fixed
$\delta$ gives the uniform Corollary 3.3, since one may take increasing
thresholds for $\delta=1/j$.

### 3. Rounding despite escaping obstructions (Li §5)

For (N1)–(N3), choose any minimizing home $h(x)$, set
$e(x)=\rho_{h(x)}(x)$ and sample one point per coordinate independently.
Only incidence bits matter. For any countable list of events, consistent
prefix laws on binary words can be realized by recursively subdividing
$[0,1)$ into half-open intervals of the corresponding probabilities,
each prefix interval split into its two children. A uniform point then
has the prescribed finite laws. Use independent copies for the $q$
coordinates. This also justifies the extension step in Lemma 5.3.

Let $t(x)$ count the coordinates containing $x$. By (N2), outside a
countable union of null events at most $a-1$ vertices have $t=q$.
For every finite prefix the sum of $\prod_i\rho_i(x)$ is therefore
at most $a-1$ by expectation. By (N1) the sum of deficits $1-\rho_j(x)$
away from home is at most $e(x)$. The product is at least
$e(x)/2^{q-1}$ if $e(x)\le1/2$, and exceeds $2^{-q}$ otherwise.
It follows that $\sum_x e(x)<\infty$. The probability of anything
other than missing exactly the home is at most $2e(x)$. The probability
of any such exception after position $L$ tends to zero by a tail sum.
No independence among vertices was used.

For $U=\{t\le q-2\}$ and $Y=\{t=q\}$, the pointwise signed indicator
of $U$ minus that of $Y$ is at most $q-1-t$. Thus every finite partial
sum has nonpositive expectation. The infinite sum is almost surely finite,
and the absolute expected tail is bounded by $2\sum_{x>L}e(x)$, by
taking increasing finite sums of absolute values. Therefore
$\mathbb E(|U|-|Y|)\le0$. With positive probability
$|U|\le|Y|\le a-1$, since otherwise the integer difference would be
at least one almost surely. By (N3) almost surely each edge of color
$i$ has some member missing its fixed blocking coordinate $j\ne i$,
simultaneously by countability of finite subsets. Delete **$U$**,
assign each single miss to its missing coordinate and each member of
$Y$ arbitrarily. Everyone colored $i$ is present in every $j\ne i$,
ruling out a color-$i$ edge. The finite-exception home conclusion
survives. This also covers $a=1$, $|X|<a$ and empty edge families.

Suppose the finite theorem failed for errors approaching zero and fixed
$q,a,r_*$. For bounded orders pass to fixed order and fixed hypergraphs,
then convergent finite incidence laws. All minima use finite coordinate
sets and pass to the limit. The exact coloring works for these same
hypergraphs regardless of the finite probabilities. Otherwise pass to
orders tending to infinity. Order by decreasing impurity $e_\nu$, with
ties arbitrary. Successively extracting for finite prefix laws and homes,
then taking a diagonal subsequence, gives consistent limiting laws and
eventually constant homes at each fixed label. The homes still minimize.
Limits on fixed cylinders give (N1) and (N2), hence summable limiting
impurity. If any escaping label had impurity bounded below along a
subsequence, every fixed earlier label would have that lower bound in the
limit. This contradicts summability.

I tried to evade the limit by moving a blocking edge entirely into the
tail, or by moving just enough vertices to lose its blocker. For the
shadows of color $i$, every diverging position must have actual home
$i$. Fix a witness subsequence and stabilize the (A3) blocker $j\ne i$.
By (A1) each diverging vertex misses $j$ with probability bounded by
its impurity plus the current error. Removing these positions increases
the intersection probability by at most the **sum** of those bounds,
which is $o(1)$ because rank is fixed. The stabilized labels thus have
limiting intersection zero in $j$. The empty intersection has probability
one, excluding complete escape in this case. The shadows are a countable
family of nonempty bounded-size edges satisfying (N3).

Apply the exact result and choose a cutoff containing the deleted labels
and all departures from home. Use its coloring up to the cutoff and
actual finite homes beyond. If infinitely many failures remained, fix
their color and edge order on a subsequence, then make each ordered
position constant or divergent. Divergent positions necessarily have
that color as actual home. Stabilized positions avoid deletion, and
even above the cutoff they have the same limiting color by fixed-label
stabilization. Hence there is a nonempty monochromatic shadow, impossible.
This proves Theorem 5.2 with a threshold depending only on $q,a,r_*$.
There is no need for simultaneous stabilization out to a growing cutoff.

The qualification on the homes is essential when reading §9. An arbitrary
moving edge can disappear. For example, take $q=2,a=1$, ground set
$[\nu]$, all first-coordinate events full, all second-coordinate events
empty, and just the singleton $\{\nu\}$ in color 1. All three approximate
conditions hold with zero error. Its home is 2, so it neither makes a
color-1 shadow nor threatens the transferred coloring. The proof needs
only the edges that could violate that coloring.

## Composition with the rest of the proof

**Li §§4 and 6.** When $k=2$, $F=H$ and $r-1+a\ge r$. Otherwise
a failure of the eventual conclusion gives a sequence with $n\to\infty$,
one offending tree and coloring at each chosen order, no red $F$ and no
blue $T$. By (24)–(25) and stability, take $q$ parts with $o(N^2)$
internal red edges. Their red crossing count is at least
$t_q(N)-o(N^2)$. The available crossing count is
$(N^2-\sum_i |V_i|^2)/2\le t_q(N)$ by balancing integer sizes.
Subtracting gives $\sum_i(|V_i|-N/q)^2=o(N^2)$ and $o(n^2)$ crossing
blue edges. Write their number as $\beta_n n^2$ and put
$\gamma_n=\sqrt{\beta_n}+n^{-1/2}$. Removing vertices with more than
$\gamma_n n$ blue neighbors in any other part costs at most
$2\beta_n n/\gamma_n=o(n)$ by counting incidences.

A red $H$ in a remaining part would supply the first two classes of $F$.
At most $|F|$ already chosen vertices exclude at most $|F|\gamma_n n$
vertices in a fresh part, leaving room for each of the $k-2$ other fixed
classes. No condition within a class is needed. Thus each remaining
part is red $H$-free. Its red edge count is $o(n^2)$ by the bipartite
bound. For total internal red count $\alpha_n n^2$ repeat the incidence
bound with $\zeta_n=\sqrt{\alpha_n}+n^{-1/2}$ and red internal degree.
This loses at most $2\alpha_n n/\zeta_n=o(n)$. The resulting $W_i$
have order $(1+o(1))n$, internal blue minimum degree at least
$|W_i|-1-\zeta_n n$, and the uniform crossing bound persists. They
remain red $H$-free and the uncovered set $X$ has order $o(n)$.

I tested the proposed profile inequality on the possibility of many
singleton branches competing with a branch of size $n/2$. A centroid
exists by walking into any component larger than $n/2$ after removing
the current vertex. The reverse side is then smaller than $n/2$ and
the largest offending size strictly decreases until none remains. Remove
this centroid. For $x\in X$ with total blue degree to the reservoirs
at least $(1+\omega)n$, its individual capacities $c_i$ are at most
$(1+\omega/4)n$ eventually. The number of branches is at most $n-1$.
Assign them within the count capacities minimizing maximum vertex load.
If one load exceeds $(1-\kappa)n$, $0<\kappa<\min(\omega/8,1/8)$,
all other loads total below $\kappa n$. Their count capacity is at
least $3\omega n/4$, so one has room for another branch. Moving any
branch from the unique heaviest bin leaves the receiving bin below
$(\kappa+1/2)n<(1-\kappa)n$, strictly decreasing the maximum. Hence
all loads fit.

Map the centroid to $x$ and preassign distinct blue neighbors for the
branch roots. A reservoir with load $t$ has minimum blue degree at least
$t-1$ eventually. In parent-first order at most $t-2$ used vertices
other than the parent obstruct an unused neighbor, even counting the
other preassigned roots. This gives a blue tree, a contradiction. A
fixed positive excess above one in the sum of normalized blue degrees
would yield such an $\omega>0$ along a subsequence by the minimum
reservoir size. Subtracting from $q$ gives (32) uniformly in $x$.

**Li §§7–8.** Use the uniform spaces $W_i$ and the red-neighbor events.
A minimal set $E\subseteq X$ producing a red $H$ with $W_i$ is nonempty
and every witness uses all of $E$, hence rank at most $a+b$. This
bound is vacuous for an empty family. If an $a$-set had common red
density at least some fixed positive $\delta$ in every reservoir along
a subsequence, take it as the first class and use the reservoirs in
turn. At each step at least $\delta|W_j|-|F|o(n)$ choices survive,
enough for the prescribed class. This contradicts red $F$-freeness.
For a circuit in color $i$, assume this same lower bound in all
$j\ne i$. Its red witness supplies the first two classes. The vertices
in $W_i$ and later chosen reservoir vertices together cost only
$|F|o(n)$ in each fresh $W_j$, and the common-neighborhood test has
already accounted for all exceptional vertices. Thus extension again
works, even when the whole witness is exceptional. These contradictions
allow the offending sets and indices to vary, proving uniformity in
Lemmas 7.1–7.2.

The maximum of the positive profile deficit and both worst intersection
minima tends to zero, with empty suprema set to zero. Theorem 5.2
therefore applies with fixed rank bound $a+b$. If $W_i\cup X_i$
contained a red $H$, minimize its exceptional set, allowing the witness
to change. The resulting circuit contained in $X_i$ violates independence.
Global blue avoidance now gives $|W_i\cup X_i|\le r-1$ by restriction
to any $r$ vertices. These disjoint sets have total order
$N-|Z|\ge q(r-1)+1$ because $|Z|\le a-1$. This contradicts their
combined capacity $q(r-1)$, proving the stated universal threshold.

**Consequences in the formulation.** For $n\ge a$, use $q$ disjoint
blue cliques of order $n-1$ and one of order $a-1$, with red crossing
edges. Every blue component is too small. A red $F$ needs distinct
host classes for its $k$ parts because no two parts may share a class.
The small class cannot suffice, including when absent. Thus
$R(T,F)\ge q(n-1)+a$, and likewise $r\ge n-1+a$. Subtracting the first
baseline gives upper excess $q(r-n)=q(r-(n-1+a))+q(a-1)$, exactly
the stated correction. For all class sizes one, $r=n$ and the bounds
agree. The clique formula even for smaller orders follows for $n\ge2$
because a blue $T$-free graph has a vertex of degree at most $n-2$ in
every nonempty subgraph by greedy tree embedding, hence is colorable
with $n-1$ colors. At $q(n-1)+1$ vertices a color class supplies a red
$K_k$. For $n=1$ the clique formula is immediate. The multipartite
lower-bound sentence is read in the problem's large-$n$ scope. A literal
all-orders extension for $a>1$ would fail at the one-vertex tree, whose
Ramsey number is one.

## Checklist verdicts

### Whole-statement audit

1. **Quantifiers and scope — passes.** Fixed tuple, all sufficiently
   large orders, every tree. The $k=2$, $a=1$ and empty-family cases
   are included. No assertion for growing parts.
2. **Circularity — passes.** The input Ramsey asymptotic concerns the
   bipartite target alone. The capacity calculation uses its definition.
   The embedding induction charges only completed work.
3. **Model and convention changes — passes.** Color symmetry, ordinary
   copies, normalized cluster degrees, integral orientations and transfer
   to actual finite colorings were checked above.
4. **Finite and statistical overreach — passes.** The sampling arguments
   give existence by inequalities. No sampled or finite tree family is
   extrapolated. Dependence of required edges, slices or vertex events
   is allowed.
5. **Uniformity — passes.** The order threshold may depend on the fixed
   tuple, and in §3 on $\delta$. The cluster bound is fixed before $n$
   grows. Demand and error estimates are uniform in $T$. For §§6–8
   uniformity along each alleged counterexample sequence suffices.
6. **Extremal conclusions — passes.** Integer vertex counts give a
   contradiction by at least one. The lower construction, clique case
   and both excess baselines agree in the stated range. No stronger
   sharpness claim is used.
7. **Consequences and composition — passes for the combined argument.**
   The replacement gives the exact embedding needed. The excluded
   general lemma fails as exhibited. Neither that lemma nor an unrestricted
   reading of the final remarks is consumed.
8. **Computation — inapplicable.** No computational result, numerical
   enclosure or search is used.
9. **Reproduction — inapplicable.** No executable evidence or claimed
   runs. The witness and all independent checks are given directly.
10. **Source and verdict fidelity — passes within the read set.** The
    theorem quotation matches Li v1 p. 2, including the dependence of
    $n_0$. The separate proof is not attributed to that paper. External
    statement coverage and the preprint limitation are explicit.

### Canonical failure modes

- **Almost all upgraded to all — absent.** Bad images are subtracted
  from every candidate pool. Probability-one requirements are imposed
  simultaneously only over countably many tests.
- **Induction presupposing termination — absent.** Postorder and ancestor
  orders are finite, centroid moves decrease the offending size, and
  each orientation step removes a fractional variable.
- **Probabilistic or averaging heuristics — absent.** The density cap,
  incidence counts, variance bound and signed expectation have the
  needed inequalities and positive-probability conclusions.
- **Circular use of an equivalent statement — absent.** Neither the
  target nor general tree embedding at the claimed density is assumed.
- **Exceptional sets dropped — absent.** The regularity exception,
  ignored pairs, used cuts, both reservoir deletions, escaping labels
  and at most $a-1$ final deletions are accounted for separately.
- **Finite verification beyond base cases — absent.** The explicit
  star is a disproof of a separate universal assertion only.
- **Convergence of a relaxation substituted for actual objects —
  absent.** The two linear constraints are rounded with explicit loss
  and realized in the graph. The limit coloring has a proved finite
  transfer.

### Named patterns

- **Model-class transport instead of entailment — inapplicable as a
  classification claim.** The necessary entailments between graph and
  event models were proved directly, including transfer back.
- **Uniformity over an infinite family from finite instances — absent.**
  No degree or shape parameter of the tree enters the thresholds.
- **Extremal claims in their own units — passes.** Bounds are in host
  vertices, with $r-1$ per part and the additive $a$ retained exactly.
- **Consequence sentences — passes in scope.** The canonical and
  bipartite excesses differ as calculated. The all-orders and arbitrary
  moving-edge overreadings are delimited above.
- **Carry hypotheses actually used — passes.** Bounded cluster count,
  $\tau=o(s)$, $n/\tau=o(s)$, fixed rank and actual homes of divergent
  positions all hold where used.
- **Composition inherits unproved premises — passes for the substitution.**
  The failed unrestricted lemma is bypassed. Each external premise
  consumed is supported at the stated reading depth.
- **Reproducibility notes — inapplicable.** There are no rerun claims.
- **Verifier quotations — inapplicable.** No previous verdict or
  standing prose is in the mathematical subject.
- **Verdict words spelled in full — passes.** The two verdicts concern
  explicitly distinct propositions.
- **Certified brackets — inapplicable.** No numerical routine is used.
- **Harness leg without a failing input — inapplicable.** No harness.
- **Gate reading caches — inapplicable.** No generated or cached result
  supplies evidence.

## Verdict and grading

**refutation-failed** for the whole fixed-part statement of Problem 550
via Li v1 with the frozen restricted embedding argument. I found no
remaining unsupported essential inference in that combination, subject
to the identified external theorem statements. The counterexample to
the general lemma concerns the route that was replaced. This verdict
does not certify the unmodified v1 proof, v2, the journal version of
the embedding lemma, or a uniform threshold for variable parts.
Independent grading remains separate.
