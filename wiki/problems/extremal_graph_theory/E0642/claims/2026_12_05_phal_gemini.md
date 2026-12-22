---
name: problems/extremal_graph_theory/E0642/claims/2026_12_05_phal_gemini
title: Phal and Gemini's disproof of the linear edge bound
desc: |
  Phal and Gemini prove that $f(n)/n$ tends to infinity. Their paper and
  Lean development use bipartite graphs with a prescribed degree on the
  larger side.
authors:
- Shubham Milind Phal
- Gemini (Google DeepMind)
status: accepted
claim: disproved
scope: full
evidence:
- formalized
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
updated: 2026-12-22T03:14:29Z
---

***

**Claim.** Shubham Milind Phal and Gemini (Google DeepMind) prove that
$f(n)/n\to+\infty$. In particular $f(n)\ll n$ fails, answering
[[problems/extremal_graph_theory/E0642/_index|Problem 642]]
in the negative.

**Depends on.** The Lean proof of
[[../library/extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/theorem_1_1|Theorem 1.1]]
of the paper. The maximum runs over all simple graphs of order $n$
in which each cycle has fewer chords than vertices. A chord is an edge
of the graph joining nonconsecutive vertices of the cycle.

**Formalization.** `Erdos642.not_erdos_642` negates the linear bound at
infinity with no hypotheses. `Erdos642.tendsto_maxEdges_div_atTop`
gives the limit. For any proposed constant $C$, the latter gives
$f(n)/n\ge C+1$ for every sufficiently large $n$. Neither statement
specifies the bipartition, degrees, neighborhoods or girth in
[[../library/extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/theorem_1_2|Theorem 1.2]].

**Dating.** The account `shubhamphal` submitted the Lean result to
`lefttosolve2/open-math-agents` on 5 December 2026 at 22:32 UTC. The
initial commit that day contains the disproof, though its time does
not establish public availability. Wang's
[[problems/extremal_graph_theory/E0642/claims/2026_12_17_wang|later preprint]]
also dates the GitHub posting to 5 December.

**Sources examined.** The 20 December 2026 reading covered the papers
of Phal and Gemini, Johnson and Wang, the Lean statements of the problem
and disproof, and the postings on GitHub, Zenodo and arXiv. The paper
and the README name Gemini as a coauthor. The paper is unrefereed.

**Acceptance.** Formalized. On 2026-12-22 Plasma AI rebuilt the source
offline on Lean `v4.35.0-rc2`. Comparator accepted the solution against
`Challenge.lean`. The
[[../library/extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/evidence/verify/replay_receipt|replay receipt]]
records kernel replay from an empty environment of all 16,049 constants
for `Erdos642.not_erdos_642` and 16,029 for
`Erdos642.tendsto_maxEdges_div_atTop`. The only axioms were `propext`,
`Classical.choice` and `Quot.sound`. Both types matched the challenge.
The statement closures contained 1,855 and 1,908 constants respectively.
All passed comparison.

A fresh GPT-6 reviewer found
[[../library/extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/evidence/verify/statement_fidelity/report|both statements faithful]]
to the disproof and the limit (**refutation-failed** for each). A
distinct GPT-6 grader working in a fresh context
[[../library/extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/evidence/verify/statement_fidelity/grade|passed the review]]
on 2026-12-22. This acceptance covers Theorem 1.1 alone.
