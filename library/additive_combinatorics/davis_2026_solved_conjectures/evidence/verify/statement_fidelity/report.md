---
name: additive_combinatorics/davis_2026_solved_conjectures/evidence/verify/statement_fidelity/report
title: "Problem 1032 — statement fidelity of `Erdos1032.degree_bound`"
desc: |
  Review of statement fidelity for Problem 1032.
created: 2026-12-22T05:29:21Z
updated: 2026-12-22T05:29:21Z
---

# Problem 1032 — statement fidelity of `Erdos1032.degree_bound`

***

## Subject and independence

An independent statement reviewer (GPT-6) examined the frozen extraction
on 2026-12-22 at 05:09 UTC. The freeze time was 2026-12-22T05:06:15Z.
This is the comparison
required by items 5 and 7 of “A separate Lean formalization” in
`docs/verification.md`. The question is whether the selected declaration
expresses the proposed bound and whether it settles the full problem under
the stated edge-deletion convention. All independent reasoning is below.

The card root is
`library/additive_combinatorics/davis_2026_solved_conjectures/`.
I checked the following frozen texts.

- `evidence/assets/comparator/Challenge.lean` under the card, especially
  `Erdos917.Critical` (lines 28–31) and `Erdos1032.degree_bound` (41–44),
  with `evidence/assets/comparator/comparator.json`.
- The proposed statement and separate consequence for
  `erdos_1032_degree_bound.md` under the card.
- The Statement from `wiki/problems/graph_coloring/E1032/_index.md`,
  lines 25–29.

The extraction identifies the external version as
`1337isnot1337/solved-conjectures` at
`4ecd83cc043b250f9fadf2b9595f438f31a23926`, with toolchain
`leanprover/lean4:v4.35.0`. It attributes the definition to
`lean/Conjectures/Erdos917Edges.lean`, lines 14–15, and the theorem to
`lean/Conjectures/Erdos1032UpperFinal.lean`, lines 12–14.

I had a fresh context, no role in writing the source, comparison or result
page, and no prior work building on this result. The allowed material and
actual reading were the frozen `subject.md` (including both prose excerpts),
`verification.md`, `Challenge.lean`, `comparator.json` and `LICENSE`.
The supplied texts remained unchanged during review. No author discussion,
other verdicts, outside searches or excluded material entered the review.
This mathematical check used no executable evidence.

## Restatement and clause checks

For each integer $n>0$, take any simple graph $G$ with vertex set
$\{0,\ldots,n-1\}$. Assume $\chi(G)=4$ and that every graph on the
same vertices with a strict subset of its edges admits a proper coloring
using at most three colors. For every integer $d\ge 0$ such that
$\deg_G(x)\ge d$ for every vertex $x$, the asserted real inequality is

$$
d\ln n\le 112n.
$$

The proposed prose uses exact chromatic number three after each single edge
deletion. The equivalence is established below.

- **Domain.** The implicit `{n : ℕ}` is universally quantified and `pn`
  excludes zero. `SimpleGraph (Fin n)` has symmetric, irreflexive adjacency,
  with no parallel edges. Any simple graph of order $n$ admits this labeling.
  A bijection carries edges, their deletions and neighbor sets bijectively
  and transports proper colorings in both directions. No connectedness or
  absence of isolated vertices is assumed.
- **Criticality.** In the only project definition, `Critical G q` conjoins
  `G.chromaticNumber = (q : ℕ∞) + 1` with
  `∀ K < G, K.Colorable q`. Here $q=3$. In the extended naturals the
  right side of the equality is finite four. A finite graph admits distinct
  colors for all vertices, so its chromatic number is its least feasible
  palette size. `Colorable 3` allows unused colors and requires adjacent
  vertices to have distinct colors in a three-element palette. Strict graph
  order means proper inclusion of edge sets on the fixed vertex type.
- **Degree.** `d : ℕ` permits zero. The bound `deg` ranges over every
  vertex. `G.degree x` counts distinct neighbors in this finite graph.
  Every common lower bound qualifies, even if no vertex has degree exactly
  $d$.
- **Arithmetic.** The left factor casts $d$ to a real. `Real.log` takes
  $n$ as a real and gives the natural logarithm on the positive domain.
  The weak inequality compares reals, with $112$ multiplying the real
  value of $n$ on the right. There is no rounding, division or hidden
  asymptotic parameter. At $n=1$ the logarithm is zero. In fact $n<4$
  cannot meet the coloring hypothesis.

## Weakest steps and strongest attack

**1. Could the strict subgraph condition exclude a problem instance?**
Take a graph satisfying the problem's definition and any $K<G$. There
exists an edge $e$ of $G$ omitted by $K$. Every edge of $K$ is
present in $G-e$, so the three-coloring of $G-e$ is proper on $K$.
This covers arbitrarily many deleted edges at once. No vertex deletion
requirement follows. For example, adjoining an isolated vertex to $K_4$
preserves the single-edge property and the Lean condition, even though
deleting that vertex leaves chromatic number four.

**2. Could a deletion leave a graph needing fewer than three colors?**
For each edge $uv$, the graph $G-uv$ is strictly below $G$, so it is
three-colorable. If it admitted a coloring with at most two colors, give
$u$ a fresh third color, leaving every other vertex unchanged. All edges
away from $u$ remain proper and all edges incident to $u$, including
the restored edge, are now proper. This would three-color $G$, contrary
to its chromatic number. Thus each deletion leaves chromatic number exactly
three. The strongest attempted mismatch was the combination of a broader
subgraph quantifier with a weaker color requirement. These two arguments
show equality of the graph classes in both directions.

**3. Does the estimate actually rule out an unbounded sequence?**
For any real $\varepsilon>0$, choose an integer
$N>\exp(112/\varepsilon)$. For every integer $n\ge N$ and every
eligible graph, the nonempty finite vertex set has a least degree
$\delta(G)\in\mathbb N$. Substitute $d=\delta(G)$. Since
$\ln n>112/\varepsilon>0$,

$$
\frac{\delta(G)}{n}\le \frac{112}{\ln n}<\varepsilon.
$$

Thus $\delta(G)<\varepsilon n$. Equality at the logarithmic threshold
would give only a weak bound by this argument. The chosen threshold
avoids that and depends only on $\varepsilon$.
Here $\gg n$ means at least $cn$ for one fixed $c>0$ along
arbitrarily large orders. Taking $\varepsilon=c$ rules this out even
on a sparse subsequence. Allowing $c$ to shrink with the order would
change the question.

## Checklist verdicts

- **Quantifiers and scope — faithful.** Every positive order and every
  admissible graph and bound occur. Only the consequence is eventual.
  There are no exceptional sets or almost-all qualifications.
- **Circularity — clear.** Neither criticality nor the degree hypothesis
  assumes the estimate. The implication above uses the estimate explicitly.
  There is no induction or termination argument to check.
- **Model and convention — faithful.** Relabeling and the two implications
  establish entailment on the actual graph class. No relaxed model or
  averaged object enters.
- **Finite and statistical overreach — clear.** No inference rests on
  examples, sampling, independence, density or averages.
- **Uniformity — justified.** The declaration fixes 112 for all orders.
  The displayed threshold is uniform in the graph.
- **Extremal claims — justified.** The minimum is attained and the ratio
  uses that actual degree divided by the order. No optimal constant is claimed.
- **Consequences and composition — valid conditional on the bound.**
  The strict eventual inequality and the negative answer follow separately
  as shown. Neither is a second Lean declaration here.
- **Computation — inapplicable.** No numerical enclosure, iteration cap,
  test harness or empirical coverage enters this argument.
- **Reproduction — inapplicable.** No rerun or cache claim is used. The
  source proof and replay are outside this statement review.
- **Source and verdict fidelity — faithful within the extraction.** Both
  prose comparisons rest on the frozen excerpts. No previous verifier's
  ruling is quoted or assumed.

## Premises and limits

No local theorem, ledger entry or literature proof is consumed. The check
uses the ordinary Mathlib meanings of the imported graph, number and
logarithm operations. It also uses the elementary facts that a nonempty
finite set of degrees has a minimum, that the real logarithm increases
strictly on positive reals and that $\ln(\exp t)=t$. I read the statement
and its local definition, without inspecting imported implementations,
the external source tree, build files, dependency pins or proof.

The comparison file imports Mathlib directly. The configuration names
`Challenge`, `Conjectures.Erdos1032UpperFinal` and the single theorem
`Erdos1032.degree_bound`. Its `definition_names` list is empty.
`Erdos917.Critical` is still essential to the statement. Equality of that
definition and all other reached definitions across environments requires
the separate replay check. The configured allowance of `propext`,
`Quot.sound` and `Classical.choice` alone gives no evidence of actual
axiom use. The `sorry` in the comparison file is a placeholder. This
review makes no finding about elaboration, Comparator, kernel replay,
proof correctness or identity with the upstream files.

## Verdict

**Statement fidelity — refutation-failed.** The frozen declaration expresses
the proposed result exactly, including the edge-critical convention.

**Problem coverage — full by mathematical implication.** The quantitative
bound gives a negative answer to Problem 1032. The declaration states the
bound alone. The deduction of the answer is the separate argument above.
Independent grading and proof verification remain separate obligations.
