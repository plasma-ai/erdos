---
name: problems/extremal_graph_theory/E0060
title: Problem 60
desc: |
  Asks whether every graph on $n$ vertices with more than $\mathrm{ex}(n;C_4)$
  edges contains $\gg n^{1/2}$ copies of $C_4$.
tags:
- Graph theory
- Cycles
status: claimed
claim: disproved
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T04:32:30Z
---

# Problem 60

[[problems/extremal_graph_theory/_index|..]]

[[problems/extremal_graph_theory/E0060/claims/_index|claims/]]: The 2 claim pages of Problem 60, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Does every graph on $n$ vertices with $>\mathrm{ex}(n;C_4)$ edges
contain $\gg n^{1/2}$ many copies of $C_4$?

**Status.**
[[problems/extremal_graph_theory/E0060/claims/2026_11_13_howe_huffman_kohlmeyer_kruer|Howe, Huffman, Kohlmeyer and Kruer]]
claim a negative answer. Along a sequence of powers of four $q$ they
claim graphs on $n=q^2+q+2$ vertices with one edge above the extremal
number and $o(\sqrt n)$ four-cycles. At the neighboring orders $q^2+q+1$
for large powers of two, He, Ma and Yang proved the proposed lower bound.

**Source.** [erdosproblems.com/60](https://www.erdosproblems.com/60), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #60,
https://www.erdosproblems.com/60.

**References.**

- [HeMaYa21] He, J. and Ma, J. and Yang, T., Some extremal results on 4-cycles.
  J. Combin. Theory Ser. B 149 (2021), 92-108.

**Formalization.**
[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/60.lean)
states the uniform lower bound.
[[../library/extremal_graph_theory/howe_et_al_2026_four_cycles_one_edge_above_extremal_threshold/disproof|Howe, Huffman, Kohlmeyer and Kruer's Lean theorem]]
and
[[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_60|Mira Leung's formalization]]
state its negation.

## Current assessment

Let $h(n)$ be the minimum number of copies of $C_4$ in a graph with $n$
vertices and exactly $\mathrm{ex}(n;C_4)+1$ edges. Copies may have chords.
Deleting edges cannot create copies, so the question of Erdős and
Simonovits is equivalent to asking whether $\liminf h(n)/\sqrt n>0$.

[[../library/extremal_graph_theory/howe_et_al_2026_four_cycles_one_edge_above_extremal_threshold/theorem_1_1|Howe, Huffman, Kohlmeyer and Kruer]]
claim this lower limit is zero. Their construction at $q^2+q+2$ vertices
does not require the exact extremal number. They argue that along a
subsequence one can either split a vertex in a polarity graph or add one
edge to an extremal graph so that only $o(q)$ four-cycles result. This
does not decide whether two copies are guaranteed. The positive two-copy
statement in Formal Conjectures carries `sorry` and conflicts with the
announcement reported below.

The sources examined include the erdosproblems.com page and thread,
the arXiv and Crossref records of [HeMaYa21], and, on 20 December 2026,
the preprints below, Formal Conjectures, Conjectures.io, the authors'
submission, the Palomar listing and Leung's Lean statement. The disproof
was read at statement depth with selected proof steps. Neither Lean
development was replayed here.

## Known results

- [[problems/extremal_graph_theory/E0060/claims/2019_12_02_he_ma_yang|He, Ma and Yang]]
  proved $h(q^2+q+1)=q-1$ for $q=2^k$, $k\ge40$. Their edge-count
  theorem holds for all large even $q$. For powers of two the polarity
  graph and Füredi's bound give the required equality
  $\mathrm{ex}(q^2+q+1;C_4)=q(q+1)^2/2$.
- Their
  [[../library/extremal_graph_theory/he_ma_yang_2019_stability_supersaturation_4_cycles/proposition_10_3|Proposition 10.3]]
  gives $h(q^2+q+2)=1$ if their conjectured extremal number holds.
  [[../library/extremal_graph_theory/ning_zhai_2021_counting_substructures_eigenvalues_ii_quadrilaterals/announcement_p2|Ning and Zhai]]
  report that He, Ma and Yang announced the failure of the two-copy
  conjecture for large $q=4^k$ in 2021. They cite a talk by Tianchi Yang
  and give no proof of the announcement.
- [Robert Huynh](https://github.com/roberthuynh/erdos/tree/3d4c55e12089be819566ba0958e3cb1310365d69/problems/60)
  claims in his README that with $t$ extra edges at $q^2+q+1$ vertices
  the minimum is $t(q-1)$ for powers of two $q\ge10^{16}$ and
  $1\le t\le10^{-8}q$.
- [Zhenyu Sun](https://hexagonmath.org/2611.00176v2) claims
  $h(q^2+q)=q-1$ for $q=2^k$ with $k\ge40$ (abstract only).
- [[problems/extremal_graph_theory/E0060/claims/2026_11_13_howe_huffman_kohlmeyer_kruer|Howe, Huffman, Kohlmeyer and Kruer]]
  claim $h(q^2+q+2)=o(q)$ along an increasing sequence of powers of four.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/extremal_graph_theory/he_ma_yang_2019_stability_supersaturation_4_cycles/_index|he_ma_yang_2019_stability_supersaturation_4_cycles]]
- [[../library/extremal_graph_theory/he_ma_yang_2019_stability_supersaturation_4_cycles/corollary_1_6|he_ma_yang_2019_stability_supersaturation_4_cycles / corollary_1_6]]
- [[../library/extremal_graph_theory/he_ma_yang_2019_stability_supersaturation_4_cycles/proposition_10_3|he_ma_yang_2019_stability_supersaturation_4_cycles / proposition_10_3]]
- [[../library/extremal_graph_theory/he_ma_yang_2019_stability_supersaturation_4_cycles/theorem_1_5|he_ma_yang_2019_stability_supersaturation_4_cycles / theorem_1_5]]
- [[../library/extremal_graph_theory/howe_et_al_2026_four_cycles_one_edge_above_extremal_threshold/_index|howe_et_al_2026_four_cycles_one_edge_above_extremal_threshold]]
- [[../library/extremal_graph_theory/howe_et_al_2026_four_cycles_one_edge_above_extremal_threshold/disproof|howe_et_al_2026_four_cycles_one_edge_above_extremal_threshold / disproof]]
- [[../library/extremal_graph_theory/howe_et_al_2026_four_cycles_one_edge_above_extremal_threshold/theorem_1_1|howe_et_al_2026_four_cycles_one_edge_above_extremal_threshold / theorem_1_1]]
- [[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_60|leung_2026_formal_conjectures_proofs / erdos_60]]
- [[../library/extremal_graph_theory/ning_zhai_2021_counting_substructures_eigenvalues_ii_quadrilaterals/_index|ning_zhai_2021_counting_substructures_eigenvalues_ii_quadrilaterals]]
- [[../library/extremal_graph_theory/ning_zhai_2021_counting_substructures_eigenvalues_ii_quadrilaterals/announcement_p2|ning_zhai_2021_counting_substructures_eigenvalues_ii_quadrilaterals / announcement_p2]]
- [[../library/graph_coloring/erdos_1988_some_aspects_my_work_gabriel_dirac/_index|erdos_1988_some_aspects_my_work_gabriel_dirac]]
- [[../library/graph_coloring/erdos_1988_some_aspects_my_work_gabriel_dirac/conjecture_p114|erdos_1988_some_aspects_my_work_gabriel_dirac / conjecture_p114]]

<!-- END problem library links -->
