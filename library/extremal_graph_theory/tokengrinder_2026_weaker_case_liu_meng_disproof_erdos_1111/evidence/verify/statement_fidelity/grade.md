---
name: extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111/evidence/verify/statement_fidelity/grade
title: "Problem 1111 — grade of the anticomplete pair review"
desc: |
  Grade for Problem 1111. The theorem gives a disproof. It does not certify
  the separate stronger assertion about girth.
created: 2026-12-22T00:57:28Z
updated: 2026-12-22T00:57:28Z
---

# Problem 1111 — grade of the anticomplete pair review

***

**PASS** — The **refutation-failed** verdict in `report.md` is supported.
The declaration matches the result Statement and gives the full negation
of the problem. The separate Claim requires additional control of girth
and the smaller chromatic number. The report correctly limits its verdict
to the result and the problem.

## Subject and independence

The independent mathematical grader (GPT-6) examined the report on
2026-12-22 at 00:54 UTC in a fresh, isolated context, with no role in
authorship or review. The subject frozen at 00:48 UTC that day is
`Erdos1111.erdos_1111` and `Erdos1111.Anticomplete` in `Challenge.lean`,
registry PALOMAR-2026-12-19-000086-v1, compared with the problem Statement
and Formulation, the Claim and the result Statement in `subject.md`.
The report is dated 00:52 UTC.

The permitted and actual read set was `verification.md`, `subject.md`,
`Challenge.lean` and `report.md` for each of Problems 662, 738 and 1111.
The comparisons are mathematically independent. No proof, prior grade,
external source or private mathematical communication was used. The
independent statement reviewer (GPT-6) records a fresh context, no role in
authorship and only the unchanged extracts and criteria for these three
problems. The reported comment giving specific parameters is in the frozen
challenge. The review explicitly tests whether those parameters occur in
the type. I find no material breach of independence.

## Checks on the verdict

1. **Negation.** Failure of the two universal implications needs one
   positive pair $t,c$. For that pair the positive conjunct on $d$ makes
   zero irrelevant. Every $d\ge1$ must admit a finite simple graph with
   $\chi(G)\ge d$ and no $t$-clique for which every anticomplete pair has
   smaller chromatic number strictly below $c$. The graph can vary with
   $d$. This family also defeats every candidate cutoff in the reverse
   direction. Varying $t,c$ with $d$ would lose the conclusion.
2. **Numerical boundaries.** Every finite graph, including each induced
   graph, has a coloring with at most its order many colors. Extended
   natural comparisons therefore have their ordinary integer meanings.
   A larger clique contains a $t$-clique, and a clique of exactly size
   $t$ is already excluded. For $t=1$ only the empty host qualifies.
   For $t=2$ all qualifying hosts are edgeless. Neither case permits the
   unbounded family. At $c=1$, choosing $d=t$ forces at least $t$ vertices
   and hence a nonadjacent pair in any eligible host. This verifies that
   the endpoint cannot account for the negation.
3. **Sets and ordering.** Cross nonadjacency alone allows the same
   singleton on both sides in a loopless graph. The separate disjointness
   clause rules that out. Each induced graph retains all internal edges.
   Symmetry of disjointness and adjacency permits either order of the two
   sets, so the two weak lower bounds give the ordered inequalities after
   a possible swap. Conversely the ordered inequalities imply both bounds.
   This equivalence holds before negation and preserves the exact problem.
4. **Stronger claim.** Assuming the Claim and choosing girth at least four
   excludes triangles, hence also four-cliques. A smaller chromatic number
   at most six rules out two sides of chromatic number at least seven.
   Thus either $t=3$ or $t=4$ with $c=7$ would suffice. The declaration
   leaves both parameters existential after negation. It yields the bound
   $c-1$ for its witness and specifies no girth. A triangle passes the
   four-clique exclusion, and a four-cycle passes the triangle exclusion.
   These examples separate the graph conditions. They do not refute the
   Claim or establish logical independence of the two theorems.

## Limits

The report meets the focused statement-review requirements. It uses classical
logic and the usual finite simple graph conventions. The Claim is compared
conditionally, with no reliance on its truth or attribution. No computational
result or dependency standing is needed. This grade makes no finding on the
paper, proof, build, replay or acceptance tier.
