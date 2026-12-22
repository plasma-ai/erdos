---
name: extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/evidence/verify/statement_fidelity/report
title: "Problem 81 statement fidelity review"
desc: |
  Review for Problem 81. The main estimate applies at every order. The exact
  extremal formula holds eventually.
created: 2026-12-22T03:16:34Z
updated: 2026-12-22T03:16:34Z
---

# Problem 81 statement fidelity review

***

## Subject and independence

I examined the statements on 2026-12-22 at 02:52–02:56 UTC as an independent
mathematical reviewer (GPT-6). The subject was frozen on 2026-12-22 at
02:51:16 UTC. I worked in a fresh context, had no part in constructing the
statements, and had no previous work relying on them. I received no outside
mathematical guidance, author advocacy or other verdicts. I made no external
searches. I read the supplied frozen copies unchanged.

The allowed and actual read set was `verification.md` (the review rules in
`docs/verification.md`), `subject.md` (the target list and excerpts below)
and `Challenge.lean` (the supplied copy of `PaperIVChallenge.lean` for
registry entry `PALOMAR-2026-11-01-000021-v2`). I compared these excerpts.

- `wiki/problems/extremal_graph_theory/E0081/_index.md`, lines 23–25,
- `wiki/problems/extremal_graph_theory/E0081/claims/2026_09_22_traverso.md`,
  lines 56–65 and 146–178,
- `library/extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/corollary_4_2.md`,
  lines 17–24, and `theorem_4_1.md` in that directory, lines 17–20.

I tried to refute the correspondence of each of the 21 declarations in
`ErdosPaperIV` with the supplied claims, including whether the stated
conclusion suffices for the problem. Each verdict below concerns that
correspondence alone. The challenge supplies statement placeholders. I did
not examine proofs, builds, or a separate version of the preprint. Where the
excerpt gives a short description, I report the exact scope of the target.
The excerpt alone cannot certify unstated details of a numbered paper result.

## Answer and conventions

**Theorem A gives a full affirmative answer to Problem 81.** The claim and
Corollary 4.2 specify an upper bound for the number of cliques. Reading the
question as a two-sided asymptotic for each graph would fail on edgeless
graphs. Theorem B also gives the eventual exact maximum. The other targets
have separate scopes and are unnecessary for this implication.

I used the ordinary meanings of the imported finite graph, arithmetic,
order and asymptotic notions. The following checks apply to every declaration
using the corresponding definitions.

- **Graphs and cycles, lines 92–94.** Relabelling a finite simple graph on
  $n$ vertices by $\mathrm{Fin}(n)$ preserves edges, cycles and partitions.
  Decidable adjacency imposes no mathematical restriction on finite graphs.
  A cycle is simple apart from the closing vertex. A supporting adjacency
  absent from its unordered edge list joins distinct nonconsecutive vertices,
  even across the closing edge. Thus a failure at length at least four
  is precisely an induced cycle forbidden by the question. Conversely, an
  induced cycle in cyclic order supplies a failing walk. A chorded square
  passes this test, while the bare square fails. The test does not exclude
  triangles or impose connectedness.
- **Partitions and minima, lines 103–128 and 209–216.** Removing diagonals
  from unordered pairs gives exactly the edges in each clique. Pairwise
  disjointness and union equality partition the edges exactly once. Pieces
  may share a vertex. No nonempty edge block can occur twice, and omitting
  empty blocks never raises a minimum. Single edges always give a feasible
  partition of order at most four, including the empty family when there
  are no edges. Both minima exist. Each equality predicate requires a lower
  bound and attainment in the appropriate family. The order restriction
  counts vertices per piece, and the size counts pieces.
- **Rooted defect, lines 286–299.** Write $D_s(G)$ for the condition that for
  every $U$ and every clique $R\subseteq U$, including the empty clique,
  whenever $U\setminus R$ is nonempty there is a vertex there whose
  neighbours in $U$ contain a clique missing at most $s$ of those neighbours.
  The subset requirement and cardinal inequality give exactly this omission
  count. The test includes neighbours in the root and allows an empty
  neighbourhood. It requires no preselected elimination order or chordality
  hypothesis.

## Declarations and attempted refutations

Names below are relative to `ErdosPaperIV`. Line numbers refer to
`PaperIVChallenge.lean`. All graph orders and defect parameters are natural
numbers. Write $M(n)=\lfloor n(n+1)/6\rfloor$.

### The problem and sharpness

1. **`theorem_A` (437–439) — refutation-failed.** One natural $b$ precedes
   every order and every chordal graph. The witness gives
   $\operatorname{cp}(G)\le c_4(G)\le M(n)+b\le n^2/6+n/6+b$.
   Natural division floors the whole product. For $n\ge1$ the last two
   terms are at most $(1/6+b)n$, uniformly in the graph. At $n=0$ the
   empty partition suffices. This recovers the full Corollary 4.2 chain,
   even though only the witness bound is written in the declaration.

2. **`theorem_B` (446–453) — refutation-failed.** One $N$ works at every
   $n\ge N$. All chordal graphs have $c_4\le M(n)$, and at each such
   order a chordal witness has a partition of order at most four and size
   $M(n)$. The attempted loophole was a cheaper partition with a large
   clique. The witness is compared with *every* partition. Thus both
   minima equal $M(n)$ on it, and both maxima over the class equal $M(n)$.
   The upper half implies the conclusion of the conditional Theorem 4.1
   even without its two inputs. This implication says nothing about the
   truth of those inputs.

3. **`quadratic_constant_isLeast` (459–463) — refutation-failed.** For
   unrestricted partitions the admissible rational coefficients $c$ admit
   one rational $C$ and threshold $N$ with size at most $cn^2+Cn$ for all
   chordal graphs of orders $n\ge N$. Leastness includes membership of
   $1/6$. A smaller real coefficient with any real linear constant would
   work also after increasing the coefficient to a rational still below
   $1/6$ and increasing the linear constant to a rational. Thus restricting
   the scalars does not miss a better real bound.

### Mixed rounding and chordal stability

4. **`theorem_3_1` (468, 225–275) — refutation-failed.** For each rational
   $\varepsilon>0$ there is one threshold for every graph and every
   nonnegative rational mixed packing of triangles and $K_4$ with unit edge
   capacities. An edge-disjoint packing of such cliques achieves gain at
   least the fractional gain minus
   $\varepsilon n^2$. The gains are $3-1=2$ and $6-1=5$, the savings
   against single edges. Weights on other sets are unconstrained above
   but enter neither sum. Shared vertices are allowed. The conclusion
   controls total gain in one direction, with no demand to preserve the
   support of the weights. The rational-to-real check below applies.

For lines 476–513, put $p=|R|$, $B(n,p)=p(n-p)-\binom p2$, $u$ equal to
the number of outside edges and $v$ equal to the number of missing cross
edges. Lines 138–194 count each missing cross edge once, from its root
endpoint. For a clique root the symmetric difference from the complete
split graph on that root has size $u+v$. No internal root edits are needed.

5. **`theorem_6_1` (476–489) — refutation-failed.** Uniformly for all
   sufficiently large chordal graphs and $0\le\delta\le n^2/(4\cdot10^{16})$,
   assume $c_4\ge M(n)-\delta$. Some clique root has $2\le p\le n-p$,
   $B\le M(n)$,
   $117u/1825+12687v/20000\le\delta$,
   $M(n)-B+u/16+v/2\le\delta$ and edit distance at most $16\delta$.
   The last bound also follows by dropping the nonnegative gap in the
   second inequality. The definition of $\gamma$ uses rational division.
   For real $\delta$ the same premise holds at $\lfloor\delta\rfloor$
   because the partition sizes and $M(n)$ are integers. This handles both
   endpoints without increasing the window.

6. **`corollary_6_1a` (496–513) — refutation-failed.** Under the same
   hypotheses one root satisfies every bound in item 5 and works for all
   partitions of size at most $M(n)+\tau$. At most $\tau+48\delta$ pieces
   fail to have exactly one outside and one or two root vertices. The root
   is chosen before the partition and slack. Only the premise restricts
   piece order. For real slack one can apply the rational statement at
   $\tau'=|Q|-M(n)\le\tau$, even for negative slack, using the same root.

7. **`identity_6_7b` (519–523) — refutation-failed.** For every finite graph,
   clique root and partition, sum
   $1+\binom a2+3\binom b2-ab$ with $a,b$ the root and outside counts of
   each piece. The three edge sums are $\binom p2$, $u$ and $p(n-p)-v$,
   respectively, by exact partition and root completeness. The result is
   $|Q|-B(n,p)+v+3u$. The sign on the missing edges is positive. This
   count also works with empty or full root and needs no order bound.
   The baseline here is a signed expression. For a full root with
   $n\ge2$ it is negative, so the descriptive comment at lines 136–137
   about a partition size requires a suitable core range. The identity
   uses only the expression.

8. **`corollary_6_2` (529–533) — refutation-failed.** Eventually, within
   chordal graphs, $\operatorname{cp}=M(n)$, $c_4=M(n)$ and being a
   complete split graph with optimal core are pairwise equivalent. Both
   directions are present. A split graph of this form is chordal since a
   long cycle has nonconsecutive core vertices. In particular a four-cycle
   with just two core vertices alternates. The integer check below confirms
   both optimal sizes in the tied case. The existential core includes
   every relabelling.

### Fixed defect and the distance obstruction

Write $Q_s(n)=M(n+s)-\binom{s+1}2$ and $A_s=2\cdot10^{41}(s+1)^8$.
A template partitions the vertices into $C,D,H$ with $|D|=s$, makes $C$
complete, joins all of $C\cup D$ to $H$, and has no further edges.
An optimal template requires $|C|+s$ nearest to $(2(n+s)+1)/6$.
The checks of these definitions are below.

9. **`theorem_C` (542–548) — refutation-failed.** For each fixed $s$, at
   every sufficiently large order, all $D_s$ graphs have $c_4\le Q_s(n)$.
   At each such order some $D_s$ graph attains $Q_s(n)$ with a partition
   of order at most four that is optimal among unrestricted partitions.
   This is exact sharpness for both minima. The threshold may depend on
   $s$, and the class uses defect at most $s$, with no extra restriction.

10. **`theorem_C_prime` (558–572) — refutation-failed.** For each $s$ some
    $N$ and positive rational $\gamma$ work for all $n\ge N$, all $D_s$
    graphs and real $0\le\delta\le\gamma n^2$ with $c_4\ge Q_s(n)-\delta$.
    One partition $C,D,H$ has $C$ a clique in the graph, $|D|=s$ and
    $2\le|C|\le|H|$. Its template costs at most $A_s\delta$ edits. The
    gap from $Q_s(n)$ down to its baseline lies in $[0,(1+4A_s)\delta]$.
    For every real $\tau$ and every partition of size at most $Q_s(n)+\tau$,
    at most $L=\tau+(1+7A_s)\delta$ pieces are noncanonical and they
    contain at most $10L$ edges. Lines 339–347 allow exactly cross edges
    and $C,C,H$ triangles as canonical pieces. Edge mass adds actual
    binomial counts over disjoint pieces, including pieces larger than
    four. Neither the root nor the constants may vary with the partition.

11. **`corollary_6_3` (578–586) — refutation-failed.** Under item 10's
    hypotheses with existential thresholds, a possibly different optimal
    template on the same vertices is within
    $A_s\delta+n\sqrt{(1+4A_s)\delta}$ edits. The square root is real
    with nonnegative argument. A common range with item 10 follows by
    taking the larger threshold and smaller positive window. No requirement
    identifies the optimal template with the original stability root.

12. **`corollary_6_3_equality` (591–595) — refutation-failed.** For each $s$
    and all sufficiently large orders in $D_s$, the two minimum equalities
    with $Q_s(n)$ and optimal template membership are equivalent. The test
    in lines 354–357 requires exact graph equality and disjoint covering
    parts. The template check below rules out a classification naming
    graphs outside the class.

13. **`proposition_6_3a` (602–612) — refutation-failed.** At every
    $n+s=3q$, $q\ge2s+2$, $1\le d\le q/2$, one $D_s$ graph has both
    minima $Q_s(n)-\Delta$, $\Delta=d^2+\binom d2$, and distance from
    every optimal template at least both $nd/4$ and $n\sqrt\Delta/8$.
    The size equality adds the deficit back, excluding truncation.
    Multiplication by four avoids rounding the distance. Templates exist
    with part sizes $q-s,s,2q-s$. For fixed $s$, take $q=m^2$, $d=m$
    with $m$ large. Then $\Delta=o(n^2)$ and
    $A_s\Delta=o(n\sqrt\Delta)$. The examples reach the square-root
    scale inside every fixed positive window. They do not establish an
    optimal constant.

14. **`proposition_6_3a_deficit_one` (619–626) — refutation-failed.** For
    every $s,A,N$ there is an order $n\ge N$ and a $D_s$ graph with both
    minima $Q_s(n)-1$ at distance strictly greater than $A$ from every
    optimal template. Take $N$ large enough for templates to exist at all
    eligible orders and $A$ above any proposed real linear coefficient.
    Thus a bound proportional to the deficit alone fails even at deficit
    one. This is an arbitrarily large order assertion.

### Uniform bounds, sequences and the annex

15. **`proposition_6_4` (634–638) — refutation-failed.** At every order
    with $s\le n$ and $D_s(G)$, write $w$ for a greatest fractional mixed
    gain. Then $F_4=|E|-w\le M(n-s)+ns$, with $\binom{s+1}2$ subtracted
    from the right side if $4s\le n$. The subtraction is rational and
    $n-s$ is nonnegative. The strongest concern was that the greatest
    gain hypothesis could be empty. The compactness and rationality check
    below rules this out, including graphs with no items.

16. **`proposition_6_4_integral` (644–651) — refutation-failed.** For each
    positive rational $\varepsilon$ one $N$ works for all $n\ge N$ and
    all $s$. Under $D_s$ the two respective ranges of item 15 give actual
    partitions of order at most four with the corresponding bounds increased
    by $\varepsilon n^2$. At $4s=n$ the stronger branch applies, and its
    witness also satisfies the weaker inequality. A smaller positive
    rational tolerance suffices for a real one. Neither declaration needs
    $M$ at a negative order. Beyond $s=n$ the basic bound would in any
    case be trivial with a nonnegative extension of $M$, since $ns>|E|$
    for $n>0$.

17. **`theorem_6_5_partition_bound` (657–664) — refutation-failed.** For
    any sequence of graphs of orders $n_i\to\infty$ with $D_{s_i}$ and
    $s_i=o(n_i)$, there are partitions of order at most four at every
    index with $(|Q_i|-n_i^2/6)_+=o(n_i^2)$. The positive part gives
    exactly an upper bound. Requiring the signed difference to be little
    $o$ would exclude edgeless graphs. Orders need not increase strictly.

18. **`theorem_6_5_stability` (673–691) — refutation-failed.** In item 17's
    setting, additionally assume eventually $c_4\ge n_i^2/6-\delta_i$
    with rational $\delta_i=o(n_i^2)$. There are clique roots $R_i$ of
    size $n_i/3+o(n_i)$ with $u_i+v_i=o(n_i^2)$ and nonnegative rational
    $e_i=o(n_i^2)$. At each index the same root and error work for every
    partition of size at most $M(n_i)+\tau$, giving at most $\tau+e_i$
    noncanonical pieces carrying at most $10(\tau+e_i)$ edges. Real
    deficits can be rounded up with error below one. The exact slack
    argument in item 6 covers real $\tau$. The all-index conclusions
    permit a finite initial segment with empty roots and errors as large
    as $M(n_i)+|E_i|$. Eventual near-extremality is essential here.

19. **`corollary_6_6` (697–700) — refutation-failed.** For every $n,S$
    with $n\ge T(P(S))$ and every $s\le S$, each $D_s$ graph of order
    $n$ has $c_4\le Q_s(n)$. Lines 377–394 start $T$ at one and iterate
    $x\mapsto 2^x$. The height is $c_T(S+1)^{1680}$, where
    $c_T=h+c_{\rm far}+841780$ and lines 382–388 give explicit positive
    integer expressions for $h$ and $c_{\rm far}$. Thus the threshold is finite
    and independent of the graph. The target asserts the upper bound
    alone at this explicit threshold.

20. **`corollary_6_6_sMax` (705–709) — refutation-failed.** For
    $n\ge T(P(0))$, the greatest eligible $S\le n$ itself satisfies the
    tower inequality and every $s\le S$ enjoys the preceding upper bound.
    The premise makes zero eligible, excluding an empty-search default.
    Since $T(j)\ge j+1$ by induction and $P(S)\ge S+1$, no eligible
    $S$ is missed by stopping at $n$. The conclusion includes equality
    at the threshold.

21. **`chordal_gap_linear_cliqueFree` (716–719) — refutation-failed.**
    For every natural $d$ and finite chordal graph without a $(d+2)$-clique,
    every rational fractional triangle packing has weight at most
    $\nu_3(G)+(10+d/2)n$. The division is rational even for odd $d$.
    Lines 406–429 restrict nonzero weights to triangles, making nonedge
    capacities automatic. The empty integral packing exists, and every
    integral packing uses three distinct edges per triangle. Its possible
    cardinalities form a nonempty finite set, so the natural supremum is
    attained. The fractional check below transfers the bound to the
    fractional packing number. At $d=0$ the graph has no edges and both
    packing values vanish.

## Weakest interfaces and strongest attacks

**Rational optimization.** I tried to separate an unattained or irrational
optimum from the rational inputs in items 4, 15 and 21. Project to the
finitely many actual items. Every weight there is bounded by one through
any edge of its item. Zero is feasible and the real feasible set is
compact. The gain is linear. Among its maximizers choose one with maximal
rank of active constraints. If these fail to span, move in a nonzero
direction annihilating them. Small moves of either sign are feasible,
so the objective is constant along that direction. Boundedness forces
a new independent tight constraint at an endpoint, contradicting maximal
rank. Full rank gives a rational solution by linear elimination. With no
items the maximum is zero. Extending by zero elsewhere gives the required
packing. Thus the rational maximum dominates every real input. For rounding,
use this maximum and a smaller positive rational tolerance. To interpret
$F_4$, fill each edge's residual capacity with its own two-vertex clique.
The total weight is $|E|$ minus the gain, and deleting those two-vertex
weights reverses the conversion for an exact fractional edge partition.

**Integer optima and truncation.** A wrong tie rule could remove an entire
family from items 8 and 11–14. The identity
$$
24 B(m,p)=(2m+1)^2-(6p-2m-1)^2
$$
gives nearest integers to $(2m+1)/6$. For $m=3k,3k+1,3k+2$ these are
respectively $k$, both $k,k+1$, and $k+1$. Substitution gives $M(m)$
in every case. Both `OptimalCore` and the signed absolute value test
`NearestCore` include the tie. With $p=|C|+s$, the template baseline
$p(n-p)-\binom{p-s}2$ equals $B(n+s,p)-\binom{s+1}2$.
The root size inequality $|C|\le |H|$ prevents natural subtraction from
truncating that baseline. For $n\ge s$, the untruncated target is at
least $M(2s)-\binom{s+1}2=\lfloor s(s-1)/6\rfloor\ge0$.
Every fixed-$s$ eventual claim can take $N\ge s$, the tower enforces
this range, and the finite displacement hypotheses imply it directly.

**Template membership and quantifiers.** Optimal templates exist for all
large $n$ at fixed $s$ since the nearest $p$ then lies between $s$ and $n$.
For any template and test $U,R$ in $D_s$, if a host in $U$ lies outside
$R$, its neighbours in $U$ become a clique on dropping at most the $s$
vertices of $D$. Otherwise $U\cap H\subseteq R$ has at most one vertex,
so every available vertex of $C$ or $D$ has a clique neighbourhood in
$U$. Thus the classification and comparison use genuine members of the
defect class. The distance obstruction quantifies over every labelled
optimal template, including all choices of the vertex sets. Its lower bound
cannot be evaded by relabelling.

## Checklist, premises and limits

The numbered findings give the individual scope, convention, extremum and
consequence checks. The following checklist applies across those findings.

- **Quantifiers and scope.** No exceptional graph family is discarded.
  Eventual, all-order and sequence statements are distinguished above.
  In particular the stability summaries require their near-extremal
  premises and large orders. At $n=2$, $K_2$ has $c_4=M(2)=1$ but
  cannot have a root with $2\le p\le n-p$. An all-order reading of
  item 5 would be false.
- **Circularity.** No reviewed theorem was assumed to justify its own
  meaning. The challenge statements are the objects of comparison.
  Proof induction and termination checks are outside this review.
- **Models and conventions.** Exact edge partition, signed versus natural
  subtraction, support of fractional packings, real versus rational
  parameters and labelled templates were checked above. No averaged model
  replaces a partition.
- **Finite and statistical overreach.** Inapplicable. Boundary examples
  test interpretations. No sample or finite sweep establishes a universal
  claim.
- **Uniformity.** Items 1–6, 9–12 and 16–20 distinguish absolute constants,
  fixed-parameter thresholds, tolerance dependence and a single root for
  all relevant partitions. No optimality of the auxiliary constants or
  thresholds is asserted.
- **Extremal conclusions.** Items 2–3, 8–9, 12–15 and 21 check attainment,
  comparison families, exact gains, distances and minima in the stated
  units. The real coefficient and rational optimization arguments exclude
  a gap caused by the scalar domains.
- **Consequences and composition.** The implication to Problem 81 uses
  item 1 alone. Item 2 independently supplies the eventual bound and
  sharpness. The conditional note is a comparison text. Neither of its
  inputs is consumed or certified. No local theorem or external paper
  result serves as a proof premise here.
- **Computation.** Inapplicable. The arithmetic and interface checks are
  given directly above. No numerical stopping rule or executable test
  contributes evidence.
- **Reproduction.** Inapplicable. No run, cached output or claimed test
  coverage enters the findings.
- **Source and verdict fidelity.** All 21 target names occur once in the
  declaration review. The only source claims assessed are the supplied
  excerpts. The short descriptions of supplementary results do not give
  independent formulas for every constant or definition. The verdicts
  concern what the displayed statements entail under their stated
  conventions. They imply no conclusion about proof correctness, archive
  provenance, or agreement with unseen paper text.
