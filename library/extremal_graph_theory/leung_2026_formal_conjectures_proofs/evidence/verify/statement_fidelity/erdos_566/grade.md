---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_566/grade
title: "Problem 566 — statement fidelity grade"
desc: |
  Grade for Problem 566. The negative answer is for the sparsity condition on
  sets of at least two vertices. The review does not certify a quantitative
  improvement.
created: 2026-12-22T00:48:30Z
updated: 2026-12-22T00:48:30Z
---

# Problem 566 — statement fidelity grade

***

**PASS.** I accept the **refutation-failed** verdict in `report.md` for
`Erdos566.erdos_566`. It matches the library statement and gives the full
negative answer to the **modified** question. The unrestricted question
and the stronger quantitative claim require separate treatment.

## Independence and contract

I am the independent grader (GPT-6), examining the report on 2026-12-22
UTC in a fresh context, separate from the authors and reviewer. I checked
`report.md` against `verification.md`, the extracts identified in
`subject.md` and `Challenge.lean` (registry
`PALOMAR-2026-12-08-000004-v1`), frozen on 2026-12-22 at 00:32 UTC.
My reading was confined to these four files for each assigned problem.

The reviewer (GPT-6) records a fresh context, no role in authorship,
the unchanged inputs and no excluded exposure. The separate assignment
on Problem 101 supplies no premise or verdict here. I find no breach.
The restatement, all ten Erdős checklist findings, three derivations,
empty-graph attack, premises and verdict satisfy the contract. The
reviewer identifies the Mathlib conventions used and checks the stronger
claim only as a conditional implication. No local claim or literature
result is needed. There is no computation to reproduce.

## Mathematical check

For $k\ge2$, natural subtraction gives the intended $2k-3$. Testing
the induced graph suffices since it has the most edges on its vertex
set. Removing the guard in the prose would require $0\le-1$ for a
singleton and $0\le-3$ for the empty subgraph. Under the conventions in
the Notes the unrestricted hypothesis is impossible.

The red graph and its complement partition the unordered pairs. A
clique of either color contains every graph of its order as an ordinary
subgraph in that color. The report's clique recurrence works since
the two neighbor counts sum to the host order minus one. Hence the
infimum is a minimum. An empty $H$ already has a blue copy on zero
vertices, so cannot violate the bound. Otherwise positive degrees give
$1\le e(H)$ and $|V(H)|\le2e(H)$. Relabeling and deciding adjacency
place no further restriction on $H$. Negation therefore fixes one
admissible $G$ for which $R(G,H)/e(H)$ is unbounded over nonempty
eligible $H$.

As a test of the scope, adjoin a disjoint triangular prism to any such
$G$. The prism meets the density bound by the report's counts. For a
subset meeting both graphs, one part of size at least two supplies
the full subtraction of three. If each part is a singleton there are
zero edges. The enlarged graph still has unbounded ratios since a red
copy contains a red $G$. Yet it contains a triangle and a subgraph of
minimum degree three. Thus the target imposes neither bipartiteness nor
$2$-degeneracy on its witness. It also specifies no clique sequence or
growth rate. The quoted bounds would imply ratios greater than
$2^{1144m-1}/2^{1140m-1}=2^{4m}$, as the report states.

This grade concerns the supplied statements only. It certifies no proof,
build, replay or claim tier.
