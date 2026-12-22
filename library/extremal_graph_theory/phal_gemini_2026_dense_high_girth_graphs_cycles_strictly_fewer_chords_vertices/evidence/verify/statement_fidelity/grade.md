---
name: extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/evidence/verify/statement_fidelity/grade
title: "Problem 642 — Grade of the edge bound and limit review"
desc: |
  Grade for Problem 642. The two targets settle the edge bound question and
  the limit. The separate construction in Theorem 1.2 lies outside this check.
created: 2026-12-22T03:07:41Z
updated: 2026-12-22T03:07:41Z
---

# Problem 642 — Grade of the edge bound and limit review

***

**PASS** for [the statement review](report.md). I accept both
**refutation-failed** verdicts. The two targets answer the question in
full and cover the limit and both consequences in Theorem 1.1. Theorem 1.2
is a separate construction.

## Subject and independence

I graded the report on 2026-12-22 UTC as an independent mathematical grader
(GPT-6). I worked in a fresh context and had no part in authorship,
construction or the review. The independent statement reviewer (GPT-6)
records isolated work on the frozen material with no excluded exposure.
The report identifies its sources and limitations and tests the pivotal
definitions and quantifiers. I found no independence defect.

For this problem my permitted and actual reading consisted of
`verification.md`, `subject.md` frozen at 2026-12-22 02:58:24 UTC, the
supplied [Challenge.lean](https://github.com/shubhamphal/erdos-642/blob/c5de51e822b34a7128a7620ee8d7655c32449dd3/Challenge.lean)
and `report.md` beside this grade. I compared lines 12–18, 117–118 and
125–126 with these excerpts.

- `wiki/problems/extremal_graph_theory/E0642/_index.md`, lines 26–28
  and 55–59.
- `wiki/problems/extremal_graph_theory/E0642/claims/2026_12_05_phal_gemini.md`,
  lines 35–38, 45–46 and 48–49.
- `library/extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/theorem_1_1.md`,
  lines 18–23, and `theorem_1_2.md` in the same directory, lines 18–23.

## Checks and scope

Under the usual imported definitions, each simple cycle of length $\ell$
visits $\ell$ distinct vertices and uses $\ell$ distinct unordered edges.
A chord is a graph edge on those vertices outside that edge set. This
includes the requirement that the edge actually be present. The closing
edge is a cycle edge. Thus the number tested is the induced edge count
minus $\ell$, and the strict inequality requires fewer than $2\ell$
induced edges. The report's five-cycle in $K_5$ fails at equality. Deleting
one diagonal makes that cycle pass. This checks strictness, the use of
ambient edges and the exclusion of cycle edges. The set on `Sym2` counts
each chord once. The universal guard tests all simple cycles.

The filter ranges over all labeled simple graphs on `Fin n`. Every graph
of order $n$ has such a labeling. Both cardinalities are finite, and the
edgeless graph qualifies even at zero. The finite supremum therefore
attains the maximum of the whole graph's edge count. No further hypothesis
restricts the graphs.

- `Erdos642.not_erdos_642` denies a real big-O bound at infinity. Since
  both functions are nonnegative, every $C\ge0$ and every cutoff admit
  some later $n$ with $f(n)>Cn$. This already excludes an all-order bound.
- `Erdos642.tendsto_maxEdges_div_atTop` requires $f(n)/n\ge B$ throughout
  some tail for each real $B$. Both casts are real. Taking $B=C+1$ and
  restricting to $n\ge1$ contradicts the proposed bound. Division at zero
  plays no role.

The report's comparison sequence correctly separates the two quantifier
patterns for general sequences. For this particular maximum, disjoint
unions give an additional implication. Given $B>0$, take an admissible
graph of order $m>0$ with more than $2Bm$ edges from the negated bound.
For every $n\ge2m$, use $\lfloor n/m\rfloor$ copies and pad with isolated
vertices. Every cycle stays in one copy and the edge count exceeds $Bn$.
Thus even the reverse implication is available with this extra argument.
The report limits its example to a test of logical form.

Neither target specifies bipartition sizes, prescribed degrees, distinct
neighborhoods or girth. I assumed the standard imported meanings, especially
the ambient-edge condition in `IsChord`. I did not inspect imported
implementations, proofs, builds, replay or unselected theorems. This grade
concerns statement fidelity alone and confers no tier.
