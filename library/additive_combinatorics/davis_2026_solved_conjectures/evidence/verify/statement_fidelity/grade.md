---
name: additive_combinatorics/davis_2026_solved_conjectures/evidence/verify/statement_fidelity/grade
title: "Problem 1032 — statement fidelity grade"
desc: |
  Grade of statement fidelity for Problem 1032.
created: 2026-12-22T05:29:21Z
updated: 2026-12-22T05:29:21Z
---

# Problem 1032 — statement fidelity grade

***

**PASS.** The independent statement review in the adjacent `report.md`
(2026-12-22 at 05:09 UTC) supports **refutation-failed** for the exact
bound. The bound implies a negative answer to the full problem. That
implication is a separate mathematical argument.

## Subject and independence

The independent grader (GPT-6) examined the report on 2026-12-22 at
05:10 UTC against the extraction frozen at 2026-12-22T05:06:15Z.
The grader worked in a fresh context, separate from the reviewer and
the authors of the source, comparison and result. The reviewer (GPT-6)
records the same separation from authorship, an unchanged extraction,
the allowed and actual reading, and no excluded exposure. I found no
conflict or sign of contamination. My only inputs were the report and
the supplied subject, comparison statement, configuration, license and
verification rules. No outside material or other verdict entered the grade.

Under `library/additive_combinatorics/davis_2026_solved_conjectures/`
I compared the supplied texts for `evidence/assets/comparator/Challenge.lean`
(lines 28–31 and 41–44), `evidence/assets/comparator/comparator.json`
and the proposed `erdos_1032_degree_bound.md`, including its consequence.
I checked the Statement of `wiki/problems/graph_coloring/E1032/_index.md`,
lines 25–29. Items 5 and 7 of “A separate Lean formalization” in
`docs/verification.md` govern this comparison.

## Independent checks

- The configuration selects only `Erdos1032.degree_bound` from
  `Conjectures.Erdos1032UpperFinal` against `Challenge`. The comparison
  imports only Mathlib. Its local `Erdos917.Critical` must be read even
  though the configuration lists no separate definition targets.
- The implicit natural number $n$ ranges over all positive orders by
  `pn`. Labeling a simple graph by $\mathrm{Fin}\,n$ preserves adjacency,
  neighbor counts, edge deletion and proper colorings in both directions.
  Even if multiple edges were allowed in the question, removing a
  duplicate could never lower the chromatic number. A loop would preclude
  a proper four-coloring.
- At $q=3$ the extended-natural value $q+1$ is exactly four. On this
  finite vertex set the least feasible number of colors exists. Strict
  graph order removes a nonempty set of edges on the same vertex set.
  Every such subgraph lies in a single-edge deletion, so a proper
  three-coloring of that deletion suffices. Conversely the strict order
  includes each single-edge deletion. For any edge $uv$, a coloring of
  $G-uv$ with $k$ colors yields a coloring of $G$ with at most $k+1$
  by reserving a new color for $u$. Hence $4-1\le\chi(G-uv)\le3$.
  The use of at most three colors is exact here. Isolated vertices
  remain allowed, as the report's example confirms.
- The degree premise ranges over every vertex and every natural lower
  bound $d$, including zero. The conclusion is precisely the weak real
  inequality $d\ln n\le112n$, with natural logarithm and no rounding.
  Orders below four cannot satisfy the chromatic hypothesis.
- For $c>0$, a minimum degree $\delta\ge cn$ is an admissible integer
  choice $d=\delta$ since the vertex set is finite and nonempty. As
  $\ln n\ge0$, the bound would force $cn\ln n\le112n$ and thus
  $n\le\exp(112/c)$. This excludes even a sparse unbounded sequence
  for any fixed positive constant. Taking $c=\varepsilon$ gives the
  strict eventual conclusion uniformly in the graph, with the threshold
  itself excluded as required.

## Grounds and limits

The report restates every clause, checks all ten repository checklist
items, identifies and attacks the apparent mismatch in criticality in
both directions, and tests the quantifiers and strictness of the
consequence. Its premises and limits match the supplied texts. No local
claim, external proof or numerical computation is needed for this
comparison. The estimate is the hypothesis of the consequence.

This grade covers statement fidelity only, using ordinary Mathlib meanings.
The comparison proof is a placeholder. No source proof, imported
implementation, elaboration, build, axiom closure or replay was checked.
The separate replay must establish the selected theorem's type and
identity of all reached definitions, including `Erdos917.Critical`,
across the comparison and solution environments.
