---
name: set_theory/toktatop_2026_candidate_solution_erdos_problem_595/theorem_1
title: Theorem 1 on countable triangle-free covers
desc: |
  The draft claims an infinite graph with no four-clique for which every
  countable family of triangle-free subgraphs misses an edge.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.**
[[set_theory/toktatop_2026_candidate_solution_erdos_problem_595/_index|toktatop]],
`Paper/Erdos595-toktatop.md`, §1, Theorem 1 in both drafts.

**Statement.** The paper claims that some infinite simple $K_4$-free
graph $G$ has no edge cover by countably many triangle-free subgraphs.
Equivalently, every coloring of $E(G)$ by natural numbers gives a
monochromatic triangle. A cover would give a coloring by the first covering
index, and the color classes of a coloring avoiding such triangles would
give a cover. This is [[../wiki/problems/set_theory/E0595/_index|Problem 595]].

**Proof pointer.** In draft 2, Sections 3–5 produce an induced shift graph and a
common neighbor with the relevant edges all one color in an auxiliary
graph. Section 7 assigns a binary sequence to each vertex of the new
graph. At the first coordinate separating four sequences, crossing edges
must project to a single star whose leaves induce a triangle-free graph.
This excludes a four-clique. Sections 6 and 8 use a partition preserving
the available colors to recover a monochromatic triangle.

**Formalization.** `Standalone/Erdos595.lean`, §17, `erdos_595`, states
the obstruction for an uncountable type and a symmetric irreflexive
relation. It even allows the covering relations to have extra edges.
`Mathlib/Official595.lean`, `fromRelation` and `Erdos595.erdos_595`,
lift the type and apply this to a proposed union of simple graphs.

**Read status.** Claims checked on 2026-12-20 against both Markdown
statements and the closing Lean theorems. The proof outline, parts of
Sections 2–4 and 7–8 and the Lean translation were read. No proof was
verified or built here.
