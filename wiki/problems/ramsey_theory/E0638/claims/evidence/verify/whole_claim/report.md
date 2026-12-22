---
name: problems/ramsey_theory/E0638/claims/evidence/verify/whole_claim/report
title: "Problem 638 — adversarial review of the written proof"
desc: |
  The 22 December 2026 review of both parts of Saturnino's Main Theorem 1
  and its application to Problem 638 returned refutation-failed.
created: 2026-12-22T03:32:00Z
updated: 2026-12-22T03:32:00Z
---

# Problem 638 — adversarial review of the written proof

***

## Subject and independence

**Examination.** 2026-12-22 UTC. The subject was frozen at
2026-12-22T03:23:53Z. I was the independent mathematical reviewer (GPT-6),
charged to refute both parts of Main Theorem 1 and the application to
Problem 638. I examined simple graphs, ordinary triangles, ordinary subgraphs
with isolated vertices allowed, and separately the finite induced age. The
independent derivations and attacks are below. This is a written proof with
no computational input, code or rerun dependency.

**Reading boundary.** I received the assignment in a fresh context. I had
no role in constructing the proof, claim or extraction and had not used the
claim in earlier work. My mathematical reading was confined to the supplied
frozen packet. I read all of `subject.md`, the review rules in
`verification.md`, the full text and rendered pages of `proof.pdf` (pp. 1–11,
§§1–9 and references) and all three source images
`premises/girao_hancock_1.png`, `premises/girao_hancock_2.png` and
`premises/girao_hancock_3.png`. The Tychonov statement is in `subject.md`.
The supplied subject stayed unchanged. I saw no author work notes, advocacy,
other review or grade, standing text, search results or communications about
the merits. I did not consult a checkout or follow external links.

**Frozen sources.** These paths and sections identify the text in the
extraction.

- `wiki/problems/ramsey_theory/E0638/_index.md`, lines 26–41 and 71–88,
  both Statements and Formulation.
- `wiki/problems/ramsey_theory/E0638/claims/2026_04_26_saturnino.md`,
  Claim and Scope excerpts from lines 31–38 and 60–64.
- Under
  `library/ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/`,
  `main_theorem_1.md` lines 21–50, `theorem_2.md` lines 18–35,
  `lemma_4.md` lines 16–23 and `proposition_9.md` lines 16–23.
  The packet identifies the edition via that directory's `_index.md`.
  The proof examined was Brian Saturnino, *A counterexample to a hereditary
  triangle Ramsey compactness problem*, [post 5918](https://www.erdosproblems.com/forum/thread/638#post-5918),
  revision of 26 April 2026 at 20:08. The supplied PDF is the basis for
  the proof review. I did not independently check its posting history.

## Restatement

For each choice of relation $R$ (ordinary subgraph or induced subgraph)
there exists a fixed isomorphism-closed class $S_R$ of finite simple graphs,
closed under $R$, satisfying both of the following.

1. For each positive integer $n$ there exists $W\in S_R$ such that every
   function $E(W)\to[n]$ is constant on the three edges of some triangle.
2. For **every** infinite cardinal $\kappa$ and **every** simple graph $G$
   of any order whose finite $R$-subgraphs all have types in $S_R$, there
   exists a function $E(G)\to\kappa$ constant on no triangle.

The palette may have unused colors. The second assertion rules out even
one successful infinite palette for this class. Only the age and closure
change in the induced assertion. The target on edges stays the same.

## Premises and dependencies

I found no native claim or standing row used as a premise, no pending
promotion, and no batch dependency. The source result pages state parts of
the argument under review. I checked them against the printed proof. I use
ordinary classical set theory with choice and set-sized graphs. The two
external interfaces are as follows.

- **Sparse Ramsey theorem — claims checked.** Girão and Hancock,
  [*Two Ramsey problems in blowups of graphs*](https://doi.org/10.1016/j.ejc.2024.103984),
  *European Journal of Combinatorics* 120 (2024), 103984, published text
  supplied as crops accessed 2026-12-22. I checked p. 1 §1, p. 2 between
  Theorems 1.4 and 1.5, and p. 3 §1.1 through Theorem 1.7. For natural
  $r,s$ and a 3-chromatically connected $H$, some graph $G$ has both
  $G\xrightarrow{r}H$ (every edge coloring into $r$ colors has a
  monochromatic copy) and $g(H(G))>s$. Here $H(G)$ has vertex set $E(G)$
  and all copy edge sets as hyperedges. This published statement, with
  the specialization checked below, is the literature premise. I did
  not inspect its proof or the original Nešetřil–Rödl Theorem 4.2 cited
  there. No separate result from that original paper or from the note's
  reference [3] is used.
- **Product compactness — claims checked.** The Stacks Project,
  [Theorem 5.14.4, tag 08ZU](https://stacks.math.columbia.edu/tag/08ZU),
  supplied statement read as of 2026-12-22. A product of quasi-compact
  spaces is quasi-compact. Finite discrete palettes are quasi-compact.
  The closed-set finite intersection property suffices for Lemma 12,
  including arbitrary vertex sets. I relied on the supplied statement,
  without inspecting its proof. The note's “only external input” describes
  its specialized Ramsey input. It also uses this general compactness fact.

## Weakest steps

### 1. Which cycles and which graph does the sparse theorem control?

I tried to separate the source girth from the girth needed in Theorem 2
(pp. 3–4, §9). A girth bound on a selected family of triangles could
leave a forbidden core undetected. The source uses
**all** copies. Its distinct intersection witnesses between successive
members of a cyclic list of distinct hyperedges give the alternating
vertices of a Berge cycle by a one-place shift. Conversely, take the
successive hyperedges of a Berge cycle and use the vertex between each
pair as its intersection witness. Neither implication tests nonconsecutive
intersections. The length in both definitions counts hyperedges. The
two-edge case needs two distinct common vertices and is expressly included.

The source requires at least three vertices and connected remainder after
deleting any vertex set inducing a bipartite graph. In $K_3$ precisely
the proper subsets qualify. Each leaves a nonempty clique, including
the singleton case. Thus $H=K_3$ qualifies for every pair of integers
$r\ge2$, $s=\ell\ge3$, and the hypergraph is exactly $T(G)$.

The cropped theorem says “a graph” without separately specifying finite
order. Even if the witness were infinite, compactness with finite palette
$r$ as in step 2 below gives a finite list of triangles already impossible
to color without a monochromatic one. Otherwise the entire witness could
be so colored. Keep the finite graph on their endpoints with their edges.
It still arrows, and every triangle of it occurs in the witness, so no
short cycle can appear. This deduction needs no Ramsey construction and
does not depend on Theorem 2. Under the ordinary graph convention the
graph is simple. Even for ordinary copies with parallel edges allowed,
one could discard loops and retain one edge per pair. A coloring of the
result lifts by giving all parallel edges the same color and coloring
loops arbitrarily. Any monochromatic triangle would project to one in
the simplified graph, whose triangles already occurred in the original.

### 2. Can a global obstruction escape all finite ordinary cores?

In Definition 3 and Lemma 4 (pp. 3–4) an edge coloring is literally a
vertex coloring of $T(G)$. Proper here means no constant hyperedge.
An injective coloring always works on this 3-uniform hypergraph, so the
least palette cardinal exists. A proper coloring into $\kappa$ exists
precisely when this minimum is at most $\kappa$, by inclusion of palettes. This
also handles zero with minimum zero on the empty vertex set and no map
from a nonempty set to zero. Negation gives Lemma 4. Together with
step 1 this proves both strict inequalities of Proposition 5 at $r=n$,
$\ell=g$ for integers $n\ge2$, $g\ge3$.

For Lemma 12 (p. 7), in $[k]^{V(H)}$ each constraint on a finite edge
is a union of finitely many clopen cylinders. A finite list of constraints
uses finitely many vertices. A proper coloring there extends to a point
of the product by a fixed default color, since $k>0$. Thus the closed
constraints intersect by product compactness. This works even when
there is no countable exhaustion and uses no infinite discrete palette.

In Lemmas 13 and 17, if $T(G)$ has no proper two-coloring, a finite
subhypergraph already fails. Its vertices form a finite edge set $F$ of
$G$. Every selected triple is a triangle in the graph on the endpoints
with exactly edges $F$. Additional triangles only impose more constraints.
This graph arrows in two colors. Minimize $|V|+|E|$ among its ordinary
subgraphs that do so. Every proper ordinary subgraph decreases this
integer, even a deletion of an isolated vertex, giving a core as in
Definition 6. In particular the no-core case gives a two-coloring
without using any age hypothesis. The graph on $F$ need never be induced
or belong to the induced class.

### 3. Does the recursion exclude every later copy of the same core?

For Lemmas 7–8 (p. 5), a simple cycle in the bipartite incidence graph
alternates distinct nodes of each kind and is exactly a Berge cycle of
half its length. In an acyclic component root at a vertex-node. Every
edge-node has one parent and at least one child by the size assumption.
Color vertex-nodes at distance $2d$ by the parity of $d$. This colors
each edge in both colors because its parent and children differ. Roots
may be isolated, and the finite components have finite height. This
also checks that the printed child assignments cannot conflict. Thus
each finite core has a cycle in $T(M)$, since otherwise it could avoid
a monochromatic triangle with two colors.

In Proposition 9 (p. 6), choose one cycle per forbidden core and take
$g$ at least three and strictly larger than all their lengths, or just
three for the empty list. Proposition 5 supplies the required arrow by
Lemma 4. An ordinary embedding injects edges and distinct triangle edge
sets, preserving every selected incidence. Extra edges of the host
cannot erase the cycle. In fact the restriction to the image edge set
already gives the triangle hypergraph of the copy. The proof only needs
subhypergraph inclusion. This excludes **all** ordinary copies.

At stage $n$ the list comprises only types from $n-2$ finite blocks.
A block with $v$ vertices and $e$ edges has at most $2^{v+e}$ actual
subgraphs. Taking the cores among these or one per core type suffices, since
avoidance is by ordinary copy. There is no inventory of arbitrary
relabelings to enumerate. The first list is empty. Each finite stage
has a successor by Proposition 9, and one can always pick the first
witness in a fixed enumeration of finite simple graphs. If a core occurs
in $W_j$, every $W_i$ with $i>j$ excludes its type. This gives at most
one block per core type, without requiring a unique embedding.

## Strongest attack

I tried to construct an infinite graph by letting larger finite pieces
embed in different blocks with incompatible embeddings. In the induced
case one might hide a fixed ordinary core $M$ behind extra edges on its
vertices, so the type of $M$ itself need never appear in the induced
age. One could also try attaching arbitrarily many isolated vertices
outside the core. The age condition promises neither a coherent family
of embeddings nor a single host block for the whole graph.

Fix an actual occurrence of $M$ in $G$. For **every** finite
$Y\supseteq V(M)$, the graph $G[Y]$ is a finite ordinary subgraph and
also a finite induced one. Under the respective hypotheses of Lemma 13
(pp. 7–8) and Lemma 17 (pp. 9–10), it embeds ordinarily or inducedly in
some $W_{i(Y)}$. In either case the restriction maps the edges of $M$ to
an ordinary copy in that block. Taking $Y=V(M)$ first yields a block $W_j$.
Step 3 then forces $i(Y)=j$ for every such $Y$. The embeddings may
disagree completely on the vertices of $M$. Injectivity alone gives
$|Y|\le |V(W_j)|$, counting isolated vertices as well. An infinite
$G$ admits a finite extension of $V(M)$ of size $|V(W_j)|+1$, an
immediate contradiction.

There is also a direct check on the induced argument. Every finite
ordinary subgraph $A$ of an induced-age candidate sits in $G[V(A)]$,
which embeds inducedly in a block. Consequently $A$ embeds ordinarily
in a block, so the ordinary-age bound already applies to that candidate.
This direction needs no ordinary heredity of the induced class. Trying
to evade the size bound by omitting all cores fails by step 2.

## Consequences and application

For each relation, take the union of the finite subgraph types of all
blocks for that relation, including copies up to isomorphism. Composing
the two embeddings preserves the required edges, and in the induced
case also preserves nonedges. This proves Lemmas 10 and 15. Each block
belongs by identity. For $n\ge2$ use $W_n$, and for $n=1$ include the
one-color palette in the two-color palette of $W_2$ (Lemmas 11 and 16).

If $G$ has the required age and contains a core it is finite by the
attack above, so distinct colors on its edges suffice. Without a core,
two colors suffice. Thus $\chi(T(G))<\omega$ separately for each $G$.
There can be no single finite bound over all such $G$ since the blocks
themselves have unbounded requirements. Each individual finite coloring
embeds in **every** infinite palette, even one smaller than $|E(G)|$.
Lemma 4 gives failure of the arrow in Propositions 14 and 18 and hence
both clauses of Main Theorem 1 (p. 10).

The ordinary class witnesses a negative answer to the full modified
Statement. It also meets the weaker hypothesis of the literal Statement
with the same failed conclusion. The literal formulation even allows
the family consisting solely of the block types. Each contains a triangle,
so the family omits the one-vertex graph and admits no nonempty candidate.
The empty graph fails the arrow by its empty coloring. The induced
claim answers a separate variant with both heredity and age changed.

The indices count colors. If they instead fixed the vertex count, number
the $n$ vertices from $0$ to $n-1$. Each highest differing bit partitions
its color class by the bit value, hence gives a bipartite class, and
there are at most $n$ bit positions needed. At infinite order $m$ there
are at most $m^2=m$ edges, colorable injectively. These checks support
the extracted convention. Requiring a surjection onto the palette would
also change the problem, since an infinite palette would then give a
vacuous arrow on finite graphs. Such a requirement is incompatible with
the coloring convention of Lemma 4 and Lemma 12.

## Checklist

1. **Quantifiers and scope — sound.** Both classes are fixed before the
   choices of $n$, $\kappa$ and $G$. The empty first list, one color,
   finite graphs, isolated vertices, and arbitrary infinite cardinalities
   are covered. No almost-all or eventual qualification, density exception,
   or limit occurs.
2. **Circularity — absent.** Product compactness stands independently.
   The finite forest procedure terminates by height. The recursion needs
   only earlier blocks and a fresh application of finite avoidance. Its
   existence does not assume either negative answer.
3. **Model and convention changes — sound.** The coloring correspondence
   is bijective, the cycle test matches the source, and the ordinary
   subgraph restriction inside each induced embedding was checked directly.
   No relaxed system or model classification is substituted for entailment.
4. **Finite and statistical overreach — absent.** Finite satisfiability
   passes through closed constraints in a compact product. No sampling,
   correlated evidence, heuristic average or numerical experiment is used.
5. **Uniformity — sound.** The girth parameter may depend on all earlier
   blocks. The host bound depends on the core but is independent of $Y$.
   The no-core two-color bound is uniform. No exchange of limits or sums
   is involved.
6. **Extremal conclusions — sound.** Cycle lengths count hyperedges, the
   maximum used is over a nonempty finite list, and the minimal ordinary
   core and first host exist by the finite minimization and least-index
   arguments. The palette minimum is attained as checked in step 2.
   No optimal bound is claimed.
7. **Consequences and composition — sound.** Both the arrow and strict
   girth hold in one witness. Finiteness of the forbidden inventory and
   occurrence of a core in a host were proved at their use sites. Closure,
   positive finite witnesses, both infinite exclusions and their different
   applications are checked above. No unsupported component is needed.
8. **Computation — inapplicable.** No numerical bounds, algorithms as
   evidence, capped enclosures, failure exits or test harnesses are used.
9. **Reproduction — inapplicable.** There are no rerun claims, generators,
   cached results, coverage tallies or computational legs. The mathematical
   checks are given here.
10. **Source and verdict fidelity — sound within the supplied material.**
    The four source extracts agree with the corresponding printed statements.
    The precise external statements and the limits of inspection are above.
    No verifier ruling was supplied or used. Historical quotations outside
    the proof are not evidence for the result. The verdict is spelled out
    below.

## Verdict and grading

**refutation-failed** for the complete written argument for both parts of
Main Theorem 1 and the ordinary application to Problem 638. The external
theorems are used at statement depth. This review establishes no independent
proof of those theorems, historical attribution, formalization, grade or
tier. A distinct grader must assess the report and independence.
