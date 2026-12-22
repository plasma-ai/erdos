---
name: graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/evidence/verify/statement_fidelity/report
title: "Problem 640 — Statement fidelity of the odd cycle thresholds"
desc: |
  Review for Problem 640. The two targets settle threshold existence as a
  function of k. They do not give the least threshold or the stronger
  construction.
created: 2026-12-22T03:07:41Z
updated: 2026-12-22T03:07:41Z
---

# Problem 640 — Statement fidelity of the odd cycle thresholds

***

## Subject and independence

The independent mathematical statement reviewer (GPT-6) examined the text on
2026-12-22 UTC, frozen at 02:58:24 UTC that day. The question is whether
the two selected declarations answer the finite simple graph problem and how
much of the stated corollary and construction they cover.

The allowed and actual read set for this problem was the supplied
`verification.md`, `subject.md` and `Challenge.lean`. The latter is the
[external statement file](https://github.com/shubhamphal/erdos-640/blob/cb98b4011e3d76cce6ede393d3b137763625fe15/Challenge.lean)
identified in the extraction. The relevant lines are 14–16, 105–107 and
110–112. The extraction supplied these comparisons.

- `wiki/problems/graph_coloring/E0640/_index.md`, lines 25–27 and 38–41.
- `wiki/problems/graph_coloring/E0640/claims/2026_12_04_phal_gemini.md`,
  lines 37–41.
- `library/graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/corollary_1_2.md`,
  lines 17–20, and `theorem_1_1.md` in that directory, lines 18–23.

I worked in a fresh context, had no part in authorship or construction, and
had not built on these results. I read the unchanged frozen material, with no
outside search, author discussion or prior assessment. The checks below are
direct mathematical readings of the statements. No proof or computation is
used as evidence.

## Restatement and verdicts

Write $P(k)$ for the assertion that some natural $M$ works for all natural
$n$ and all simple graphs $G$ on $n$ vertices. Whenever $\chi(G)\ge M$,
there must be a simple cycle $C$ of odd length in $G$ with
$\chi(G[V(C)])\ge k$.

- **`Erdos640.not_erdos_640` — refutation-failed.** It denies that $P(k)$
  holds for every natural $k\ge3$. This gives a full negative answer to the
  universal question. Alone it leaves open which $k$ fail.
- **`Erdos640.erdos_640_iff_eq_three` — refutation-failed.** For each
  natural $k\ge3$ it asserts $P(k)\iff k=3$. This fully answers the question
  for each admissible $k$, including every $k\ge4$. It covers the existence
  classification in Corollary 1.2. The least threshold and the stronger graph
  construction are additional claims outside these two statements.

## Weakest points and attempted refutations

**Cycle support.** The strongest attack was to separate three possible
meanings of the chromatic number. A five-cycle through all vertices of
$K_5$ needs three colors on its cycle edges, has chords, and spans a graph
needing five colors. A demand for an induced cycle would also reject that
witness. In `HasHighChromaticOddCycle`, the witness is a closed walk with
`IsCycle` and odd edge length. The set formed by membership in its support
counts the repeated basepoint once. Inducing **the ambient graph** on that
set retains all chords. The five-cycle is therefore a witness at $k=5$.
Conversely, in $K_4$ the walk $1,2,3,1,4,1$ has odd length and spans four
colors, yet the only odd simple cycles are triangles. The repeated vertex
violates `IsCycle`. Both substitutions fail.

**Threshold order.** Allowing $M$ to depend on $n$ would trivialize the
implication by taking $n+1$. Here $M$ precedes both $n$ and $G$ and follows
$k$. A choice of one witness for every admissible $k$ is precisely the
requested function on that domain. In the first target the outer negation
means there is at least one such $k$ for which **every** $M$ admits a finite
graph meeting the threshold and lacking a qualifying cycle. It cannot be
read as failure for every $k$. In the second target the reverse implication
gives existence at three and the forward implication rules out existence at
each larger integer. Taking $k=4$ suffices for the first target.

**Sharpness and construction.** The equality on the right of the equivalence
is about $k$, whereas the bound $M$ is inside the existential on the left.
Even a witness larger than three would suffice there. The two-vertex complete
graph excludes $M\le2$ at $k=3$, but checking that $M=3$ works is a separate
obligation. Nor does failure at four require construction of a connected graph
of each exact chromatic number, control of even cycles or path unions, a
specified odd girth, or a clique number. An even four-cycle in $K_4$ spans
four colors although all its odd cycles span three. Thus the distinction
between the odd-cycle test and the all-cycle condition matters even for one
graph. Theorem 1.1 is outside the selected conclusions.

## Checklist for both statements

- **Quantifiers and scope — match.** Both use an inclusive threshold and
  allow the cycle to depend on the graph. There is no exception for small
  orders, no connectedness premise and no density qualification. At $M=0$ the
  empty graph meets the threshold and has no cycle, so this choice fails.
- **Model and conventions — match.** Relabeling by `Fin n` preserves edges,
  cycles, induced subgraphs and colorings. Every finite graph admits such a
  labeling. Finite graphs admit a coloring by their vertices, so comparisons
  in `ℕ∞` use finite chromatic numbers. The threshold itself is natural.
  The explicit finite convention governs both statements. Finite negative
  examples would also defeat a bound required for all graphs.
- **Uniformity — match.** The same $M$ must work for every graph order.
  No witness independent of $k$ is demanded.
- **Extrema — limited.** Neither statement specifies a least $M$. Restricting
  candidate thresholds to $M\ge3$ would preserve existence by increasing
  smaller witnesses.
- **Consequences and composition — match within scope.** Only the equivalence
  supplies the full classification. Neither target states all the extra
  clauses in the claim excerpt.
- **Circularity and assumptions — clear at statement level.** No other
  conclusion is a hypothesis. The only parameter restriction in the second
  declaration is $3\le k$.
- **Finite or statistical overreach — absent.** The small graphs distinguish
  competing interpretations. No general conclusion rests on sampling.
- **Computation and reproduction — inapplicable.** No numerical certificate,
  algorithm, executable test or replay result is asserted.
- **Source and verdict fidelity — limited to the listed excerpts.** The two
  verdicts concern correspondence to the question under its finite convention.

## Premises and limits

No local result, source theorem or other selected target is assumed true.
I used the usual meanings of the imported simple graph, walk, induced
subgraph, chromatic number and ordered number types. The imported definitions,
build inputs and elaborated terms were outside the read set. I did not check
proofs, compilation, replay, external provenance or unselected declarations.
