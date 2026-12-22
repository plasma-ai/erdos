---
name: problems/ramsey_theory/E0550
title: Problem 550
desc: |
  Asks for a proof that, for large $n$, every tree $T$ on $n$ vertices and the
  complete multipartite graph $G$ with class sizes $m_1\le\cdots\le m_k$ satisfy
  $R(T,G)\le(\chi(G)-1)(R(T,K_{m_1,m_2})-1)+m_1$.
tags:
- Graph theory
- Ramsey theory
status: solved
claim: proved
erdosproblems_label: open (Lean)
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T05:43:40Z
---

# Problem 550

[[problems/ramsey_theory/_index|..]]

[[problems/ramsey_theory/E0550/claims/_index|claims/]]: The 4 claim pages of Problem 550, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $m_1\leq\cdots\leq m_k$ and $n$ be sufficiently large. If $T$
is a tree on $n$ vertices and $G$ is the complete multipartite graph with vertex
class sizes $m_1,\ldots,m_k$ then prove that

$$
R(T,G)\leq (\chi(G)-1)(R(T,K_{m_1,m_2})-1)+m_1.
$$

**Formulation.** The erdosproblems.com wording of 2026-09-17 (the page shows no
last-edited date). $\chi(G)=k$ for the complete
$k$-partite graph, so the right side is $(k-1)(R(T,K_{m_1,m_2})-1)+m_1$. The
erdosproblems.com sentence leaves open whether "sufficiently large" qualifies
$n$ alone. Li's paper and the formal-conjectures statement both fix $k\ge2$
and $1\le m_1\le\dots\le m_k$ first and take $n\ge n_0(m_1,\dots,m_k)$.
This page reads the question that way. For $m_1=\dots=m_k=1$ the graph
$G$ is $K_k$, $R(T,K_{1,1})=n$ and the right side is $(k-1)(n-1)+1$,
Chvátal's exact value. For $n\ge m_1$, Burr's canonical coloring gives
$R(T,G)\ge(k-1)(n-1)+m_1$ (Li, p. 1, equation (1)). Thus the excess
over this lower bound is at most $(k-1)(R(T,K_{m_1,m_2})-n)$, which
is $k-1$ times the two-class excess $R(T,K_{m_1,m_2})-(n-1+m_1)$
plus $(k-1)(m_1-1)$.

**Status.** The inequality holds for fixed part sizes and every
sufficiently large tree, with no degree restriction. The proof combines
[[problems/ramsey_theory/E0550/claims/2026_06_22_li|Eric Li's argument]]
with a restricted tree embedding by Plasma AI in place of the false
Lemma 3.1 of Li's first version.

**Source.** [erdosproblems.com/550](https://www.erdosproblems.com/550),
accessed 2026-09-17: the problem page (OPEN, marked as not resolvable by a
finite computation; no last-edited date; source key
[EFRS85]), its seven-comment discussion thread (23--24 June 2026) and its
proof-claim tab with one full-proof claim (submitted 17 July 2026).
erdosproblems.com cites [Ch77] in its commentary. Cite as: T. F. Bloom, Erdős
Problem #550, https://www.erdosproblems.com/550, accessed 2026-09-17.
An archived erdosproblems.com snapshot on the morning of 18 September
still showed OPEN. The date of the later OPEN (LEAN) label is unknown.

**References.**

- [EFRS85] Erdős, P., Faudree, R. J., Rousseau, C. C. and Schelp, R. H.,
  Multipartite graph--sparse graph Ramsey numbers. Combinatorica 5 (1985),
  no. 4, 311--318, doi:10.1007/BF02579245. The erdosproblems.com source key.
  Library home:
  [[../library/ramsey_theory/erdos_1985_multipartite_graph_sparse_graph_ramsey_numbers/_index|erdos_1985_multipartite_graph_sparse_graph_ramsey_numbers]]
  (the Rényi archive's scan `1985-15.pdf`; Theorem 1, p. 313; the
  Corollary and Theorem 3, p. 316; the questions of p. 317; the card
  carries the row for this problem). The paper does not state the
  problem's inequality.
- [EFRS89] Erdős, P., Faudree, R. J., Rousseau, C. C. and Schelp, R. H.,
  Multipartite graph--tree Ramsey numbers. Graph theory and its applications:
  East and West (Jinan, 1986), Ann. New York Acad. Sci. 576 (1989), 146--154.
  Li (p. 2) locates the question as "(2) of [7, p. 153]", Li's [7] being this
  paper. Library home:
  [[../library/ramsey_theory/erdos_1989_multipartite_graph_tree_ramsey_numbers/_index|erdos_1989_multipartite_graph_tree_ramsey_numbers]]
  (the Rényi archive's scan `1989-12.pdf`; question (2), p. 153, and the
  Theorem of p. 147; the card quotes question (2) in full and carries the
  row for this problem).
- [Ch77] Chvátal, V., Tree-complete graph Ramsey numbers. J. Graph Theory 1
  (1977), 93, doi:10.1002/jgt.3190010118. The one-page note proving
  $R(T,K_m)=(m-1)(n-1)+1$. Not held; no open copy was found on 2026-09-17.
  The statement is attested in [BuEr76] (p. 248, proof of Theorem 2.1) and
  in [Li26] p. 1.
- [Li26] Li, E., A resolution of Erdős Problem 550 on tree versus complete
  multipartite Ramsey numbers. arXiv:2606.23659 (v1 22 June 2026, 20 pp.,
  the version cited; v2 2 August 2026, 26 pp., "The proof has been formally
  verified in Lean" per its listing, not held). Preprint. Theorem 1.1 and
  (3), p. 2;
  the acknowledgments, p. 20. Library home:
  [[../library/ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/_index|li_2026_resolution_erdos_problem_550_tree_versus]].
- [BuEr76] Burr, S. A. and Erdős, P., Extremal Ramsey theory for graphs.
  Utilitas Math. 9 (1976), 247--258; the proof of Theorem 2.1, p. 248, quotes
  Chvátal's theorem. Library home:
  [[../library/ramsey_theory/burr_1976_extremal_ramsey_theory_graphs/_index|burr_1976_extremal_ramsey_theory_graphs]].

**Formalization.** The
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/cbee53b0ccb3bacf2d9e9b2bf2eea493a373b22c/FormalConjectures/ErdosProblems/550.lean)
of 17 September 2026 fixes $k\ge2$ and a nondecreasing list of positive
class sizes before quantifying over all sufficiently large $n$ and all
trees on $n$ vertices. The
[18 September file](https://github.com/google-deepmind/formal-conjectures/blob/b8efdd3dbdf7aababb31f9c8db6bf346e2a70c7e/FormalConjectures/ErdosProblems/550.lean)
marks `erdos_550` as `research solved` and links a port of Li's Lean
development. The
[[problems/ramsey_theory/E0550/claims/2026_06_22_li|claim page]]
identifies the two developments. Neither was built or audited here.

## Current assessment

The question appears as
[[../library/ramsey_theory/erdos_1989_multipartite_graph_tree_ramsey_numbers/question_p153|question (2) on p. 153 of EFRS89]].
It fixes the class sizes. The ordering follows the paper's convention
on pp. 146–147 and 149. The 1985 paper cited on erdosproblems.com gives
the uniform asymptotic used below.

For $k=2$ the assertion follows from $m_1\ge1$.
[[problems/ramsey_theory/E0550/claims/1977_03_01_chvatal|Chvátal]]
proved the all-singleton case for every $n$. Erdős, Faudree, Rousseau
and Schelp proved the large-tree case of
[[problems/ramsey_theory/E0550/claims/1985_12_01_erdos_faudree_rousseau_schelp|bounded maximum degree]].
Here the threshold can depend on the degree bound as well as the
part sizes. Their 1989 paper states the large-tree bound for
[[problems/ramsey_theory/E0550/claims/1989_12_01_erdos_faudree_rousseau_schelp|one singleton part]]
without a degree restriction.

**General bound.** Put $q=k-1$, $a=m_1$, $H=K_{m_1,m_2}$ and $r=R(T,H)$.
For $q\ge2$, suppose that a red–blue coloring of $K_{q(r-1)+a}$ has
neither a red $G$ nor a blue $T$. The
[[../library/ramsey_theory/erdos_1985_multipartite_graph_sparse_graph_ramsey_numbers/corollary_p316|1985 corollary]]
gives $r=n+o(n)$ uniformly in $T$. Li's
[[../library/ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/theorem_3_2|density bound]]
forces the red graph to have at least the Turán number of edges
for $q$ parts up to an $o(n^2)$ error.

In v1 this step invokes a
[[../library/ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/lemma_3_1|false general embedding lemma]].
Its degree tests need not leave space for the cut vertices of the tree.
Plasma AI's [restricted argument](claims/evidence/assets/whole_claim/embedding.md)
uses boundedly many regularity clusters of size $s$ proportional to $n$.
It cuts the tree at $o(s)$ vertices, then allocates the remaining
subtrees to matched cluster pairs. It controls both the number of
available neighbors for the roots and the load on each side of a pair.

Stability leaves $q$ large parts free of red $H$ after removing $o(n)$
vertices. Li's
[[../library/ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/theorem_5_2|compactness theorem]]
allows all but at most $a-1$ of these vertices to be assigned to parts
without creating a red $H$. Each enlarged part has at most $r-1$
vertices, since there is no blue $T$. Together they contain at least
$q(r-1)+1$, a contradiction proving
[[../library/ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/theorem_1_1|Li's Theorem 1.1]].

**Lower coloring.** Use $q$ disjoint blue cliques of order $n-1$ and
one of order $a-1$, with all crossing edges red. For $n\ge a$, every
blue component is too small for $T$. A red copy of $G$ would have to
fit an entire part into the last clique. The construction establishes
the lower bound in the Formulation. An all-orders reading would fail
at $n=1<a$, where $R(T,G)=1$.

The
[[problems/ramsey_theory/E0550/claims/2026_06_22_li|account of Li's result]]
separates the written proof from the reports of formalization and
records the scope of the source checks.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/ramsey_theory/erdos_1985_multipartite_graph_sparse_graph_ramsey_numbers/_index|erdos_1985_multipartite_graph_sparse_graph_ramsey_numbers]]
- [[../library/ramsey_theory/erdos_1985_multipartite_graph_sparse_graph_ramsey_numbers/corollary_p314|erdos_1985_multipartite_graph_sparse_graph_ramsey_numbers / corollary_p314]]
- [[../library/ramsey_theory/erdos_1985_multipartite_graph_sparse_graph_ramsey_numbers/corollary_p316|erdos_1985_multipartite_graph_sparse_graph_ramsey_numbers / corollary_p316]]
- [[../library/ramsey_theory/erdos_1985_multipartite_graph_sparse_graph_ramsey_numbers/theorem_1|erdos_1985_multipartite_graph_sparse_graph_ramsey_numbers / theorem_1]]
- [[../library/ramsey_theory/erdos_1985_multipartite_graph_sparse_graph_ramsey_numbers/theorem_2|erdos_1985_multipartite_graph_sparse_graph_ramsey_numbers / theorem_2]]
- [[../library/ramsey_theory/erdos_1985_multipartite_graph_sparse_graph_ramsey_numbers/theorem_3|erdos_1985_multipartite_graph_sparse_graph_ramsey_numbers / theorem_3]]
- [[../library/ramsey_theory/erdos_1989_multipartite_graph_tree_ramsey_numbers/_index|erdos_1989_multipartite_graph_tree_ramsey_numbers]]
- [[../library/ramsey_theory/erdos_1989_multipartite_graph_tree_ramsey_numbers/corollary_1|erdos_1989_multipartite_graph_tree_ramsey_numbers / corollary_1]]
- [[../library/ramsey_theory/erdos_1989_multipartite_graph_tree_ramsey_numbers/question_p153|erdos_1989_multipartite_graph_tree_ramsey_numbers / question_p153]]
- [[../library/ramsey_theory/erdos_1989_multipartite_graph_tree_ramsey_numbers/theorem_1|erdos_1989_multipartite_graph_tree_ramsey_numbers / theorem_1]]
- [[../library/ramsey_theory/erdos_1989_multipartite_graph_tree_ramsey_numbers/theorem_2|erdos_1989_multipartite_graph_tree_ramsey_numbers / theorem_2]]
- [[../library/ramsey_theory/erdos_1989_multipartite_graph_tree_ramsey_numbers/theorem_p147|erdos_1989_multipartite_graph_tree_ramsey_numbers / theorem_p147]]
- [[../library/ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/_index|li_2026_resolution_erdos_problem_550_tree_versus]]
- [[../library/ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/lemma_3_1|li_2026_resolution_erdos_problem_550_tree_versus / lemma_3_1]]
- [[../library/ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/theorem_1_1|li_2026_resolution_erdos_problem_550_tree_versus / theorem_1_1]]
- [[../library/ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/theorem_3_2|li_2026_resolution_erdos_problem_550_tree_versus / theorem_3_2]]
- [[../library/ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/theorem_5_2|li_2026_resolution_erdos_problem_550_tree_versus / theorem_5_2]]

<!-- END problem library links -->
