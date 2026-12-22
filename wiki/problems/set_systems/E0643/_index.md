---
name: problems/set_systems/E0643
title: Problem 643
desc: |
  Asks to estimate how many edges force a $t$-uniform hypergraph on $n$ vertices
  to have four edges $A,B,C,D$ with $A\cup B=C\cup D$ and
  $A\cap B=C\cap D=\emptyset$.
tags:
- Graph theory
- Hypergraphs
parts:
- three_uniform
- higher_uniformity
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T00:51:06Z
---

# Problem 643

[[problems/set_systems/_index|..]]

[[problems/set_systems/E0643/claims/_index|claims/]]: The 4 claim pages of Problem 643, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Let $f(n;t)$ be minimal such that if a $t$-uniform hypergraph on
$n$ vertices contains at least $f(n;t)$ edges then there must be four edges
$A,B,C,D$ such that

$$
A\cup B= C\cup D
$$

and

$$
A\cap B=C\cap D=\emptyset.
$$

Estimate $f(n;t)$ - in particular, is it true that for $t\geq 3$

$$
f(n;t)=(1+o(1))\binom{n}{t-1}?
$$

**Status.** Yes. For every fixed $t\ge3$ the ratio of $f(n;t)$ to
$\binom n{t-1}$ tends to one.
[[problems/set_systems/E0643/claims/2026_09_29_liu|Yilin Liu]]
claimed this asymptotic for the whole range.
[[problems/set_systems/E0643/claims/2026_12_01_leung|Mira Leung]]
proved it in Lean by adapting Zhang's argument for triples and
Huang, Ma and Yang's argument for $t\ge4$.

**Source.** [erdosproblems.com/643](https://www.erdosproblems.com/643), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #643,
https://www.erdosproblems.com/643.

**References.**

- [Fu84] Füredi, Z., Hypergraphs in which all disjoint pairs have distinct
  unions. Combinatorica (1984), 161-168.
- [PiVe09] Pikhurko, Oleg and Verstraëte, Jacques, The maximum size of
  hypergraphs without generalized 4-cycles. J. Combin. Theory Ser. A (2009),
  637-649.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/643.lean).
Liu supplies a Lean development for all $t\ge3$.
[[../library/set_systems/uyar_2026_exact_turan_number_generalized_4_cycles_erdos_problem_643/exact_t_ge_four|The proof archived by Uyar]]
targets the exact count for $t\ge4$.
[[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_643|Leung's formalization]]
proves the leading term for every fixed positive $t$, including
$f(n;1)\sim n$ and $f(n;2)\sim n^{3/2}/2$.

## Current assessment

Write $g_t(n)$ for the maximum number of edges avoiding the configuration
of four distinct edges. The threshold in the Statement is
$f(n;t)=g_t(n)+1$. For $n\ge t\ge3$,
[[../library/set_systems/furedi_1984_hypergraphs_which_all_disjoint_pairs_have/theorem_1_2|Füredi's Theorem 1.2]]
gives

$$
\binom{n-1}{t-1}+\left\lfloor\frac{n-1}{t}\right\rfloor
\le g_t(n)<\frac72\binom n{t-1}.
$$

The lower construction consists of a full star and a maximum matching
on the remaining vertices. The star alone has
$\binom{n-1}{t-1}=(1-(t-1)/n)\binom n{t-1}$ edges. For fixed $t\ge3$
Leung obtains the matching leading term by discharging for triples
and by local star estimates and a deletion lemma for larger $t$.
The restriction to fixed $t$ matters. For $t=n$ the sole possible edge
gives $f(n;n)=2$, whereas $\binom n{n-1}=n$.

[[problems/set_systems/E0643/claims/2026_09_29_liu|Liu's Theorem 1]]
of 29 September 2026 claims $g_3(n)\le\binom n2$ for all $n$ and equality
in Füredi's lower bound for every fixed $t\ge4$ and all sufficiently
large $n$. Both bounds are sharper than the asymptotic.

[[problems/set_systems/E0643/claims/2026_09_29_huang_ma_yang|Huang, Ma and Yang]]
also claim the eventual exact formula and a classification of extremal
families for $t\ge4$ in their preprint of 29 September.
[[problems/set_systems/E0643/claims/2026_10_25_zhang|Zhang's preprint]]
of 25 October claims the triple bound with equality for $n\ge5$ and
$n\equiv1,5\pmod{20}$. These results give no general exact formula for
triples.

The sources examined include erdosproblems.com, the two arXiv preprints,
Liu's manuscript and prize submission, formal-conjectures, Palomar,
Uyar's archive and Leung's project.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/_index|leung_2026_formal_conjectures_proofs]]
- [[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_643|leung_2026_formal_conjectures_proofs / erdos_643]]
- [[../library/set_systems/furedi_1984_hypergraphs_which_all_disjoint_pairs_have/_index|furedi_1984_hypergraphs_which_all_disjoint_pairs_have]]
- [[../library/set_systems/furedi_1984_hypergraphs_which_all_disjoint_pairs_have/conjecture_1_4|furedi_1984_hypergraphs_which_all_disjoint_pairs_have / conjecture_1_4]]
- [[../library/set_systems/furedi_1984_hypergraphs_which_all_disjoint_pairs_have/example_1_3|furedi_1984_hypergraphs_which_all_disjoint_pairs_have / example_1_3]]
- [[../library/set_systems/furedi_1984_hypergraphs_which_all_disjoint_pairs_have/lemma_3_3|furedi_1984_hypergraphs_which_all_disjoint_pairs_have / lemma_3_3]]
- [[../library/set_systems/furedi_1984_hypergraphs_which_all_disjoint_pairs_have/proposition_6_1|furedi_1984_hypergraphs_which_all_disjoint_pairs_have / proposition_6_1]]
- [[../library/set_systems/furedi_1984_hypergraphs_which_all_disjoint_pairs_have/theorem_1_2|furedi_1984_hypergraphs_which_all_disjoint_pairs_have / theorem_1_2]]
- [[../library/set_systems/liu_2026_extremal_uniform_hypergraphs_distinct_unions_disjoint_edges/_index|liu_2026_extremal_uniform_hypergraphs_distinct_unions_disjoint_edges]]
- [[../library/set_systems/liu_2026_extremal_uniform_hypergraphs_distinct_unions_disjoint_edges/theorem_1|liu_2026_extremal_uniform_hypergraphs_distinct_unions_disjoint_edges / theorem_1]]
- [[../library/set_systems/pikhurko_2009_maximum_size_hypergraphs_without_generalized_4/_index|pikhurko_2009_maximum_size_hypergraphs_without_generalized_4]]
- [[../library/set_systems/pikhurko_2009_maximum_size_hypergraphs_without_generalized_4/lemma_3|pikhurko_2009_maximum_size_hypergraphs_without_generalized_4 / lemma_3]]
- [[../library/set_systems/pikhurko_2009_maximum_size_hypergraphs_without_generalized_4/theorem_1|pikhurko_2009_maximum_size_hypergraphs_without_generalized_4 / theorem_1]]
- [[../library/set_systems/pikhurko_2009_maximum_size_hypergraphs_without_generalized_4/theorem_2|pikhurko_2009_maximum_size_hypergraphs_without_generalized_4 / theorem_2]]
- [[../library/set_systems/uyar_2026_exact_turan_number_generalized_4_cycles_erdos_problem_643/_index|uyar_2026_exact_turan_number_generalized_4_cycles_erdos_problem_643]]
- [[../library/set_systems/uyar_2026_exact_turan_number_generalized_4_cycles_erdos_problem_643/exact_t_ge_four|uyar_2026_exact_turan_number_generalized_4_cycles_erdos_problem_643 / exact_t_ge_four]]
- [[../library/set_systems/zhang_2026_extremal_3_uniform_hypergraphs_without_generalized/_index|zhang_2026_extremal_3_uniform_hypergraphs_without_generalized]]
- [[../library/set_systems/zhang_2026_extremal_3_uniform_hypergraphs_without_generalized/theorem_1_3|zhang_2026_extremal_3_uniform_hypergraphs_without_generalized / theorem_1_3]]
- [[../library/set_systems/zhang_2026_extremal_3_uniform_hypergraphs_without_generalized/theorem_1_4|zhang_2026_extremal_3_uniform_hypergraphs_without_generalized / theorem_1_4]]

<!-- END problem library links -->
