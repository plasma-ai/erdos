---
name: problems/extremal_graph_theory/E1016/claims/evidence/verify/whole_claim/report
title: "Problem 1016 — review of the written proof"
desc: |
  The reviewer gave KNT's written proof of Theorem 1.1 a verdict of
  refutation-failed on 22 December 2026 UTC. Both bounds were checked.
created: 2026-12-22T03:58:27Z
updated: 2026-12-22T03:58:27Z
---

# Problem 1016 — review of the written proof

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6), in a fresh context
with no role in constructing the argument or the extraction. The charge was
to refute the whole proof, including its consequences. Examination on
2026-12-22 UTC of the text frozen at 03:45:55 UTC that day.

**Subject.** The Statement and Formulation of
`wiki/problems/extremal_graph_theory/E1016/_index.md` and The claim in
`wiki/problems/extremal_graph_theory/E1016/claims/2026_09_24_knt.md`,
as extracted in `subject.md`. Both inequalities in Theorem 1.1 concern the
minimum excess over $n$ edges in a finite simple pancyclic graph, for every
integer $n\ge3$, with binary logarithms and iteration stopping at $\le1$.
The estimate, the displayed question and the divergent excess over
$\log_2 n$ are included.

**Proof.** KNT, *The minimum number of edges in a pancyclic graph*
(September 2026), [paper/erdos1016.tex](https://github.com/JWKNT/erdos1016/blob/e4e9a4380e1de717835d40ffddd45a146eb1ee43/paper/erdos1016.tex)
and corresponding [print](https://github.com/JWKNT/erdos1016/blob/e4e9a4380e1de717835d40ffddd45a146eb1ee43/paper/erdos1016.pdf).
I read the supplied text of source lines 40–66, 69–72, 107–118, 125–137,
159–394, 437–442 and 471–474. Line references below are to
the original TeX. Theorem 1.1 and Theorem 1.2 are on p. 2. The proof
coverage extends through §§1.3–5, pp. 3–8. Reading depth for KNT is
**proof verified** for the argument of Theorem 1.1 in those extracts.

**Isolation and evidence.** The allowed and actual reading was the complete
frozen packet, comprising those two text extracts, `verification.md` and
the four source excerpts from Kotani–Sunada (pp. 7–8) and Coste–Zhu
(pp. 1 and 3) identified under Premises. I worked from the supplied
unchanged material only. No author discussion, previous review, outside
search, repository inspection or other excluded exposure entered the
review. I did not compile the source or use a computation. The independent
arguments and checks are in this report. Edition and page identifications
follow the packet.

## Restatement

Let $b(x)$ be the number of iterations needed to first reach a value at
most one from $x>0$ using $\log_2$, counting zero iterations if applicable.
For each integer $n\ge3$, minimize $|E|-n$ over simple undirected graphs
on $n$ vertices with a simple cycle of every integer length $3$ through
$n$. Call the result $h(n)$. A single finite constant $A$ works for all
these orders in

$$
\log_2 n+b(n)-A\le h(n)\le\lfloor\log_2 n\rfloor+b(n)+1.
$$

In particular the difference from $\log_2 n+b(n)$ is bounded, the proposed
lower bound holds and $h(n)-\log_2 n$ tends to positive infinity. A minimum
exists since the complete graph qualifies and the family at fixed order is
finite up to labels. Each candidate contains a Hamiltonian cycle, so its
excess counts precisely the edges outside any such cycle. Even allowing
parallel edges or loops in the minimization would give no saving for the
specified lengths.

I also checked the forest estimate with its full quantifiers. For all
sufficiently large cycle ranks $r$, every connected simple graph of rank
$r$ and every nonempty union $W$ of cycles having at most $\sqrt r$ edges
and at most $(\log_2 r)/100$ components satisfy

$$
\Pr(\xi\setminus E(W)\text{ is a forest})\le
\tfrac12+20/\log^{(3)}r,
$$

where $\xi$ is uniform among all even edge sets. The rank threshold is
absolute. In auxiliary multigraphs a loop counts twice in degree and a
loop or a digon already obstructs a forest.

## Weakest steps

### 1. Cut probabilities and passage to a nearly cubic graph

In §1.3 and §2 (159–202) the binary boundary map sends an edge set to its
vertex parities. Its image consists of the words of even parity in each
component. A spanning tree in each component realizes any such word by
eliminating leaves. This gives kernel dimension
$\beta=|E|-|V|+\operatorname{comp}$ and each feasible fiber is a translate
of the kernel. Contracting disjoint connected regions and discarding
internal edges preserves the uniform projected law. Indeed a projected
even word has even total boundary at each region, so internal edges can
complete it, and all fibers have equal size.

For Lemma 2.1 I checked simultaneous deletion including parallel edges.
After contraction let $v,w$ have cut sizes $d_v,d_w$, with $a$ direct
edges. Omit loops, which cancel from the probabilities. Let $p,q,b$ count
components after deleting both vertices attached only to $v$, only to $w$,
or to both. Deleting $v$ alone leaves $1+p$ components and deleting $w$
leaves $1+q$. Subtracting ranks gives the single exponents $1+p-d_v$ and
$1+q-d_w$ for the two zero-cut probabilities in base two. The joint
exponent is $1+p+q+b-d_v-d_w+a$. The ratio is $2^{a+b-1}$, including when
the remaining graph is empty. Thus the strict exception requires at least
three links.

Contract a whole disjoint family at once. In a spanning forest of the
graph minus $v$, put one terminal leaf at the surviving end of each
cut edge. At $w$ each direct edge contributes its own terminal. For each
component attached to both, the tree path from $w$ to a terminal there
must first enter that component, since changing components would revisit
$w$. The branches are therefore distinct. Three terminal-bearing branches
survive pruning, and the sum of degrees in each remaining tree bounds
its number of vertices of degree at least three by its number of leaves.
There are at most $d_v$ terminals in total. An empty family or an empty
cut creates no exception.

In Corollary 2.2 a zero cut costs at most $d$ binary conditions. Conditional
on it, the internal word is uniform even and has probability at least
$1/2$ of being nonempty since the region is cyclic. Conditional on two
zero cuts, those two words are independent with the same marginals as
under their individual zero cuts, by the direct product on the separated
regions. Hence the ratio just computed applies. In the ordered second
moment, the diagonal and at most $d$ exceptions per row cost at most
$(d+1)\mu$, the other terms at most $2\mu^2$, with
$\mu\ge k2^{-d-1}$. Cauchy–Schwarz on $Z\mathbf1_{Z>0}$ gives the stated
zero probability bound $1/2+K/(4\mu+2K)$ for the moment bound with
coefficient $K$. Taking $K=d+1$ gives the corollary since a nonempty
even subgraph contains a cycle.

For §3.1 (213–229), each witness vertex has at least two witness
incidences. Putting them first in the path replacement marks a connected
segment of at most their number of vertices. Summing incidences gives
$|P|\le2m$ and the lifted witness connects its original components within
$P$, allowing mergers. The parity completion on a splitting tree is
unique. Expanding an outside forest and adjoining all splitting trees
still gives a forest, since contracting those trees recovers the forest
and preserves rank. All selected edges off $P$ belong to this expansion.
This proves the probability inequality in the required direction.

Pruned edges have forced zero bits. At an unmarked degree-two vertex the
two bits agree. If both neighbors are unmarked, suppression preserves
cycles, including the digon-to-loop case. If a neighbor is marked, the
path left off $P$ cannot be part of a cycle, and the new edge is excluded
there too. A component consisting solely of unmarked degree-two vertices
cannot occur by connectedness and $P\ne\varnothing$. These operations keep
the rank, the projected law and the event off $P$. Only marked vertices
can contribute degree deficit in $\Gamma$, so
$|\Gamma|=2r-2+\sum(3-\deg)=2r+O(\sqrt r)$.

Write $x=\log_2r,\ y=\log_2x,\ z=\log_2 y,\ D=\lfloor x/10\rfloor$,
$L=\lfloor x\sqrt y\rfloor$, $\epsilon=20/z$. In §3.2 (231–242) each
induced short-cycle region has cut at most its length, by the two cycle
incidences per vertex. A packing of $\lceil\sqrt r\rceil$ gives excess
at most $O(xr^{-2/5})<\epsilon$ by Corollary 2.2, contradicting a
counterexample. Otherwise a maximal packing uses fewer than $\sqrt r$
cycles, hence at most $D\sqrt r$ vertices $S$. Deletion of $P\cup S$
leaves a simple graph $J$ of girth $>D$, since even loops and digons were
eligible. Its $v$ surviving vertices were cubic, so the deficit $d_J$ is
the cut size, at most $3(|P|+|S|)=O(\sqrt r\,x)$ and $v=(2+o(1))r$.

### 2. From the spectrum to actual simple cycles

I attacked §3.3 (244–271, p. 5) at disconnected $J$, at zero-degree
vertices and at repeated walks. Put $d=d_J$. Directly,

$$
\mathbf1^TM(t)\mathbf1=v(t-1)(t-2+d/v).
$$

At 2 the decomposition into twice the Laplacian and $3I-\Delta$ is
positive semidefinite. The minimum Rayleigh quotient is continuous
by compactness of the unit sphere. Thus some real $t\in[2-d/v,2]$
has nonzero null vector $u$, and $t>1$ for large $r$. Summing
$tu_k-u_j$ over neighbors $k\ne i$ of $j$ gives
$t(tu_j-u_i)$ by the null equation at $j$. If all directed-edge values
vanished, reversing edges would force $u=0$ at every nonisolated vertex,
and $(t^2-1)u_i=0$ at every isolate would finish the contradiction.

Conversely let $Bf=tf$ with $t$ nonreal and put
$u_i=\sum_{j\sim i}f(i,j)$. The equations in the two orientations imply
$(t^2-1)f(i,j)=tu_j-u_i$. Hence $u\ne0$, and summing over $j$ gives
$M(t)u=0$. The scalar quadratic $u^*M(t)u$ has real coefficients and
conjugate roots, so $|t|^2=u^*(\Delta-I)u/\|u\|^2\le2$. These arguments
use no connectivity or positive minimum degree of $J$.

Triangularization counts algebraic multiplicity even for a defective
matrix. For even $\ell$ retain the large positive eigenvalue, discard
the remaining nonnegative real powers, and allow all at most $3v$
nonreal terms their worst sign. This yields the stated lower bound
$(1-d/(2v))^\ell-3v2^{-\ell/2}$ after normalization. On
$6x\le\ell\le L$, $Ld/v=O(x^2\sqrt y/\sqrt r)=o(1)$ and the subtracted
term is $O(r^{-2})$. All traces count walks and are nonnegative. The
even harmonic sum with weight $1/(2\ell)$ is
$\tfrac14\ln(L/(6x))+O(1/x)$, giving $T\ge(1/8+o(1))\ln y$.

Set $s=\lfloor(D-1)/2\rfloor$. A nonbacktracking walk of length $s$
is simple by girth, and two different ones with the same ends would
give a cycle of length at most $2s$. For $t>s$ there are at most
$3\cdot2^{t-s-1}$ prefixes of length $t-s$ and at most one completion
per prefix to a fixed end. This proves the bound on $2^{-t}N_t$.

The trace counts directed cyclically nonbacktracking words with a root.
A simple cycle of length $q$ contributes $2q$ words. For a nonsimple
word take a shortest positive arc between repeated vertices in the
cyclic sequence, strictly shorter than the word. This arc is a simple
cycle, since immediate reversal is forbidden. Its complementary arc is
an ordinary closed nonbacktracking walk, possibly with a reversal at
its join. It has length $t>D$ because any positive closed walk with no
internal reversal contains a simple cycle. For fixed unoriented cycle
and $t$, the encoding uses at most $2q$ choices of orientation and
attachment vertex, $N_t(u,u)$ choices at the chosen vertex $u$, and
$q+t$ choices of root. Periodicity can only overcount. After division
by $2(q+t)2^{q+t}$ and summation over $t$, the extra weight per cycle
is at most $2^{-q}qL(3/2)2^{-s}$. Hence
$0\le T-V\le(3/2)L^2\,2^{-s}V=o(V)$ in the sense of a vanishing
multiplicative error, and $V\ge(1/8+o(1))\ln y$.

### 3. Correlation after deleting the short cycles

In §§3.4–3.6 (273–313), all probabilities are in $\Gamma$, while the
cycles counted are in $J$. Each cycle vertex has only one spare incidence
in $\Gamma$. Thus including all cycle edges forces all other incidences
there to be unused, even with internal chords. The prescribed bits are
feasible by the cycle itself, giving $p_C\ge2^{-|C|}=a_C$. Consequently
$X_C$ is in $[0,1]$ and has mean $a_C$. For disjoint cycles, prescribe
the exact internal words in the two induced regions conditional on zero
cuts. The separate internal probabilities cancel as in §2, yielding
$\mathbb E X_CX_{C'}=a_Ca_{C'}2^{\ell(C,C')-1}$. Distinct intersecting
cycles cannot both be components.

After removing both vertex sets from $\Gamma$, at most $c$ components
meet $P$ since the whole of $\Gamma[P]$ survives. The remaining components
have total cut at most $2L$ by the spare incidences. For
$t_0=\lfloor y/2\rfloor$ at most $2L/t_0$ have cut larger than $t_0$.
For $k>0$ small-cut cyclic ones, the forest probability on their union
is at least the probability off $P$, assumed greater than
$1/2+\epsilon$. Corollary 2.2 therefore gives
$k<(t_0+1)2^{t_0}/(2\epsilon)$.

Every remaining tree that touches $S$ would contain a whole packed cycle,
since neither removed cycle touches $S$. Thus such trees avoid $S$ and
sit in $J$. A tree with cut $d_i$ has $d_i-2$ vertices by counting cubic
incidences. If it links the cycles, the route through it needs at most
$d_i-1$ edges. Choose one such route per linking small tree and include
all direct joining edges. Interiors are disjoint and the spare incidence
forces distinct endpoints. Two routes joining the same pair of blocks of
$\lfloor D/4\rfloor$ consecutive vertices would close a simple cycle in
$J$ using the within-block arcs, of length at most $2t_0+D/2<D$.
Thus the remaining links number $O((L/D)^2)$. In all,

$$
\ell(C,C')\le c+O(y+x/\sqrt y+y\sqrt x\,z)=c+o(x)
$$

uniformly. Lemma 2.1 applied to the induced region of $C$ bounds a
disjoint packing of partners with at least three links by $L$. A maximal
packing covers a set of at most $L^2$ vertices meeting every such partner.
The walk bound at a fixed vertex, summed over cycle lengths $D<q\le L$,
bounds its incident cycle weight by $O(L2^{-s})$. Thus the exceptional
row costs at most
$a_C O(L^3)2^{x/100+o(x)-x/20+O(1)}=o(1)a_C$.
The other disjoint pairs cost at most twice the product of their means
and the diagonal at most $V$. Applying §2 with $\mu=V$ and $K=1+o(1)$
bounds the forest probability by
$1/2+(2+o(1))/\ln y<1/2+20/z$, since $z=\ln y/\ln2$. This contradicts
the transferred strict inequality and proves Theorem 1.2.

## Strongest attack

The most serious possible failure was exponential amplification of the
pair correlation by many deleted cycles. The size bound on $S$ alone
allows far more than $\log r$ distinct connections. Girth in $J$ cannot
bound routes running through $S$, and a packing bound alone cannot bound
the weight of a single highly correlated pair. I tried separating the
packed cycles into many individual small-cut links, then making each
such link a tree by the two cycle deletions. The latter deletions miss
every packed vertex. Each link touching $S$ therefore retains a cycle,
unless already charged to a component meeting $P$ which has its own
bound. Many small-cut cyclic links contradict the assumed high forest
probability, and many large-cut ones exhaust the two cycles' spare
incidences. Only the residual paths need girth. The third derivation
shows why the resulting exponent is small enough even after summing
over overlapping partners. This attack failed.

## Composition with the extremal problem

### The recurrence and its iteration

In §4 (316–365) $\Phi(R)$ takes a supremum over ranks at least $R$
and full integer length intervals $3,\ldots,L$. The family is nonempty
by complete graphs. Distinct lengths give distinct nonzero even words,
so $L-2\le2^r-1$. Identifying one vertex of each component at a single
point leaves a simple graph, keeps all those cycles, and reduces order
and component count equally. No attainment of the supremum is required.

For Theorem 4.1 fix large integer $R$, $r\ge2^{256R}$ and a candidate.
If $L<2^{2R}+1$ its normalized count is below $2^{2-R}$. Otherwise,
starting with the empty union, let $h$ be the first missing length at
rank $s<2R$. Then $h-3\le2^s-1$, so even at $s=2R-1$ the ambient graph
supplies that length. Its cycle has a new edge and strictly raises rank.
For $s\ge R$, the union realizes lengths through $h-1$, so also
$h\le3+\Phi(R)2^s$. Summing over distinct preceding ranks, even if some
are skipped, gives

$$
m\le 2^{2R}-1+4R,\qquad
m+1\le 2^R+5R+\Phi(R)(2^{2R}-2^R).
$$

There are at most $2R$ steps and components. Overshooting the stopping
rank only helps, since $t\ge2R$ gives
$(m+1)2^{-t}\le\Phi(R)+2^{1-R}$ for large $R$.

Restriction to the outside edges has kernel precisely the even sets of
the union. Thus there are $2^{r-t}$ equiprobable outside words. A mixed
simple cycle restricts to a forest since at least one edge is removed.
Fixing the outside word fixes its size, leaving at most $m+1$ total
lengths. An entirely outside cycle gives at most one length per word
and inside cycles at most $m$ lengths altogether. With outside edge set
$M$, the resulting bound in lines 335–338 is

$$
(L-2)2^{-r}\le(m+1)2^{-t}P_G(M)+2^{-t}+m2^{-r}.
$$

This counts distinct lengths even when many cycles give one word.

Here $m\le2^{3R}\le\sqrt r$, $2R\le(\log_2 r)/100$ and
$\log^{(3)}r\ge\log^{(2)}R$. Apply Theorem 1.2 to the $\Phi(R)$ term
and probability at most one to the error. The other errors sum with it
to at most $2^{1-R}+2^{-2R}+2^{3R-r}\le2^{2-R}$. Taking the supremum
proves $\Phi(2^{256R})\le(1/2+20/\log^{(2)}R)\Phi(R)+2^{2-R}$.

For Corollary 4.2 set $R_{j+1}=2^{256R_j}$ starting at a fixed sufficiently
large integer. For $a_j=2^j\Phi(R_j)$ one obtains

$$
a_{j+1}\le (1+40/\log^{(2)}R_j)a_j+2^{j+3-R_j}.
$$

The additive terms and the increments of the multipliers are summable
by $R_{j+1}\ge2R_j$ and $\log^{(2)}R_j=8+256R_{j-2}$ for $j\ge2$.
The product is bounded by the exponential of the sum of increments,
so $a_j$ stays bounded. For $U_{j+1}=2^{U_j}$ choose
$U_0\ge\max(R_0^2,512^2)$. Then $256\sqrt{U_j}\le U_j/2$ preserves
$R_j\le\sqrt{U_j}$, while $R_{j+1}\ge2^{R_j}$ gives the other comparison.
Hence $b(R_j)=j+O(1)$. For $R_j\le r<R_{j+1}$ use
$\Phi(r)\le\Phi(R_j)$ and $b(r)\le b(R_{j+1})$. The finite lower rank
range is covered by increasing the absolute constant since $\Phi\le1$.

For any pancyclic graph with $n+h$ edges, $r=h+1\ge1$ by connectedness.
Now $n-2\le C2^{r-b(r)}$ and the elementary cycle count gives
$n\le2^{r+1}$. As $r+1\le2^r$, $b(n)\le b(r)+2$. Using
$n/(n-2)\le3$ proves $h\ge\log_2 n+b(n)-O(1)$ uniformly, including
the smallest orders. Minimization preserves this bound.

### Construction and consequences

In Proposition 5.1 (371–392), at order three the original cycle suffices.
At orders four and five the first chord gives lengths $3,n-1$. At six
it gives $3,5$ and the second gives $4$. The Hamiltonian length is
always retained and these chord counts satisfy the bound.

For $n\ge7$ the maximal $k$ is at least two. The chosen arc has length
$2^k+k-1\le n-2$, so both the closing chord and each segment shortcut
are valid. Using a segment or its shortcut adds either $2^i$ or zero to
the baseline one edge. The choices concatenate to a simple path of any
length from $k$ through $k+2^k-1$. Closing by the chord or by the disjoint
remaining arc yields $[k+1,2^k+k]$ and $[n-2^k+1,n]$. Since
$n\le2^{k+1}+k+1$, the only possible gap occurs at equality and has
length value $2^k+k+1$. A chord spanning $2^k+k$ edges on the original
cycle supplies that length. Both arcs it separates have length at least
two. If that chord were present the length would already occur.

With lengths $t+1$ through $n$ present, $t>2$, the next index
$j=\lceil\log_2t\rceil$ lies between two and $t-1$. Closing the prefix
by $v_0v_j$ yields all lengths $j+1$ through $2^j+j\ge t+1$.
The decreasing indices stop at two. For the exact count put
$B_0=1,\ B_{i+1}=2^{B_i}$. Then $b(x)$ is the least $i$ with $x\le B_i$.
Since $B_i$ are integers, $\lceil\log_2t\rceil\le B_i$ exactly when
$t\le B_{i+1}$. Each step lowers $b$ by one, so the prefix steps cost
$b(k)-1$ even when $k=2$. The total is at most
$k+1+1+b(k)-1\le\lfloor\log_2 n\rfloor+b(n)+1$ chords. This proves the
upper bound on the same minimum.

Together the bounds leave a bounded additive error. Also $b(n)\to\infty$
since each $B_i$ is finite, and $b(n)=o(\log_2 n)$, for example by
$b(x)\le\lceil x\rceil$ for $x\ge1$ followed by two logarithms for
large $n$. Thus $h(n)\sim\log_2n$ and $h(n)-\log_2n\to\infty$.
Stopping below two instead changes $b$ by at most one. For the natural
logarithm convention in the Formulation put $E_0=1,\ E_{i+1}=\exp(E_i)$.
Induction gives $B_i\le E_i\le B_{i+2}/2$, using
$\exp(u/2)\le2^{u-1}$ for $u\ge4$. For $n\ge3$, first reaching $(1,e]$
is the least $i$ with $n\le E_{i+1}$. The two counts differ by at most
three. These changes preserve the question with additive $O(1)$.
The explicit upper constant here uses KNT's convention.

## Premises

There is no consumed native L-claim, pending dependency, or batch order.
The two inequalities use only the deductions above and elementary graph
theory, linear algebra, probability and real analysis. In particular,
the spectral comparison in line 245 supplies no required external
implication. I checked both directions needed in the proof directly.

- Kotani and Sunada, [*Zeta Functions of Finite Graphs*](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms070102.pdf),
  J. Math. Sci. Univ. Tokyo 7 (2000), 7–25, accessed 2026-12-22 UTC.
  **Claims checked** in the supplied pp. 7–8. The setting is finite,
  connected, minimum degree at least two, with multiple edges and loops
  allowed. Theorem 1.1 gives
  $Z(u)=(1-u^2)^{\chi(X)}\det(I-u\mathcal A+u^2(\mathcal D-I))^{-1}$
  for the zeta function of prime closed geodesics modulo cyclic shift.
  Substitution $u=1/t$ gives the same quadratic matrix after scaling
  by $t^2$. The hypotheses on connectivity and minimum degree need not
  hold for $J$. This extract by itself cannot justify an invocation
  for arbitrary $J$. I did not review its proof.
- Coste and Zhu, [*Eigenvalues of the non-backtracking operator detached
  from the bulk*](https://arxiv.org/pdf/1907.05603v3), arXiv:1907.05603v3.
  **Claims checked** in the supplied p. 1 (1.1) and p. 3 (1.2). For the
  simple adjacency matrix the entry from $(i,j)$ to $(k,\ell)$ is one
  exactly for $j=k,\ i\ne\ell$ on directed edges. For a finite graph and
  complex $t$ with $t^2\ne1$ the determinant formula is
  $\det(B-tI)=(t^2-1)^{|E|-|V|}\det M(t)$. This would give the required
  singularity correspondence even for disconnected $J$ in the two ranges
  used. The proof of the cited formula was outside the excerpts.
- KNT [2], Bass, [*The Ihara–Selberg zeta function of a tree lattice*](https://doi.org/10.1142/S0129167X92000357)
  (1992), is **unread** beyond the bibliography and the attribution in
  Kotani–Sunada. No inference was taken from that paper. No earlier
  construction, claimed bound, historical attribution or website status
  serves as a mathematical premise. I checked the quantitative conclusions
  against the supplied formulation, without verifying the history of the
  problem or independent priority.

## Checklist

1. **Quantifiers and scope.** Satisfied. No almost-all inference, dropped
   exceptional set or density argument. The large-rank cutoff is absolute
   and the small ranks are covered in the transfer. The construction
   covers all $n\ge3$ and the divergence is a full limit.
2. **Circularity.** None found. The rank increases strictly and the
   prefix index decreases strictly. The supremum is bounded before it is
   used and the recurrence proceeds from a smaller rank threshold.
3. **Model and convention changes.** Satisfied. Parity projection,
   suppression, the direction of forest inclusion, the passage from
   closed walks to simple cycles and the outside-word count are justified.
   No convergence of a relaxed model substitutes for actual graphs.
   Classification of axiom or certificate extensions is inapplicable.
4. **Finite and statistical overreach.** None. Small graphs cover only
   their own orders. The probability bounds are exact inequalities on a
   finite uniform space, with the exceptional correlations retained.
   There are no sample or heuristic independence assumptions.
5. **Uniformity.** Satisfied. All error estimates depend only on rank
   under the stated witness bounds. The row error is uniform before
   summation and the iterated product stays bounded independently of $n$.
6. **Extremal conclusions.** Satisfied in excess edges. The minimum
   exists, the lower bound applies to every candidate and the upper
   bound has an explicit witness at each order. No exact optimal additive
   constant or attained auxiliary supremum is required.
7. **Consequences and composition.** Satisfied. Witness size, component
   count, rank, feasibility and all length intervals are checked above.
   The asymptotic, the proposed lower bound and the weaker divergence
   each follow. No unsupported component of the proof is needed.
8. **Computation.** Inapplicable. There are no numerical brackets, caps,
   experiments, executable checks or harness legs requiring failure tests.
9. **Reproduction.** Inapplicable. No rerun claims, generated results,
   cache-dependent gates or computational coverage statements occur.
10. **Source and verdict fidelity.** The supplied theorem and the local
    quantitative claim agree. The source comparison and its scope are
    recorded above. Prior verifier quotations are outside the subject.
    The verdict is written in full.

## Verdict and grading

**refutation-failed** for the supplied written proof of Theorem 1.1,
including Theorem 1.2, both bounds at every stated order and the
consequences for Problem 1016. This is a mathematical review of the
identified extracts. It gives no formal verification, independent review
of the full cited literature, grade or tier.
