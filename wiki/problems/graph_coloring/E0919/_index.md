---
name: problems/graph_coloring/E0919
title: Problem 919
desc: |
  Asks whether some graph on the ordinal $\omega_2^2$ has chromatic number
  $\aleph_2$ while every subgraph of smaller type is countably colorable, and
  asks the same with chromatic number $\aleph_1$.
tags:
- Graph theory
- Chromatic number
status: open
claim: none
parts:
- q1
- q2
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T04:32:30Z
---

# Problem 919

[[problems/graph_coloring/_index|..]]

[[problems/graph_coloring/E0919/claims/_index|claims/]]: The 2 claim pages of Problem 919, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Is there a graph $G$ with vertex set $\omega_2^2$ and chromatic
number $\aleph_2$ such that every subgraph whose vertices have a lesser type has
chromatic number $\leq \aleph_0$?

What if instead we ask for $G$ to have chromatic number $\aleph_1$?

**Status.** Foreman and Laver give a negative model for the first question
relative to a huge cardinal. Gupta claims that the positive models for
Problem 918(i) transfer to this question, giving independence relative to
a huge cardinal. He also claims a positive answer to the second question
under the continuum hypothesis. The second question remains open in ZFC.

**Source.** [erdosproblems.com/919](https://www.erdosproblems.com/919), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #919,
https://www.erdosproblems.com/919.

**References.**

- [Er69b] Erdős, P., Problems and results in chromatic graph theory. Proof
  Techniques in Graph Theory (Proc. Second Ann Arbor Graph Theory Conf., Ann
  Arbor, Mich., 1968) (1969), 27-35.

**Formalization.** Gupta's
[[problems/graph_coloring/E0919/claims/2026_10_13_gupta|Lean development]]
covers two equivalences, an implication and the result under the continuum
hypothesis. The consistency arguments are outside its scope.

## Current assessment

**Question.** Both questions ask for a graph on the ordinal $\omega_2^2$ whose
subgraphs on vertex sets of smaller order type are all countably chromatic,
with chromatic number $\aleph_2$ (the part `q1`) or $\aleph_1$ (the part
`q2`). Erdős [Er69b] (printed p. 29, recorded on the
[[../library/graph_coloring/erdos_1969_problems_results_chromatic_graph_theory/_index|source card]])
says that he and Hajnal cannot decide either question, while the version with
chromatic number $\aleph_2$ and subgraphs of chromatic number at most
$\aleph_1$ is easy. The erdosproblems.com commentary describes the Erdős--Hajnal
graph on $\omega_1^2$ with chromatic number $\aleph_1$ whose smaller subgraphs
are countably chromatic.

**First question.** A positive answer to it is a positive answer to the first
question of [[problems/graph_coloring/E0918/_index|Problem 918]]. A graph of
the kind asked for has $\aleph_2$ vertices and chromatic number $\aleph_2$,
and a set of $\aleph_1$ of its vertices has an order type of cardinality
$\aleph_1$, below $\omega_2$ and so below $\omega_2^2$, so the subgraph on
it is countably chromatic. In the model of Foreman and Laver, built from a
huge cardinal with GCH, every graph of size and chromatic number $\aleph_2$
has a subgraph of size and chromatic number $\aleph_1$, so no such graph
exists there, and relative to a huge cardinal ZFC + GCH does not prove that
one exists
([[problems/graph_coloring/E0919/claims/1988_02_01_foreman_laver|claim page]],
accepted on the refereed paper).

The converse needs a construction. Even a set of type $\omega_2$ has
$\aleph_2$ elements, so Problem 918(i) gives no direct coloring of it.
[[problems/graph_coloring/E0919/claims/2026_10_13_gupta|Gupta]] claims that
replacing each vertex with a row of type $\omega_2$ and restricting which
vertices can see later rows preserves chromatic number $\aleph_2$ and gives
the required colorings. This would transfer Baumgartner's positive model of
Problem 918(i) to the first question here.

**Second question.** Gupta claims that it suffices to start with a graph
on $\aleph_2$ vertices of any uncountable chromatic number whose subgraphs
on $\aleph_1$ vertices are countably colorable. He takes a tensor product
with the complete graph on $\omega_1$ before the row construction. Under
the continuum hypothesis the Erdős–Hajnal shift graph supplies such a
starting graph. No model refuting this existence statement is claimed.

**Search scope.** The erdosproblems.com problem page, discussion thread and
proof-claim tab as accessed 2026-09-05 (no comments, no proof claims); the held
sources [Er69b] and Shelah's 2012 paper on incompactness of the chromatic number
([[../library/graph_coloring/shelah_2012_incompactness_chromatic_number_graphs/_index|source card]]),
which does not treat order types and answers neither question; and the claim
pages of Problem 918. The 20 December 2026 reading also covered Gupta's
formal-conjectures submission, Palomar entry and Lean theorem statements.
No wider literature search or local proof replay is recorded.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/graph_coloring/erdos_1969_problems_results_chromatic_graph_theory/_index|erdos_1969_problems_results_chromatic_graph_theory]]
- [[../library/graph_coloring/gupta_2026_reductions_erdos_problem_919/_index|gupta_2026_reductions_erdos_problem_919]]
- [[../library/graph_coloring/shelah_2012_incompactness_chromatic_number_graphs/_index|shelah_2012_incompactness_chromatic_number_graphs]]
- [[../library/graph_coloring/shelah_2012_incompactness_chromatic_number_graphs/claim_1_1|shelah_2012_incompactness_chromatic_number_graphs / claim_1_1]]
- [[../library/graph_coloring/shelah_2012_incompactness_chromatic_number_graphs/claim_1_2|shelah_2012_incompactness_chromatic_number_graphs / claim_1_2]]
- [[../library/graph_coloring/shelah_2012_incompactness_chromatic_number_graphs/claim_2_2|shelah_2012_incompactness_chromatic_number_graphs / claim_2_2]]
- [[../library/graph_coloring/shelah_2012_incompactness_chromatic_number_graphs/conclusion_2_4|shelah_2012_incompactness_chromatic_number_graphs / conclusion_2_4]]

<!-- END problem library links -->
