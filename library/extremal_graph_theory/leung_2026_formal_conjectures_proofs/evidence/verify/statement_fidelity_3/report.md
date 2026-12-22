---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity_3/report
title: "Problem 620 — Statement fidelity of `Erdos620.erdos_620`"
desc: |
  Review for Problem 620. The order of the guaranteed triangle-free set is for
  K₄-free graphs.
created: 2026-12-22T01:08:32Z
updated: 2026-12-22T01:08:32Z
---

# Problem 620 — Statement fidelity of `Erdos620.erdos_620`

***

## Subject

An independent mathematical reviewer (GPT-6) examined the subject frozen
2026-12-22 at 01:01 UTC, on 2026-12-22 at 01:03 UTC. The question is whether
the entire comparison statement agrees with the result and answers the
printed problem under its stated order-of-growth convention.

- `wiki/problems/extremal_graph_theory/E0620/_index.md`, Statement and
  Formulation.
- `library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_620.md`,
  Statement.
- The supplied corpus module `Challenge.lean`, specifically
  `Erdos620.triangleFreeNumber`, `Erdos620.f`,
  `Erdos620.card_le_triangleFreeNumber`, `Erdos620.erdos_620.answer` and
  `Erdos620.erdos_620`. The comparison target in the frozen extraction
  identifies the file. Its digest matched.

The independent derivations and test cases are below. The review concerns
the proposition expressed by the declarations. It does not establish the
graph bound, validate proof terms or certify a build.

## Independence and reading

I had no part in writing the declarations or the pages and had done no
prior work on this subject. I received the assignment in a fresh context
isolated from the authors' work. The allowed and actual reading for this
problem was `verification.md` (the contract in `docs/verification.md`),
`subject.md` (the frozen extracts named above) and `Challenge.lean`. The
supplied files stayed unchanged. The comparison file includes an elementary
auxiliary lemma. I did not consult any solution, imported source, external
reference, assessment, prior verdict or author explanation. No excluded
communication or search result reached me.

## Restatement

For each natural number $n$, consider every simple undirected graph $G$ on
$n$ vertices having no four mutually adjacent vertices. Maximize the number
of vertices one can retain in $G$ without retaining three mutually adjacent
vertices. Minimize this maximum over those graphs, obtaining $f(n)$.

The proposed answer is that there exist positive real constants $c,C$ and
a natural number $N$ such that for every natural $n\ge N$,

$$
c\sqrt{n\log n}\le f(n)\le C\sqrt{n\log n}.
$$

Both constants are independent of $n$ and of any graph. The logarithm in
the comparison function is natural.

## Weakest steps and clause checks

### 1. Which subsets and edges count?

In lines 28–31 the powerset of the universal finite set contains every
vertex subset, including the empty set and the whole graph. Coercion to a
set leaves membership unchanged. The predicate `G.CliqueFreeOn ... 3`
forbids a triple of distinct vertices inside that set with all three
edges in $G$. These are exactly the triangles of the induced graph.
No variable can choose which edges to keep. Equivalently the induced
clique number is at most two. The whole-graph predicate `G.CliqueFree 4`
in line 36 excludes every four-clique, equivalently bounding the clique
number by three.

The empty set passes the filter, so the finite supremum of cardinalities
is attained, even for $n=0$. Its value lies in $[0,n]$. This is precisely
$t(G)$ in the result. The auxiliary inequality in lines 39–40 follows
from membership in that same family for **any** finite simple graph. It
requires no four-clique restriction and supplies no additional assumption
to the target.

### 2. Which extremum is guaranteed?

A bijection onto `Fin n` transports adjacency, cliques and all subset
sizes in both directions. Labeling therefore changes none of the possible
values of $t(G)$. The edgeless graph supplies a witness for every $n$.
The set in lines 35–36 is a nonempty subset of $\{0,\ldots,n\}$, so its
natural infimum is the value of an actual graph.

For any natural $m$, every eligible graph admits a triangle-free induced
subgraph on exactly $m$ vertices if and only if $m\le f(n)$. In the forward
direction apply the guarantee to a minimizing graph. In the reverse
direction take any maximizing set in the given graph and retain $m$ of
its vertices. Deletion of vertices cannot create a triangle. This proves
the largest-guaranteed-size reading, including the difference between
“exactly” and “at least.” It also gives the min–max formula in the
Formulation at $r=3,s=4$.

### 3. What bounds follow from the asymptotic notation?

Lines 51–53 compare the real cast of $f$ with
$h(n)=\sqrt{n\log n}$. The product is inside the root. For $n\ge2$,
$h(n)>0$ and both norms in the two big-O comparisons equal the underlying
values. Increase each big-O constant to at least one if needed. Take the
larger of the two eventual thresholds and 2. Thereafter
$f(n)\le K h(n)$ and $h(n)\le H f(n)$ give the displayed bounds with
$C=K$ and $c=1/H$. Conversely $C$ and $1/c$ give the two comparisons on
the same tail. The natural-number filter `atTop` covers every integer on
that tail.

Consequently each graph supplies at least $\lceil c h(n)\rceil$ vertices,
while for each such $n$ a minimizing graph allows at most
$\lfloor C h(n)\rfloor$. These two quantifiers give the full order
requested. An exact formula for every $n$ or a limiting leading constant
would go beyond the supplied Formulation.

## Strongest attack and counterexamples tested

I tried to read the upper bound as holding for each graph or to let a
subgraph discard edges. Both readings fail on explicit families.

- The edgeless graph has $t(G)=n$ for every $n$, and
  $n/h(n)=\sqrt{n/\log n}$ is unbounded. A uniform upper bound on every
  graph would be false. The minimum allows a different graph to witness
  the upper bound at each order.
- For $r$ disjoint triangles the induced maximum is $2r$, since each
  component contributes at most two vertices and two suffice. Deleting
  edges would give $3r$. With edge deletion allowed, every graph would
  admit all its vertices. The filter rejects each intact triple.
- Requiring a proper subset would already fail on a single vertex. Here
  $f(0)=0$, $f(1)=1$, $f(2)=2$, and $f(3)=2$ by the triangle. The value
  $h(1)=0$ defeats an all-orders upper estimate, which the target avoids.
- The alternative scale $\sqrt n\log n$ in a contextual quotation differs
  from $h(n)$ by the unbounded factor $\sqrt{\log n}$. The comparison
  uses the result's scale. A change of fixed logarithm base greater than
  one would contribute only a constant factor.

## Checklist verdicts

| Check | Finding |
| --- | --- |
| Quantifiers, scope and almost-all upgrade | Matched. Every sufficiently large order is covered, with the graph quantifiers derived above. |
| Induction and termination | Inapplicable. No inductive premise or iteration enters the translation. |
| Probabilistic or averaging arguments and correlated samples | Inapplicable. Both extrema are deterministic. |
| Circularity or equivalent premise | Absent. The definitions use adjacency and cardinality alone to determine $f$. |
| Dropped exceptional sets | Absent. Only an initial segment may be omitted. |
| Finite or statistical overreach | Absent. Small graphs distinguish interpretations. The general equivalence uses arbitrary $n$. |
| Relaxation, model change and entailment | Matched. Relabeling preserves both extrema and all induced edges. No averaged model or axiom extension occurs. |
| Uniformity over an infinite family | Matched. Two fixed constants and one threshold suffice in both translations. |
| Extremal units, attainment and boundedness | Matched. Both extrema count vertices and are attained in nonempty bounded families. |
| Consequences, required hypotheses and composition | Matched. Heredity gives exact sizes. The minimizing graph gives the upper witness. Neither implication assumes the asserted rate. |
| Computation, certified brackets and failing inputs | Inapplicable. No numerical enclosure or computational test supports the verdict. |
| Reproduction, rerun claims and cached gates | Inapplicable. There is no mathematical computation, gate or claimed run to reproduce. |
| Source and verdict fidelity | Both supplied sections checked directly. No outside quotation or earlier ruling is used as authority. Verifier quotations are outside the subject. |
| Verdict wording | Written in full below. |

## Premises and limits

I assume the ordinary mathematical semantics of the imported graph,
finite-set, natural infimum, real and asymptotic operations. The supplied
texts are the comparison standards. No local claim, ledger row, external
theorem, batch dependency or pending promotion supplies a premise.
Historical attributions and the underlying literature were not checked.
This is a direct reading of the external comparison module. No toolchain
files, manifest entries or solution modules were examined.

## Verdict

**refutation-failed** for whole-statement fidelity. The target expresses
the result's two-sided bound and answers the **full** printed problem
under the supplied order-of-growth convention. I found no statement defect.
