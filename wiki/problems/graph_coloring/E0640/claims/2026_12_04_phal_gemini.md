---
name: problems/graph_coloring/E0640/claims/2026_12_04_phal_gemini
title: Phal and Gemini on odd cycles spanning three-colorable graphs
desc: |
  Shubham Milind Phal and Gemini prove that among integers $k\ge3$
  the chromatic threshold for odd cycles exists exactly for $k=3$.
authors:
- Shubham Milind Phal
- Gemini (Google DeepMind)
status: accepted
claim: disproved
scope: full
evidence:
- formalized
published: 2026-12-04
submitted: null
links:
- url: https://github.com/shubhamphal/erdos-640
  kind: formalization
  date: 2026-12-04
- url: https://github.com/shubhamphal/erdos-640/blob/cb98b4011e3d76cce6ede393d3b137763625fe15/Erdos640.lean#L4667
  kind: formalization
  date: 2026-12-04
- url: https://github.com/shubhamphal/erdos-640/blob/cb98b4011e3d76cce6ede393d3b137763625fe15/paper/erdos_640.pdf
  kind: preprint
  date: 2026-12-04
- url: https://github.com/shubhamphal/erdos-640/blob/cb98b4011e3d76cce6ede393d3b137763625fe15/paper/erdos_640.tex
  kind: preprint
  date: 2026-12-04
- url: https://github.com/google-deepmind/formal-conjectures/pull/9259
  kind: discussion
  date: 2026-12-04
created: 2026-12-20T02:39:15Z
updated: 2026-12-22T03:14:29Z
---

***

**Claim.** Phal and Gemini prove a negative answer to
[[problems/graph_coloring/E0640/_index|Problem 640]] for every $k\ge4$.
For every integer $N\ge1$ there is a finite simple graph of chromatic
number at least $N$ in which every odd cycle spans a $3$-colorable
graph. At $k=3$ a threshold exists.

**Covers.** The two Lean statements settle existence for every $k\ge3$.
They leave the least threshold at $k=3$ unspecified. The stronger
[[../library/graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/theorem_1_1|construction]]
in the paper, with prescribed chromatic number, large odd girth and
control of all cycles and unions of paths, lies outside these statements.

**Depends on.** The Lean proofs of the threshold classification in
[[../library/graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/corollary_1_2|Corollary 1.2]].
`Erdos640.not_erdos_640` denies that a threshold exists for every
$k\ge3$. Its proof takes $k=4$. The equivalence
`Erdos640.erdos_640_iff_eq_three` determines exactly which $k$ work.
The threshold is uniform in the order of the graph, and the induced
graph includes every chord.

**Dating.** On 4 December 2026 the account shubhamphal opened
formal-conjectures pull request 9259 linking the Lean theorem. The
repository revision containing the manuscript is dated the same day.

**Outside checks.** On 4 December 2026 the reviewer `bocowgill` on that
pull request reported that the predicate and quantifiers matched,
cited a successful preflight check and requested Palomar registration.

**Sources examined.** The 20 December 2026 reading covered the main
statements of the unrefereed manuscript, its deduction of the negative
answer, the formal-conjectures discussion and the Lean declarations.

**Acceptance.** Formalized. On 2026-12-22 Plasma AI rebuilt the source
offline on Lean `v4.35.0-rc2`. Comparator accepted the solution against
`Challenge.lean`. The
[[../library/graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/evidence/verify/replay_receipt|replay receipt]]
records kernel replay from an empty environment of all 18,331 constants
in each proof's dependency closure. The only axioms were `propext`,
`Classical.choice` and `Quot.sound`. Both types matched the challenge.
All 1,130 constants in each statement closure passed comparison.

A fresh GPT-6 reviewer found
[[../library/graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/evidence/verify/statement_fidelity/report|both statements faithful]]
to the finite graph question (**refutation-failed** for each). A distinct
GPT-6 grader working in a fresh context
[[../library/graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/evidence/verify/statement_fidelity/grade|passed the review]]
on 2026-12-22.
