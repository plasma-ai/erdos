---
name: problems/set_theory/E0595/claims/evidence/verify/whole_claim/report
title: "Problem 595 — independent review of the written proof"
desc: |
  The reviewer reported refutation-failed for the ZFC proof of Theorem 1 on
  countable covers by triangle-free graphs on 22 December 2026.
created: 2026-12-22T05:17:08Z
updated: 2026-12-22T05:17:08Z
---

# Problem 595 — independent review of the written proof

***

## Subject

**Reviewer.** Independent mathematical reviewer (GPT-6), in a fresh context with
no participation in the construction or use of the argument. The charge was to
refute the whole claim or identify an unsupported essential deduction.

**Freeze.** 2026-12-22 05:03:00 UTC. **Examination.** 2026-12-22 05:09:01 UTC.

- `wiki/problems/set_theory/E0595/_index.md`, Statement.
- `wiki/problems/set_theory/E0595/claims/2026_12_14_toktatop.md`, Claim.
-
  [*A candidate solution to Erdős problem 595*, draft 2, 15 December 2026](https://github.com/Toktatop/erdos-595/blob/349a97792b26a78e7a50122398dea03cb79250ec/Paper/Erdos595-toktatop.md),
  lines 9–10 and 25–285 in the supplied extraction, with the foundations
  paragraph limited to mathematical conventions. I examined Theorem 1 and
  sections 2–8 through the cover argument, including the partition theorem,
  Lemmas 2 and 3 and their applications.

**Scope.** Simple undirected graphs in ZFC, with arbitrary triangle-free
subgraphs covering edges. The additional local assertion in section 1 is
excluded. All independent derivations and the adversarial example are below.
There are no computational inputs, programs or rerun steps.

## Independence and reading

The permitted and actual read set was `subject.md` (frozen statement, claim
and source identification), `proof.md` (the whole supplied proof extraction,
lines 1–263) and `verification.md` (review contract). I used the fixed copies
only. They remained unchanged during my examination. The supplied identification
is my basis for relating them to the original paths and draft. I did not fetch
or compare an independent copy of the draft or inspect the live repository.

I had no author work product beyond the assigned text, prior collaboration,
sibling reviews, outside search results, or substantive communications about
the mathematics. I received no excluded material. This is a single written
proof review.

## Restatement

In ZFC there exist an infinite set $V$ and $E\subseteq [V]^2$ such that
every four-element subset of $V$ is missing at least one of its six edges,
and for every map $g:E\to\mathbb N$ some three distinct vertices have all
three edges in $E$ with the same $g$-value. Equivalently, every finite or
countably infinite collection of triangle-free subgraphs misses an edge,
even if the subgraphs overlap. The graph must be fixed before the coloring.
The problem imposes no upper bound on its size.

## Checklist

| Item | Finding |
| --- | --- |
| Quantifiers and scope | Satisfied. Every coloring is treated. No almost-all step, density exception, eventual bound or limiting quantifier. Empty fibers, end indices and limit stages are checked below. |
| Circularity | Satisfied. The arity induction starts with the decoding argument. The transfinite constructions have fixed set domains and explicit limit rules. Neither termination nor the desired graph property is used as a hypothesis. |
| Model and convention changes | Satisfied. No axiom extension or model classification is proposed. The projection to $H$ helps exclude four-cliques. The triangle argument uses actual edge witnesses in $G$. There is no relaxed or averaged system. |
| Finite and statistical overreach | Absent. The split and insertion cases exhaust all positions. No inference rests on finite sampling, probability, averaging, or independence of observations. |
| Uniformity | Satisfied. The order $I$ depends on the prescribed target, alphabet and arity. Trace bounds hold in all of $I$. The history and vector bounds apply to every stage and every selected star for the fixed $H$. No estimate is extrapolated from examples. |
| Extremal conclusions | No sharpness, optimum order, infimum or supremum is asserted. The strict chromatic lower bound is checked directly against all countable palettes. Least choices and first differences exist by well-ordering. |
| Consequences and composition | Satisfied. The inventory bounds, simultaneous choices, exact induced adjacency, later center, persistence of records, triangle, uncountability and both cover implications are verified below. No additional conditional premise is needed. |
| Computation | Inapplicable. There is no numerical approximation, capped enclosure, executable test, failure exit or test harness. Cardinal comparisons are deductions in ZFC. |
| Reproduction | Inapplicable. There is no rerun, coverage count, cached gate or code-dependent premise in the assigned proof. The example below is given explicitly. |
| Source and verdict fidelity | Satisfied within the extraction. The theorem gives the stated claim and answers the frozen question. No external ruling is quoted or relied on. Standing and prior verdicts are outside this read set. The mathematical verdict is written in full. |

## Partition theorem check

I tried to produce two different bounds $u,v$ whose sequences hit their
bounds but give the same record, exploiting the dependence of the recursion
on the unknown bound. Decode a putative record from left to right. At index
$i$, form the set of previously decoded entries whose bits are true.
The next entry is the least point greater than all members of that set with
the recorded test value for the decoded prefix. On an actual record the
bound itself is eligible, including at a limit, so every entry is at most
that bound. Thus this decoding works even after repetitions or a decrease.
The first false bit would reveal the bound exactly. If every bound had such
a bit, this would inject $I$ into $\mathcal P(J)\times A^J$, contrary to
its choice. A run with all bits true is increasing and stays below one
common $u$. This proves the equality of test values at every index. The
empty target is harmless. For an empty alphabet of test values with nonempty
target, no such test family exists.

For arity one the common value is the color of $u$. For the step from $n$
to $n+1$, choose $K$ for the original target and $n$, then choose the larger
order for tests with values in $C^{K^n}$. At $i$ use the vector of colors
on all increasing prefix $n$-tuples followed by the candidate point, padded
elsewhere. The nonempty palette allows arbitrary values on invalid inputs.
On the resulting increasing $f:K\to I$ define a coloring of increasing
$n$-tuples of indices by appending $u$ to their images. It is defined because
all images are below $u$. On any increasing $(n+1)$-tuple the value of this
coloring
on the first $n$ indices equals the original tuple color on all $n+1$
images, by precisely the test at the last index. The copy of the target
inside $K$ therefore maps to a homogeneous copy inside $I$. This proves
all four arities without a partition-calculus premise. A smaller palette
embeds in the prescribed one.

## Weakest steps and independent derivations

### 1. Forcing exactly the induced edges needed in Lemma 2

The danger is that choosing a mask to prescribe its neighbors changes
earlier colors, or that a homogeneous triple keeps extra edges of some
other color. I checked these two problems separately.

In sections 3–4, $A_i$ and $B_i$ use only earlier sets and the fixed
parameters. Products at limit stages are sets by replacement and power set.
Constant functions into the nonempty palette give members of $A_i$ and
$I$ is nonempty, so each $B_i$ is nonempty. The graph includes all allowed
earlier maps and masks before any edge coloring. Its layer rule is loop-free.
For fixed earlier $q_j$, the color profile of the candidate at $i$ has
one coordinate for **every** earlier mask in every earlier layer. Filling
nonedges with a default makes this a total map into $A_i$. If for every
profile $d$ some row $Y_d\subseteq I$ were forbidden among masks giving
$d$, the mask with sections $S_d=Y_d$ for all $d$ would violate the
prohibition at its own profile. Hence one profile $d_i$ permits every row.
Choosing it and setting $q_i(k)=(d_i,k)$ uses no later mask. These choices
can be made recursively, using a fixed well-order of the available choices.

A retained mask can now realize any desired subset of later indices as
its trace, even the empty set. For every retained vertex at $k>i$ the
query of this mask $S$ is at $(d_i,k)$. When the query succeeds the edge
color is $d_k(i)(S)$ independent of the vertex at $k$. It is important
that the profile at $k$ already covered $S$, even if $S$ is selected last.

Take $a=2^{\mathfrak c}$ and $b=2^a$. On a trace equal to any chosen
$a$ later indices, two colors coincide because $\mathfrak c<a$. This
gives a good triple with a witness bounded by $a$ on the *whole* order.
Fix one such bounded witness per good triple before the quadruple coloring.
The common color or the failure symbol and three bits give at most
$\mathfrak c$ choices. In the homogeneous copy of the successive $b$-sized
blocks, one good triple comes from a point of block 0 and a trace on
$a$ points of block 1. Extending it into block 2 excludes the failure
symbol. Every triple extends since there is always a later block, hence
all share one genuine color.

Fix the witness indexed by points of blocks 0, 2, 4. Each point in
block 1, 3 or 5 tests membership in that same trace by bit 1, 2 or 3,
respectively. A true bit would force $b$ distinct points into a set of
size at most $a$. This rules out each bit even for singular cardinals.
For an arbitrary triple $(i,j,k)$ a fourth point after $i$ other than
$j,k$ falls in exactly one of these three relative positions. The zero
bits exclude it. Earlier points are excluded by definition. Thus the
trace in the copy is exactly $\{j,k\}$.

For $t$ in block 2 let $J$ be the points of the copy below $t$. All
ordered pairs $i<j$ from $J$ give vertices $v_{ij}$ with trace in the
copy $\{j,t\}$. Distinct first indices give different layers, and distinct
second indices for a fixed first index give different traces. Between
layers $i<k<t$ the only possible and necessary adjacency of $v_{ij}$
to $v_{k\ell}$ is $k=j$. Equal layers have no edges. Every such edge
and every edge to a retained vertex in layer $t$ has the common color.
The earliest vertex of a triangle would need two neighbors in the same
later layer, which cannot be adjacent. Finally, a proper coloring from
a countable set $D$ would attach to each $i$ the subset of $D$ used on
pairs starting at $i$. For $i<j$ the color of $v_{ij}$ lies in the first
subset and is forbidden in the second, even when that subset is empty.
This would encode $J$ by at most $\mathfrak c$ subsets, whereas block 0
alone has size $b$. This checks all of Lemma 2, including that the one
center is later than every member of the induced graph.

### 2. Surviving all refinements in Lemma 3

I tried to empty a chosen history at a limit, or to give a point no
index in a round because its history was visited before it was selected.
Nested nonempty arbitrary cells could indeed have empty intersection.
The proof needs a different assertion, which can be seen by following
the cylinders first.

Write $P=V(H)$ and $\eta=|P|$, infinite since there are infinitely many nonempty
layers, $\tau=2^\eta$ and $\kappa=\tau^+$. Any descending family of at
most $\tau$ prefix cylinders has compatible prefixes. The union of their
domains is an ordinal of cardinality at most $\tau\cdot\tau=\tau$, hence
below $\kappa$. Extending that union of prefixes by zeros yields a point,
and all extensions form exactly the intersection. This uses no regularity
of $\tau$.

Negating the lemma supplies, for every current cylinder $E$ and every
$U\subseteq E$, a smaller or equal cylinder $F$ and a map on $U\cap F$
whose nonempty fibers each lose a record from $\mathcal R(U)$, by
monotonicity. Empty domains are allowed. This is a set of choices.
At round $\alpha<\eta^+$ every earlier index of a surviving point is
defined on the present cylinder. Enumerate all possible histories, even
those not present. They number at most
$(2^\eta)^{|\alpha|}\le 2^{\eta\cdot\eta}=\tau$, including the one
empty history at zero. There are at most $\tau$ visits in cardinality
over all rounds since $\eta^+\le\tau$. No bound by $\tau$ on the ordinal
order type of the visits is needed.

At each visit use $U$ equal to the current points of the given history
and shrink the *entire* cylinder to $F$. Histories depend solely on past
rounds. Thus a point left at round end was present at its unique matching
visit and in that visit's output cylinder. It is in the domain of the
assigned map there, giving a well-defined new index. Intersections within
and between rounds, including the last intersection, use the prefix
bound just proved. No choice of a permanent history was necessary.

Take one final point $p$. For each round let $U_\alpha$ denote the set
visited for its history, and $Y_\alpha$ the associated fiber containing
$p$. For $\alpha<\beta$, every point of $U_\beta$ survived round $\alpha$
and has the same full history as $p$ through its new index in that round.
It therefore belonged to $Y_\alpha$. Consequently

$$
 \mathcal R(Y_\beta)\subsetneq\mathcal R(U_\beta)
 \subseteq\mathcal R(Y_\alpha)\subsetneq\mathcal R(U_\alpha).
$$

The differences $\mathcal R(U_\alpha)\setminus\mathcal R(Y_\alpha)$
are pairwise disjoint and nonempty. Taking their least members in a
well-order would give $\eta^+$ distinct records in a universe of size
at most $\eta$. This proves the full simultaneous quantifier over
subcylinders and maps. In particular an empty intersection of $W$ with
any such subcylinder would make the empty map a counterexample.

### 3. A fixed four-clique-free graph and an actual triangle

The set of legal stars is nonempty because the neighbor set can be
empty. It has size at most $\eta\,2^\eta=\tau$. For their set $T$,
$|\kappa\times T|=\kappa$. A bijection assigns $\kappa$ coordinates to
each star, necessarily unbounded since a bounded subset of $\kappa$ has
size at most $\tau$. The graph on $P\times 2^\kappa$ is now fixed,
simple, and infinite. The first differing coordinate orients each edge
uniquely. Equal sequences cannot give an edge.

The projection to $H$ is injective on cliques because every edge projects
to an edge and $H$ has no loops. At the first nonconstant coordinate of
four sequences in a clique, both bit classes are nonempty. All cross
pairs first differ there, so all vertices with bit one have the very
same projection. This excludes splits with two or three ones. With a single
vertex on the one side, the other three project to a triangle in the star's
neighbor set, impossible by the definition of a legal star. The induced
triangle-freeness checked in step 1 makes its selected star legal.

For any $g$, the record of an oriented edge retains its two ordered
projections and its natural-number color. Requiring both sequences in
the argument set is monotone and uses at most
$\eta\cdot\eta\cdot\aleph_0=\eta$ distinct records. Apply step 2 before
choosing the star or the map of spoke colors. For every edge in $H$ use
the set $D(i,j)$ of colors recorded in $W$ with projections in **layer
order** $i<j$. There are at most $\mathfrak c$ such subsets, including
the possible empty set, so they admit a common injective encoding in
the alphabet of step 1. Ties in the order are immaterial since there
are no edges within layers. The output $S,z$ has $i<z$ for all $i\in S$,
and $D(i,j)=D(i,z)$ for each ordered edge $i<j$ in $S$. No reversal of
a record is assumed.

The star $(z,S)$ occurs at some $\xi$ after the prefix of $B$. Extending
both sides identically up to $\xi$ and using opposite bits there gives
two subcylinders, since $\xi+1<\kappa$. Fix $r$ on the one side in $W$.
Every point on the zero side gives a spoke from each $i\in S$ to the
same $w=(z,r)$. The full vector of colors has at most
$\aleph_0^{|S|}\le(2^{\aleph_0})^\eta=2^\eta$ possibilities. Thus its
injective encoding is an allowed map on the zero side in $W$. Step 2
gives a nonempty fiber $Y$ with all the records of $W$.

Let $d_i$ be the now constant spoke color for $i$ on $Y$. Any point of
$Y$ paired with $r$ shows $d_i\in D(i,z)$, so the common set is nonempty.
These $d_i$ cannot be a proper coloring of $H[S]$. On some edge $i<j$
they coincide at $d$. Then $(i,j,d)$ is a record in $W$, hence in $Y$.
Its witness gives two distinct left sequences $p,q$ with a color-$d$
edge between $(i,p)$ and $(j,q)$. Both have color-$d$ spokes to $w$.
The right sequence differs from both left ones. This is a triangle of
three distinct vertices for the original coloring.

## Strongest attack

I tried to realize the common color sets using incompatible witnesses.
Equality of the color sets alone can fail to force a monochromatic
triangle even under the first-difference rule of section 7.

Take adjacent $i<j$ in the shift graph and its later center $z$. Choose
three increasing coordinates carrying, in order, the legal stars
$(z,\{i,j\})$, $(z,\varnothing)$ and $(j,\{i\})$. Use five sequences
zero elsewhere with bits on these three coordinates

$$
 A=\{000,001\},\qquad A'=\{010,011\},\qquad r=100.
$$

Within these five sequences the only base edges go from $i$ to $j$
within each of $A,A'$. The empty star separates the two pairs. All
spokes go to $(z,r)$. Give the base edge in $A$ color 1 and all its
side's spokes color 0. Give the base edge in $A'$ color 0 and its
side's spokes color 1. All three ordered pairs $(i,j),(i,z),(j,z)$
now have color set $\{0,1\}$ on the five sequences, yet neither triangle
is monochromatic. These choices can be extended arbitrarily off the
five sequences.

This attack fails against the actual proof. In the left subcylinder the
two cells for the spoke vectors on $\{i,j\}$ both lose a base record, so the
five
sequences cannot serve as the $W$ of Lemma 3 for that split. Even with
additional witnesses, for the selected $W$ one whole vector cell must
retain *every* ordered base record. The common spoke color chosen on
an adjacent pair in that cell must therefore occur on a base edge
inside the same cell.

## Application to the question

Index a countable cover by natural numbers, padding with edgeless
subgraphs if needed. Each edge has a least covering index. The triangle
proved above for that coloring lies in a single covering subgraph,
contradicting triangle-freeness. Conversely the color classes of a
triangle-avoiding edge coloring, each given the full vertex set, would
be triangle-free graphs with union $G$. Spanning the subgraphs adds only
isolated vertices and resolves any difference between edge coverage and
graph union. On a countable vertex set the edges themselves are countable
and could have distinct colors. Thus the constructed graph is necessarily
uncountable and gives an affirmative answer to the frozen Statement.

## Premises and reading limits

- **Native claims.** None is consumed in the statement, proof or
  consequences. The two repository excerpts identify the target. There
  is no standing row to check, pending dependency or batch order.
- **Foundations.** I take ordinary ZFC as specified in the draft's
  section 2, Foundations, and in the frozen subject. Choice well-orders
  the sets, selects witnesses and supplies cardinal comparisons.
  Transfinite recursion with a set well-order and a rule determined
  by earlier data supplies the sequences, layers, profiles and nested
  rounds. Cantor's strict inequality $|A|<|\mathcal P(A)|$ gives the
  larger orders, the two strict block bounds and $\eta^+\le 2^\eta$.
  Infinite cardinal multiplication $\lambda\cdot\lambda=\lambda$ for
  infinite $\lambda$, together with coding functions of two variables
  on the product, gives the counts displayed above. These are ordinary
  foundational facts taken as given. I checked their uses and did not
  reconstruct ZFC's underlying recursion or cardinal arithmetic theorems.
  No continuum hypothesis, regularity of either power-set cardinal, or
  large-cardinal hypothesis is used.
- **Draft.** Proof verified in the assigned reading copy for the entirety
  of Theorem 1 in scope, including section 2, the row argument and
  Lemma 2 in sections 3–5, Lemma 3 in section 6 and the construction and
  consequences in sections 7–8. Citation [3] in section 2 is unread
  background. No assertion from it or another outside paper is required.
  No other draft sections, formal proof or publication status were
  examined.

## Verdict and grading

**refutation-failed** for the frozen written proof of Theorem 1 and its
affirmative answer to Problem 595 under the stated conventions. I found
no missing essential premise or unresolved inference. This verdict is
limited to the supplied proof and excludes the additional local assertion.
Independent grading remains for a distinct grader.
