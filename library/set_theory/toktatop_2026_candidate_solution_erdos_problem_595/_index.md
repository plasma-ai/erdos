---
name: set_theory/toktatop_2026_candidate_solution_erdos_problem_595
title: A candidate solution to Erdős problem 595
desc: |
  A review draft and Lean proof claim a graph with no four-clique that
  cannot be covered by countably many triangle-free graphs.
license: unstated
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# A candidate solution to Erdős problem 595

[[set_theory/_index|..]]

[[set_theory/toktatop_2026_candidate_solution_erdos_problem_595/theorem_1|theorem_1]]: The draft claims an infinite graph with no four-clique for which every
countable family of triangle-free subgraphs misses an edge.

***

**Source.** toktatop, *A candidate solution to Erdős problem 595*,
[review draft 1](https://github.com/Toktatop/erdos-595/tree/7739bad1fc82188ebca0c9b35466616f830604aa)
and
[review draft 2 with Lean files](https://github.com/Toktatop/erdos-595/tree/349a97792b26a78e7a50122398dea03cb79250ec),
posted 14 and 15 December 2026 UTC. The byline is a handle. The paper
credits ChatGPT and Codex with the mathematics, drafting and formalization.

**License.** The repository root, README and drafts give no terms for the
paper or standalone proof. `Mathlib/Official595.lean` carries the Apache
2.0 notice of the Formal Conjectures authors (read 2026-12-20). No file of
this source is held.

**Digest.**
[[set_theory/toktatop_2026_candidate_solution_erdos_problem_595/theorem_1|Theorem 1]]
claims an affirmative answer to
[[../wiki/problems/set_theory/E0595/_index|Problem 595]]. The author
attributes the ZFC assertion to the written construction. The Lean proof
uses a binary relation and gives a translation to simple graphs.

**Read status.** Claims checked for Theorem 1 and its Lean formulation.
Neither proof was verified here.
