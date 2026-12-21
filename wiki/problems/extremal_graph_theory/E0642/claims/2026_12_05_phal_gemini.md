---
name: problems/extremal_graph_theory/E0642/claims/2026_12_05_phal_gemini
title: Phal and Gemini's disproof of the linear edge bound
desc: |
  Phal and Gemini claim that $f(n)/n$ tends to infinity. Their paper and
  Lean development use bipartite graphs with a prescribed degree on the
  larger side.
authors:
- Shubham Milind Phal
- Gemini (Google DeepMind)
status: claimed
claim: disproved
scope: full
published: 2026-12-05
submitted: null
links:
- url: https://github.com/shubhamphal/erdos-642
  kind: formalization
  date: 2026-12-05
- url: https://github.com/shubhamphal/erdos-642/blob/c5de51e822b34a7128a7620ee8d7655c32449dd3/paper/erdos_642.pdf
  kind: preprint
  date: 2026-12-05
- url: https://github.com/shubhamphal/erdos-642/blob/c5de51e822b34a7128a7620ee8d7655c32449dd3/Erdos642.lean#L8791-L8805
  kind: formalization
  date: 2026-12-05
- url: https://github.com/lefttosolve2/open-math-agents/pull/200886
  kind: formalization
  date: 2026-12-05
created: 2026-12-20T02:39:15Z
updated: 2026-12-20T02:39:15Z
---

***

**Claim.** Shubham Milind Phal and Gemini (Google DeepMind) claim that
$f(n)/n\to+\infty$. In particular $f(n)\ll n$ fails, answering
[[problems/extremal_graph_theory/E0642/_index|Problem 642]]
in the negative. The paper and the README name Gemini as a coauthor.

**Depends on.**
[[../library/extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/theorem_1_1|Theorem 1.1]]
of the paper, using the induction that also gives the bipartite graphs
of
[[../library/extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/theorem_1_2|Theorem 1.2]].
The authors count as chords the graph edges joining nonconsecutive
vertices of a cycle.

**Formalization.** `Erdos642.not_erdos_642` negates the linear bound at
infinity with no hypotheses. The README reports only `propext`,
`Classical.choice` and `Quot.sound` as axioms.

**Dating.** The account `shubhamphal` submitted the Lean result to
`lefttosolve2/open-math-agents` on 5 December 2026 at 22:32 UTC. The
initial commit that day contains the disproof, though its time does
not establish public availability. Wang's
[[problems/extremal_graph_theory/E0642/claims/2026_12_17_wang|later preprint]]
also dates the GitHub posting to 5 December.

**Standing.** Claimed. The paper is unrefereed. The statement and the
Lean definitions were read here without verifying the argument, building
the development or replaying it.
