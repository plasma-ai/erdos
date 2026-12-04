---
name: problems/set_theory/E1068
title: Problem 1068
desc: |
  Asks whether every graph of chromatic number $\aleph_1$ contains a countable
  subgraph that is infinitely vertex-connected.
tags:
- Graph theory
- Set theory
- Chromatic number
status: solved
claim: disproved
created: 2026-09-04T09:17:27Z
updated: 2026-12-04T01:53:06Z
---

# Problem 1068

[[problems/set_theory/_index|..]]

[[problems/set_theory/E1068/claims/_index|claims/]]: The 1 claim page of Problem 1068, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Does every graph with chromatic number $\aleph_1$ contain a
countable subgraph which is infinitely vertex-connected?

**Formulation.** Under the erdosproblems.com definition of infinite connectivity
(any two vertices joined by infinitely many pairwise vertex-disjoint paths), a
subgraph with a single vertex qualifies vacuously, which would make the question
trivial. The question is read as its sources read it, as asking for a countably
infinite, infinitely connected subgraph. Bowler and Pitz pose it so in Remark
(3) of their note [BoPi24], for every uncountably chromatic graph. The
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/1068.lean)
requires at least two vertices in its definition of infinite connectivity, and
two vertices joined by infinitely many disjoint paths need infinitely many
vertices, so the formal statement is not trivial. The answer recorded below
concerns that reading.

**Status.** Disproved: the answer is no. A Lean proof by Will Howe, Grant
Huffman, Jensen Kohlmeyer and Liam Kruer, submitted in November 2026 to the
bounty site Conjectures.io under the handle JenW1N, constructs a graph of
chromatic number $\aleph_1$ in which no subgraph on at least two vertices,
countable or not, is infinitely connected. Its
[[problems/set_theory/E1068/claims/2026_11_15_howe_huffman_kohlmeyer_kruer|claim page]]
records how the proof was checked. erdosproblems.com labeled the problem open up
to 6 October 2026, when it stopped showing labels.

**Source.** [erdosproblems.com/1068](https://www.erdosproblems.com/1068),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1068,
https://www.erdosproblems.com/1068.

**References.**

- [BoPi24] N. Bowler and M. Pitz, A note on uncountably chromatic graphs.
  arXiv:2402.05984 (2024).
- [ErHa66] Erdős, P. and Hajnal, A., On chromatic number of graphs and
  set-systems. Acta Math. Acad. Sci. Hungar. (1966), 61-99.
- [So15] Soukup, Dániel T., Trees, ladders and graphs. J. Combin. Theory Ser. B
  (2015), 96-116.
- [Va99] Various, Some of Paul's favorite problems. Booklet produced for the
  conference "Paul Erdős and his mathematics", Budapest, July 1999 (1999).

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/1068.lean),
at the formal-conjectures commit of 2026-09-01, from which Conjectures.io builds
the commit its task pins. The accepted Lean proof proves the negation of that
statement with its answer marker read as true;
[[problems/set_theory/E1068/claims/2026_11_15_howe_huffman_kohlmeyer_kruer|its claim page]]
records its formal target and this corpus's rebuild and replay of the proof.

## Current assessment

Before 2026 the uncountable case was settled and the countable one was open.
Soukup [So15] constructed in ZFC a graph of chromatic number $\aleph_1$ with no
uncountable infinitely connected set of vertices
([[../library/set_theory/soukup_2015_trees_ladders_graphs/theorem_3_5|Theorem 3.5]]),
and Bowler and Pitz [BoPi24] gave a simpler graph with
[[../library/set_theory/bowler_2024_note_uncountably_chromatic_graphs/theorem_p1|the same property]].
Soukup's 2015 problem handout notes that the known examples contain countably
infinite complete subgraphs, which are infinitely connected; the section below
checks this for the Bowler–Pitz graph.
Soukup asked whether every graph of chromatic number $\aleph_1$ has an
infinitely connected set of vertices
([[../library/set_theory/soukup_2015_trees_ladders_graphs/problem_6_4|Problem 6.4]]),
and Bowler and Pitz asked for a countably infinite one
([[../library/set_theory/bowler_2024_note_uncountably_chromatic_graphs/remark_3|Remark (3)]]).

Howe, Huffman, Kohlmeyer and Kruer's 2026 graph answers both in the negative,
and it is the graph that the conjecture credited to Erdős and Hajnal in
[[../library/set_theory/soukup_2015_open_problems_around_uncountable_graphs/conjecture_1_1|Soukup's 2015 problem handout]]
asks for, read as asking for infinite subgraphs. Its vertices are pairs of a
node of a tree of height $\omega_1$, whose entries are finite sequences of
subsets of $\mathbb N$, and a sequence $b$ of subsets of $\mathbb N$; the vertex
over the node $t$ with sequence $b$ is joined, for each $n$, to one vertex above
$t$ that continues $t$ with the entry $(b(0),\ldots,b(n-1))$, chosen by the set
$b(n)$ through an enumeration of all such vertices. Coloring by height uses
$\aleph_1$ colors. Against a coloring by $\mathbb N$, a node above which every
occurring color keeps occurring, and a sequence $b$ chosen by diagonalization,
give an edge with both ends of one color. In any set $W$ of vertices inducing a
connected subgraph, a vertex of least height is the only vertex of $W$ at its
node and separates neighbors that continue that node by different entries, so
the subgraph is not infinitely connected. The graph has continuum many vertices.
The authors' manuscript, *A counterexample to Erdős problem 1068* (dated 11
November 2026), has not been refereed; the research notes below give a written
account of the proof, made from the Lean file.

## A countable clique in the Bowler–Pitz graph

Use the tree and edge definition in Section 2 of
[[../library/set_theory/bowler_2024_note_uncountably_chromatic_graphs/_index|Bowler and Pitz's note]].
A vertex is an injective sequence of countable ordinal length in the positive
integers, with infinite complement. For a successor-length sequence $s$, write
$s^\star$ for its predecessor and $\operatorname{last}(s)$ for its last value.
An edge joins $t$ to $s^\star$ when $s\le t$ and
$\operatorname{last}(s)=\min(\operatorname{im}(t)\setminus
\operatorname{im}(s^\star))$.

For $n\ge0$, let $t_n=(2,4,\ldots,2n)$, including the empty sequence.
Each $t_n$ is a vertex. If $m<n$, choose $s=t_{m+1}$. Then $s\le t_n$,
$s^\star=t_m$, and the required minimum is $2m+2$, exactly the last
value of $s$. Thus every two distinct $t_n$ are adjacent. Their induced
$K_\omega$ is infinitely vertex-connected: any two vertices have infinitely
many internally disjoint two-edge paths through the other clique vertices.
This particular graph therefore has the subgraph sought in the question.

Conversely, obtaining an $n$-connected subgraph separately for every finite
$n$ does not by itself give an infinite one. The disjoint union of finite
cliques of unbounded orders has the former property and no infinite connected
subgraph. Its chromatic number is only $\aleph_0$, so it is an obstruction
to that quantifier exchange, not a counterexample to this problem.

## Research

[[research/erdos_1068/lean_counterexample_reconstruction|A written account of the counterexample]]
reconstructs the Lean proof as a mathematical argument, step by step, with a
map from each step to the declaration that proves it.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/set_theory/bowler_2024_note_uncountably_chromatic_graphs/_index|bowler_2024_note_uncountably_chromatic_graphs]]
- [[../library/set_theory/bowler_2024_note_uncountably_chromatic_graphs/remark_3|bowler_2024_note_uncountably_chromatic_graphs / remark_3]]
- [[../library/set_theory/bowler_2024_note_uncountably_chromatic_graphs/theorem_p1|bowler_2024_note_uncountably_chromatic_graphs / theorem_p1]]
- [[../library/set_theory/erdos_1966_chromatic_number_graphs_set_systems/_index|erdos_1966_chromatic_number_graphs_set_systems]]
- [[../library/set_theory/erdos_1966_chromatic_number_graphs_set_systems/assertion_p77|erdos_1966_chromatic_number_graphs_set_systems / assertion_p77]]
- [[../library/set_theory/soukup_2015_open_problems_around_uncountable_graphs/_index|soukup_2015_open_problems_around_uncountable_graphs]]
- [[../library/set_theory/soukup_2015_open_problems_around_uncountable_graphs/conjecture_1_1|soukup_2015_open_problems_around_uncountable_graphs / conjecture_1_1]]
- [[../library/set_theory/soukup_2015_trees_ladders_graphs/_index|soukup_2015_trees_ladders_graphs]]
- [[../library/set_theory/soukup_2015_trees_ladders_graphs/problem_6_4|soukup_2015_trees_ladders_graphs / problem_6_4]]
- [[../library/set_theory/soukup_2015_trees_ladders_graphs/theorem_3_5|soukup_2015_trees_ladders_graphs / theorem_3_5]]

<!-- END problem library links -->
