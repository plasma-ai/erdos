---
name: graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/evidence/verify/statement_fidelity/grade
title: "Problem 640 — Grade of the odd cycle statement review"
desc: |
  Grade for Problem 640. The two targets settle threshold existence as a
  function of k. They do not give the least threshold or the stronger
  construction.
created: 2026-12-22T03:07:41Z
updated: 2026-12-22T03:07:41Z
---

# Problem 640 — Grade of the odd cycle statement review

***

**PASS** for [the statement review](report.md). I accept both
**refutation-failed** verdicts for the finite simple graph problem. The
equivalence answers the question for every eligible $k$. The grade covers
only the threshold existence part of Corollary 1.2.

## Subject and independence

I graded the report on 2026-12-22 UTC as an independent mathematical grader
(GPT-6). I worked in a fresh context, separate from authorship and the
independent statement reviewer (GPT-6). I had no part in the construction
or review. The reviewer records fresh, isolated work on the frozen text.
The report identifies its sources, tests competing interpretations and
discloses its assumptions. I found no breach of the reading restrictions.

For this problem I read only the four permitted files. They were the
verification rules `verification.md`, the extracts `subject.md` frozen at
2026-12-22 02:58:24 UTC, the supplied
[Challenge.lean](https://github.com/shubhamphal/erdos-640/blob/cb98b4011e3d76cce6ede393d3b137763625fe15/Challenge.lean)
and `report.md` beside this grade. I compared lines 14–16, 105–107 and
110–112 with the following extracts.

- `wiki/problems/graph_coloring/E0640/_index.md`, lines 25–27 and 38–41.
- `wiki/problems/graph_coloring/E0640/claims/2026_12_04_phal_gemini.md`,
  lines 37–41.
- `library/graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/corollary_1_2.md`,
  lines 17–20, and `theorem_1_1.md` in the same directory, lines 18–23.

## Checks and scope

Relabeling the vertices by `Fin n` preserves every finite simple graph
and its induced subgraphs. Each such graph admits a finite coloring.
The extended natural number comparisons therefore express ordinary
inclusive lower bounds. The witness in `HasHighChromaticOddCycle` is
a simple closed walk of odd edge length. Its support as a set includes the
initial vertex once. Induction on that set keeps every ambient edge between
cycle vertices. The report's five-cycle in $K_5$ distinguishes this test
from both coloring the cycle alone and requiring a chordless cycle.

Write $P(k)$ for the existence of a natural threshold $N$ valid for
every order $n$ and every graph of that order. The cycle may depend on
the graph. The placement of $N$ rules out a vacuous choice such as $n+1$.

- `Erdos640.not_erdos_640` denies $\forall k\ge3,\ P(k)$. It gives at
  least one failing $k$, enough to rule out a threshold function on the
  whole domain.
- `Erdos640.erdos_640_iff_eq_three` assumes only $k\ge3$ and says
  $P(k)\iff k=3$. For every $k\ge4$ and every $N$ there is a finite graph
  of chromatic number at least $N$ with no qualifying odd cycle. At three
  it gives existence, leaving the least value of $N$ unspecified.
  Sharpness needs the extra facts that a graph without odd cycles is
  bipartite and that $K_2$ has no cycle.

The report correctly limits the construction claim. At $k=4$ a component
of high chromatic number can be reduced to an induced graph minimal with
chromatic number at least $N$. It is connected and has chromatic number
exactly $N$, since deleting one vertex costs at most one color. The
odd-cycle restriction persists. The same reasoning gives no test on even
cycles. In $K_4$ every odd cycle spans three colors while a four-cycle
spans four. Neither selected statement certifies the all-cycle construction
or the extra odd girth, clique and path-union assertions of Theorem 1.1.

I used the usual imported meanings of cycles, induced graphs and chromatic
number. I checked no imported implementation, proof, build, replay or
unselected theorem. This grade establishes statement fidelity only and
confers no tier.
