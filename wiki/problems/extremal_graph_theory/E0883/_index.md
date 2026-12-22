---
name: problems/extremal_graph_theory/E0883
title: Problem 883
desc: |
  Above the triangle threshold the coprime graph contains every odd cycle
  up to length $n/3+1$ for every $n$. For each fixed $\ell\ge1$ it also
  contains $K(1,\ell,\ell)$ for all sufficiently large $n$.
tags:
- Number theory
- Graph theory
parts:
- odd_cycles
- tripartite
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T04:32:30Z
---

# Problem 883

[[problems/extremal_graph_theory/_index|..]]

[[problems/extremal_graph_theory/E0883/claims/_index|claims/]]: The 7 claim pages of Problem 883, one per claimant's result. The
problem's standing derives from them.

***

**Statement.** For $A\subseteq \{1,\ldots,n\}$ let $G(A)$ be the graph with
vertex set $A$, where two integers are joined by an edge if they are coprime.

Is it true that if

$$
\lvert A\rvert >\lfloor\tfrac{n}{2}\rfloor+\lfloor\tfrac{n}{3}\rfloor-\lfloor\tfrac{n}{6}\rfloor
$$

then $G(A)$ contains all odd cycles of length $\leq \frac{n}{3}+1$?

Is it true that, for every $\ell\geq 1$, if $n$ is sufficiently large and

$$
\lvert A\rvert >\lfloor\tfrac{n}{2}\rfloor+\lfloor\tfrac{n}{3}\rfloor-\lfloor\tfrac{n}{6}\rfloor
$$

then $G(A)$ must contain a complete $(1,\ell,\ell)$ triparite graph on $2\ell+1$
vertices?

**Statement (modified).** For $A\subseteq \{1,\ldots,n\}$ let $G(A)$ be the
graph with vertex set $A$, where two integers are joined by an edge if they are
coprime.

Is it true that if $n$ is sufficiently large and

$$
\lvert A\rvert >\lfloor\tfrac{n}{2}\rfloor+\lfloor\tfrac{n}{3}\rfloor-\lfloor\tfrac{n}{6}\rfloor
$$

then $G(A)$ contains all odd cycles of length $\leq \frac{n}{3}+1$?

Is it true that, for every $\ell\geq 1$, if $n$ is sufficiently large and

$$
\lvert A\rvert >\lfloor\tfrac{n}{2}\rfloor+\lfloor\tfrac{n}{3}\rfloor-\lfloor\tfrac{n}{6}\rfloor
$$

then $G(A)$ must contain a complete $(1,\ell,\ell)$ triparite graph on $2\ell+1$
vertices?

**Notes.** The first question at erdosproblems.com asks about every $n$.
In the
[proof-claims thread](https://www.erdosproblems.com/forum/thread/883/proof-claims)
on 29 July 2026 the curator said that sufficiently large $n$ were
intended and that the small cases were a subsidiary problem. The modified
Statement follows that reading. The exact wording and page in [Er98]
have not been checked. Theorem 1 of [ErSa97] treats large $n$ with an
unspecified positive constant $c$ in place of $1/6$ in the bound
$2cn+1$. The result for all $n$ below also settles the small cases.

**Formulation.** The first part, `odd_cycles`, asks for a simple cycle
of each prescribed length. Chords are allowed and the cycles may share
vertices. The second part, `tripartite`, is the same in both versions.
The cutoff may depend on $\ell$ and must work for every eligible $A$.
The copy may have extra edges within its parts.

**Status.** Both answers are yes in both formulations. Christopher
Hamilton's Lean proof of
[[problems/extremal_graph_theory/E0883/claims/2026_10_12_jentges|Cecil Jentges's odd-cycle result]]
gives every required length for every $n$.
[[problems/extremal_graph_theory/E0883/claims/1999_05_01_sarkozy|Gábor N. Sárközy]]
proved the tripartite assertion in 1999 with the two larger parts
growing with $n$.

**Source.** [erdosproblems.com/883](https://www.erdosproblems.com/883), accessed
2026-09-04 and 2026-10-06, with its proof-claims thread (source keys [Er98],
[ErSa97] and [Sa99]). Cite as: T. F. Bloom, Erdős Problem #883,
https://www.erdosproblems.com/883.

**References.**

- [Er98] Erdős, P., Some of my new and almost new problems and results in
  combinatorial number theory. Proceedings of the 1996 Eger number theory
  conference (1998). erdosproblems.com's third source key; [Sa99] cites it as
  its [5] and quotes in its introduction the passage that poses the second
  question, with the request to determine or estimate the largest possible
  $\ell$.
- [ErSa97] Erdős, Paul and Sárközy, Gábor N., On cycles in the coprime graph of
  integers. Electron. J. Combin. 4 (1997), no. 2, Research Paper 8,
  doi:10.37236/1323. Library card
  [[../library/extremal_graph_theory/erdos_1997_cycles_coprime_graph_integers/_index|erdos_1997_cycles_coprime_graph_integers]];
  Theorem 1 and the remark proposing $c=1/6$.
- [Sa99] Sárközy, Gábor N., Complete tripartite subgraphs in the coprime graph
  of integers. Discrete Math. 202 (1999), no. 1-3, 227--238,
  doi:10.1016/S0012-365X(98)00359-8 (received 16 October 1997, accepted 14
  September 1998). Library card
  [[../library/extremal_graph_theory/sarkozy_1999_complete_tripartite_subgraphs_coprime_graph_integers/_index|sarkozy_1999_complete_tripartite_subgraphs_coprime_graph_integers]];
  Theorem 1, Theorems 2 and 3 from which it is deduced, and the remark that
  the singleton class cannot be enlarged.

**Formalization.** Christopher Hamilton proves
[[../library/extremal_graph_theory/hamilton_2026_erdos883_lean/erdos_883_parts_i|part (i)]]
for every $n$ and
[[../library/extremal_graph_theory/hamilton_2026_erdos883_lean/erdos_883_parts_ii|part (ii)]]
for each fixed $\ell$. The
[formal-conjectures statement file](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/883.lean),
added on 2026-09-09, states the first question as `erdos_883.parts.i` for every
$n$, tagged `research open`, and the second as `erdos_883.parts.ii`, tagged
`research solved` with answer true and citing [Sa99], with no formal proof for
either in that version.
[[../library/extremal_graph_theory/baobingzhang_2026_erdos_883_part_ii/erdos_883_parts_ii|The baobingzhang submission]]
addresses the second question for fixed $\ell$. The
[Formal Conjectures submission](https://github.com/google-deepmind/formal-conjectures/pull/9158)
proposes a link to Hamilton's
[[../library/extremal_graph_theory/hamilton_2026_erdos883_lean/_index|Lean development]].

## Current assessment

**Odd cycles.** Write $L=2k+1$. The range $3\le L\le n/3+1$ is exactly
$1\le k\le\lfloor n/6\rfloor$. The range is empty for $n<6$ and first
requires a triangle at $n=6$. The bound $n/3+1$ gives the value $c=1/6$
proposed after
[[problems/extremal_graph_theory/E0883/claims/1996_12_02_erdos_sarkozy|Theorem 1 of Erdős and Sárközy]].

Hamilton adapts Jentges's matching argument. Choose $k+1$ odd vertices
with coprime endpoints. Order the interior vertices by weight and list
the available common neighbors of each consecutive pair. Hall's theorem
gives distinct representatives outside the chosen vertices. Inserting
one in each gap and joining the endpoints gives a simple $L$-cycle.

**Complete tripartite subgraphs.** In
[[../library/extremal_graph_theory/sarkozy_1999_complete_tripartite_subgraphs_coprime_graph_integers/theorem_1|Theorem 1]]
of [Sa99], Sárközy obtains $K(1,r,r)$ for
$r=\lfloor c\log n/\log\log\log n\rfloor$ with a constant $c>0$.
For each fixed $\ell$, eventually $r\ge\ell$. Keeping $\ell$ vertices
from each of the two large parts gives the required copy. Hamilton
proves the fixed-size conclusion directly by counting common neighbors.

**Other arguments for odd cycles.**
[[problems/extremal_graph_theory/E0883/claims/2026_07_27_della_pietra|Della Pietra]]
claims the value $c=1/6$ for large $n$ and its sharpness.
[[problems/extremal_graph_theory/E0883/claims/2026_10_05_bhattacharjee_mandal_bhattacharya|Bhattacharjee, Mandal and Bhattacharya]]
also claim the large-$n$ conclusion. They distinguish cases by the number
of missing even integers coprime to three.
[[problems/extremal_graph_theory/E0883/claims/2026_10_05_pan|Pan]]
claims the all-$n$ statement by supplementing a large-order argument with
finite certificates.
The
[[problems/extremal_graph_theory/E0883/claims/2026_12_06_zaileron|zaileron submission]]
claims a Lean proof for every order.

## Known results

The multiples of two or three up to $n$ induce a bipartite graph, with
even numbers on one side and odd multiples of three on the other. This
set has exactly the threshold size, so the strict inequality is necessary.
This graph has no triangle and hence no $K(1,\ell,\ell)$ for
$\ell\ge1$. Above the threshold,
[[../library/extremal_graph_theory/erdos_1997_cycles_coprime_graph_integers/theorem_1|Erdős and Sárközy]]
give a positive linear range of odd cycle lengths for large $n$.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/extremal_graph_theory/baobingzhang_2026_erdos_883_part_ii/_index|baobingzhang_2026_erdos_883_part_ii]]
- [[../library/extremal_graph_theory/baobingzhang_2026_erdos_883_part_ii/erdos_883_parts_ii|baobingzhang_2026_erdos_883_part_ii / erdos_883_parts_ii]]
- [[../library/extremal_graph_theory/bhattacharjee_mandal_bhattacharya_2026_odd_cycles_coprime_graphs_answer_question_erdos_sarkozy/_index|bhattacharjee_mandal_bhattacharya_2026_odd_cycles_coprime_graphs_answer_question_erdos_sarkozy]]
- [[../library/extremal_graph_theory/bhattacharjee_mandal_bhattacharya_2026_odd_cycles_coprime_graphs_answer_question_erdos_sarkozy/theorem_1_1|bhattacharjee_mandal_bhattacharya_2026_odd_cycles_coprime_graphs_answer_question_erdos_sarkozy / theorem_1_1]]
- [[../library/extremal_graph_theory/erdos_1997_cycles_coprime_graph_integers/_index|erdos_1997_cycles_coprime_graph_integers]]
- [[../library/extremal_graph_theory/erdos_1997_cycles_coprime_graph_integers/theorem_1|erdos_1997_cycles_coprime_graph_integers / theorem_1]]
- [[../library/extremal_graph_theory/erdos_1997_cycles_coprime_graph_integers/theorem_2|erdos_1997_cycles_coprime_graph_integers / theorem_2]]
- [[../library/extremal_graph_theory/erdos_1997_cycles_coprime_graph_integers/theorem_3|erdos_1997_cycles_coprime_graph_integers / theorem_3]]
- [[../library/extremal_graph_theory/hamilton_2026_erdos883_lean/_index|hamilton_2026_erdos883_lean]]
- [[../library/extremal_graph_theory/hamilton_2026_erdos883_lean/erdos_883_parts_i|hamilton_2026_erdos883_lean / erdos_883_parts_i]]
- [[../library/extremal_graph_theory/hamilton_2026_erdos883_lean/erdos_883_parts_ii|hamilton_2026_erdos883_lean / erdos_883_parts_ii]]
- [[../library/extremal_graph_theory/jentges_2026_ordered_weight_certificates_odd_cycles_dense_coprime_graphs/_index|jentges_2026_ordered_weight_certificates_odd_cycles_dense_coprime_graphs]]
- [[../library/extremal_graph_theory/jentges_2026_ordered_weight_certificates_odd_cycles_dense_coprime_graphs/theorem_1_1|jentges_2026_ordered_weight_certificates_odd_cycles_dense_coprime_graphs / theorem_1_1]]
- [[../library/extremal_graph_theory/sarkozy_1999_complete_tripartite_subgraphs_coprime_graph_integers/_index|sarkozy_1999_complete_tripartite_subgraphs_coprime_graph_integers]]
- [[../library/extremal_graph_theory/sarkozy_1999_complete_tripartite_subgraphs_coprime_graph_integers/theorem_1|sarkozy_1999_complete_tripartite_subgraphs_coprime_graph_integers / theorem_1]]
- [[../library/extremal_graph_theory/sarkozy_1999_complete_tripartite_subgraphs_coprime_graph_integers/theorem_2|sarkozy_1999_complete_tripartite_subgraphs_coprime_graph_integers / theorem_2]]
- [[../library/extremal_graph_theory/sarkozy_1999_complete_tripartite_subgraphs_coprime_graph_integers/theorem_3|sarkozy_1999_complete_tripartite_subgraphs_coprime_graph_integers / theorem_3]]
- [[../library/extremal_graph_theory/zaileron_2026_odd_cycles_dense_induced_coprime_graphs/_index|zaileron_2026_odd_cycles_dense_induced_coprime_graphs]]
- [[../library/extremal_graph_theory/zaileron_2026_odd_cycles_dense_induced_coprime_graphs/oma_solution|zaileron_2026_odd_cycles_dense_induced_coprime_graphs / oma_solution]]

<!-- END problem library links -->
