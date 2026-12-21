---
name: problems/extremal_graph_theory/E0883
title: Problem 883
desc: |
  Asks whether a set $A\subseteq\{1,\ldots,n\}$ above the triangle threshold of
  the coprime graph forces all odd cycles up to length $n/3+1$ and, for large
  $n$, complete $(1,\ell,\ell)$ tripartite subgraphs. Sárközy settled the second
  in 1999.
tags:
- Number theory
- Graph theory
parts:
- odd_cycles
- tripartite
status: claimed
claim: proved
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

**Notes.** The erdosproblems.com wording of the first question carries no
largeness quantifier. On the problem's proof-claims thread (29 July 2026) the
erdosproblems.com curator wrote that the question was meant for sufficiently
large $n$, with the small cases a subsidiary problem, and the modified Statement
follows that reading. What Erdős printed in [Er98], the erdosproblems.com source
for the question, is not recorded: the paper is not held, so its wording, its
page and whether it carries a largeness quantifier have not been read. The
question refines Theorem 1 of [ErSa97], which is asymptotic: it holds for
$n\ge n_0$ with an unspecified constant $c$ in place of $1/6$. The
all-$n$ claims of Pan, Jentges and the account zaileron also address the
small cases in the erdosproblems.com wording.

**Formulation.** The two questions are the problem's parts, `odd_cycles` and
`tripartite`. The erdosproblems.com wording of the first question has no
sufficiently-large quantifier, and the modified Statement adds one. The result
it refines,
[[problems/extremal_graph_theory/E0883/claims/1996_12_02_erdos_sarkozy|Theorem 1 of Erdős and Sárközy]],
is stated for $n\ge n_0$ with an unspecified constant $c$ in place of $1/6$, and
its authors' remark proposes $c=1/6$ as the best value. The second question, on
complete tripartite subgraphs, is answered by Theorem 1 of [Sa99]: there are
constants $c,n_0$ such that for $n\ge n_0$ and $A\subseteq\{1,\ldots,n\}$ with
$|A|>\lfloor n/2\rfloor+\lfloor n/3\rfloor-\lfloor n/6\rfloor$, the graph $G(A)$
contains $K(1,\ell,\ell)$ with $\ell=\lfloor c\log n/\log\log\log n\rfloor$;
since this $\ell$ tends to infinity, every fixed $\ell$ is reached once $n$ is
large, which is what the question asks. The erdosproblems.com commentary credits
[Sa99] with the weaker bound $\ell\gg\log n/\log\log n$, and Della Pietra's
manuscript of 27 July 2026 (p. 1) also records the second question as settled by
[Sa99]. The result is recorded on the claim page
[[problems/extremal_graph_theory/E0883/claims/1999_05_01_sarkozy|Sárközy's Theorem 1]].

**Status.** Sárközy proved the tripartite assertion in 1999. Della Pietra
and, separately, Bhattacharjee, Mandal and Bhattacharya claim the odd cycles
for all sufficiently large $n$. Pan, Jentges and the account zaileron claim
them for every $n$.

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

**Formalization.** The
[formal-conjectures statement file](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/883.lean),
added on 2026-09-09, states the first question as `erdos_883.parts.i` for every
$n$, tagged `research open`, and the second as `erdos_883.parts.ii`, tagged
`research solved` with answer true and citing [Sa99], with no formal proof for
either in that version.
[[../library/extremal_graph_theory/baobingzhang_2026_erdos_883_part_ii/erdos_883_parts_ii|The baobingzhang submission]]
addresses the second question for fixed $\ell$. Christopher Hamilton's
[[../library/extremal_graph_theory/hamilton_2026_erdos883_lean/_index|Lean development]]
addresses both questions, the first for every $n$. The
[Formal Conjectures submission](https://github.com/google-deepmind/formal-conjectures/pull/9158)
proposes a link to that development. The other Lean submissions are
described on the respective claim pages below.

## Current assessment

The second question, the part `tripartite`, follows from
[[problems/extremal_graph_theory/E0883/claims/1999_05_01_sarkozy|Sárközy's Theorem 1]]
(Discrete Math. 202 (1999), 227--238). For `odd_cycles`,
[[problems/extremal_graph_theory/E0883/claims/1996_12_02_erdos_sarkozy|Theorem 1 of Erdős and Sárközy]]
gives lengths up to $2cn+1$ for large $n$ and some $c>0$. The requested
value is $c=1/6$. The modified question asks for this only at large $n$.

[[problems/extremal_graph_theory/E0883/claims/2026_07_27_della_pietra|Della Pietra]]
claims this value and its sharpness.
[[problems/extremal_graph_theory/E0883/claims/2026_10_05_bhattacharjee_mandal_bhattacharya|Bhattacharjee, Mandal and Bhattacharya]]
also claim the large-$n$ conclusion. They distinguish cases by the number
of missing even integers coprime to three.
[[problems/extremal_graph_theory/E0883/claims/2026_10_05_pan|Pan]]
claims the all-$n$ statement by supplementing a large-order argument with
finite certificates.
[[problems/extremal_graph_theory/E0883/claims/2026_10_12_jentges|Jentges]]
claims the same result using ordered weights to find distinct connecting
vertices. The
[[problems/extremal_graph_theory/E0883/claims/2026_12_06_zaileron|zaileron submission]]
claims a Lean proof for every order.

The comparison covers the manuscripts, posting records and Lean statements
identified on the claim pages. It does not include independent proof
verification or a Lean replay here.

## Known results

The multiples of two or three up to $n$ induce a bipartite graph, with
even numbers on one side and odd multiples of three on the other. This
set has exactly the threshold size, so the strict inequality is necessary.
Above the threshold,
[[../library/extremal_graph_theory/erdos_1997_cycles_coprime_graph_integers/theorem_1|Erdős and Sárközy]]
give a positive linear range of odd cycle lengths for large $n$, and
[[../library/extremal_graph_theory/sarkozy_1999_complete_tripartite_subgraphs_coprime_graph_integers/theorem_1|Sárközy]]
gives a tripartite subgraph with both larger classes growing with $n$.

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
