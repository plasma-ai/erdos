---
name: extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/evidence/verify/statement_fidelity/report
title: "Problem 742 · Fidelity of the diameter-two statements"
desc: |
  Review for Problem 742. The statements cover the bound for every order, with
  equality and sharpness results.
created: 2026-12-22T03:00:28Z
updated: 2026-12-22T03:00:28Z
---

# Problem 742 · Fidelity of the diameter-two statements

***

## Subject and independence

**Verdict on statement fidelity — refutation-failed for all five targets.**
The edge bound alone gives the full affirmative answer to Problem 742.
The other four declarations match the additional assertions in the claim
extract. The equality case and attainment together describe the extremizers
for every feasible order.

I examined registration `PALOMAR-2026-11-01-000011-v1` on 2026-12-22 at
02:52 UTC. The subject was frozen at 02:51:16 UTC that day. I read the
archive member `Challenge.lean`, including the definitions on lines 49–58
and all five statements in namespace `MurtySimonConjecture`. The comparison
texts were the following extracts.

- `wiki/problems/extremal_graph_theory/E0742/_index.md`, lines 25–40.
- `wiki/problems/extremal_graph_theory/E0742/claims/2026_10_28_das_fox.md`,
  lines 34–39 and 48–59.
- `library/extremal_graph_theory/das_fox_2026_proof_murty_simon_conjecture_diameter_2_critical_graphs/theorem_1_1.md`,
  lines 18–22.
- `library/extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/murty_simon.md`,
  lines 18–25.

I was the independent mathematical statement reviewer (GPT-6). I had no
role in authorship or development. I worked in a fresh context isolated from
the authors. The allowed and actual reading consisted of `verification.md`,
`subject.md` and the challenge text in each of the three frozen packets for
Problems 689, 742 and 943. Only the 742 material underlies this comparison.
I used the frozen text unchanged. I saw no proof, private reasoning, other
review, outside search result or excluded communication.

## Restatement and verdict by declaration

Write $n=|V|$ and $q=\lfloor n^2/4\rfloor$. For the four assertions about
a variable graph, take **every** finite vertex type $V$ with decidable
equality and **every** simple graph $G$ on it with decidable adjacency.
Assume its extended diameter is exactly two and deletion of each individual
edge makes that diameter strictly greater than two. Let $E$ be its set of
unordered edges and $D$ the unordered pairs of distinct vertices outside
$E$. The declaration names below all have prefix `MurtySimonConjecture.`.

| Declaration and lines | Mathematical content | Fidelity verdict |
| --- | --- | --- |
| `murty_simon` 62–63 | The edge count is at most $q$ at every order. | refutation-failed |
| `murty_simon_equality` 68–72 | If the edge count equals $q$, an isomorphism exists from $G$ to the complete bipartite graph with parts of sizes $\lceil n/2\rceil$ and $\lfloor n/2\rfloor$. | refutation-failed |
| `murty_simon_sharp` 77–80 | For each natural $n\ge3$, that particular graph is diameter-two-critical and has exactly $q$ edges. No input graph is assumed here. | refutation-failed |
| `lemma_1_2` 85–87 | For each inclusion-maximal matching $M$ of $G$, the number of edges in $E\setminus M$ is at most the size of $D$. | refutation-failed |
| `lemma_1_3` 92–95 | If those counts are equal for every inclusion-maximal matching of $G$, then $G$ has no triangle. | refutation-failed |

## Points most at risk

1. **Exact diameter versus distance at most two.** Finite extended diameter
   two gives all distances at most two and some pair at distance two.
   After each deletion the witnessing pair may depend on the edge.
   Disconnection also counts, since an unreachable pair has infinite
   distance. In the source formulation with $n\ge3$, diameter below two
   would force completeness. Deleting one edge of a complete graph of
   that order leaves a two-step path through a third vertex and preserves
   every other adjacency. Thus criticality there forces exact diameter
   two. Conversely, no graph on zero or one vertex has diameter two, and
   on two vertices the diameter is one or infinite. Dropping $n\ge3$ from
   the exact-diameter implication adds no cases. Dropping it from the
   at-most formulation could admit the single edge on two vertices.
2. **Edge units and the extremal graph.** `edgeFinset` counts each
   unordered edge once. `Nat.card` of the finite edge set in the sharpness
   statement gives the same count. Natural division floors the quarter
   square, equivalent to the proposed real bound on an integer.
   The two `Fin` parts are disjoint even at equal sizes. For $n=2k$ their
   sizes are $k,k$ with product $k^2$. For $n=2k+1$ they are $k+1,k$ with
   product $k(k+1)$. These products equal $q$ and the sizes sum to $n$.
   At $n\ge3$ both parts are nonempty and one contains two vertices, so
   the diameter is exactly two. The ends of a deleted edge cannot have a
   common neighbor in a bipartite graph. They end up farther than two
   apart or disconnected, as happens at $n=3$. At $n=2$ the example has
   diameter one, explaining the restriction on attainment.
   `Nonempty` of the graph isomorphism type asks for existence up to
   relabeling. Interchanging the parts does not change the isomorphism class.
3. **Matching and non-edge conventions.** `Sym2 V` permits diagonal
   elements, but membership in the simple graph's edge set excludes them.
   Distinct chosen edges must share no vertex. Failure of every single
   unused edge insertion is equivalent to inclusion-maximality, since
   any larger matching containing $M$ would supply a legal insertion.
   Finite graphs have such matchings, for instance a largest one. The
   complement is loopless, so its edges count exactly $D$. The set
   difference removes matched edges only, retaining other edges incident
   to matched vertices. In the second lemma the universal quantifier
   lies inside the equality hypothesis. `CliqueFree 3` excludes three
   distinct pairwise adjacent vertices.

## Strongest attempted refutation

I tried to separate maximal from maximum matching **within** the graph
class in the hypothesis. Take as vertices the ten two-element subsets of
$\{1,2,3,4,5\}$, adjacent when disjoint. Intersecting distinct pairs have
a common neighbor given by the complement of their union. Disjoint pairs
have no common neighbor, so deleting their edge destroys their distance
bound. This graph is diameter-two-critical.

Pair each two-subset of $\{1,2,3,4\}$ with its complement there. These
three edges leave four vertices, all containing $5$. No new edge fits.
Yet the following five edges form a perfect matching, with $ij$ denoting
$\{i,j\}$.

$$
12\text{–}35,\quad13\text{–}45,\quad14\text{–}23,\quad
15\text{–}24,\quad25\text{–}34.
$$

There are $10\cdot3/2=15$ edges, so the two matchings leave 12 and 10
edges respectively. Restricting the first lemma to maximum matchings
would miss the larger left side. Restricting the second lemma's hypothesis
would omit a distinct equality test. The insertion condition includes both.
This witness tests the domain of quantification, without assuming either
lemma.

## Checklist

- **Quantifiers and scope.** Match for all five declarations as set out
  above. No order threshold is implicit in the bound, equality or lemmas.
  The finite type and decidability data can be supplied for every ordinary
  finite simple graph, for instance by labeling vertices and tabulating
  adjacency.
- **Circularity and induction.** No target assumes its conclusion. The
  equality case assumes the numerical edge count, and the second lemma
  assumes all matching equalities. Neither assumes the asserted structural
  conclusion. No induction or termination condition enters the comparison.
- **Model and conventions.** Match for distance, deletion, matching,
  complement, isomorphism and triangle as checked above. In particular,
  deletion of a bridge counts as an increase.
- **Finite and statistical overreach.** Absent. The example distinguishes
  domains. No averaging, sampling, density exception or finite extrapolation
  enters any correspondence.
- **Uniformity.** All eligible graphs and all indicated matchings are
  quantified directly. No hidden constant or varying family bound occurs.
- **Extremal conclusions.** Match in unordered edge counts in both
  parities. The equality implication supplies necessity. The construction
  and invariance under isomorphism supply sufficiency for $n\ge3$.
- **Consequences and composition.** The inequality answers the question
  without the uniqueness clause. The two matching assertions are separate
  claims. Their wording alone is no derivation of the inequality.
- **Computation and reproduction.** Inapplicable. These are direct
  mathematical checks. No numerical enclosure, executable test, cached
  output or rerun claim is used.
- **Source and verdict fidelity.** The main and supplementary statements
  match their respective supplied extracts. No other verdict is invoked.

## Premises and limits

The comparison uses ordinary finite simple graph conventions and the stated
meanings of the imported graph and cardinality operations. No external
result or other problem is used as a premise. The five statements were
compared independently of the truth of their conclusions. The challenge
contains proof placeholders. I did not check a solution, library source,
build, dependency closure or kernel replay.
