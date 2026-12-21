---
name: problems/extremal_graph_theory/E0081
title: Problem 81
desc: |
  Asks whether the edges of every chordal graph on $n$ vertices can be
  partitioned into $n^2/6+O(n)$ cliques.
tags:
- Graph theory
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:39:15Z
---

# Problem 81

[[problems/extremal_graph_theory/_index|..]]

[[problems/extremal_graph_theory/E0081/claims/_index|claims/]]: The 5 claim pages of Problem 81, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $G$ be a chordal graph on $n$ vertices - that is, $G$ has no
induced cycles of length greater than $3$. Can the edges of $G$ be partitioned
into $n^2/6+O(n)$ many cliques?

**Status.** Claimed: three unrefereed works of September 2026 claim the answer
yes, each with the sharp form that for all large $n$ the largest clique
partition number of an $n$-vertex chordal graph is $\lfloor n(n+1)/6\rfloor$:
the manuscript registered by Morluto, Luo, Huang and Lee, Okechukwu's arXiv
preprint, and Traverso Gianini's Paper IV; the last two also claim
$\lfloor n(n+1)/6\rfloor+O(1)$ at every $n$. Each is recorded on its claim page
below. The established results are older: Erdős, Ordman and Zalcstein, who
posed the question, proved $(1-c)n^2/4$ for some $c>0$ [EOZ93], and Chen,
Erdős and Ordman proved $\frac3{16}n^2+O(n)$ for split graphs [CEO94]; the
complete-split graphs need $n^2/6+n/6$ cliques. Since 15 October 2026 the
erdosproblems.com commentary states that the answer is yes and that
$\lfloor n(n+1)/6\rfloor$ cliques always suffice, citing the formal proof in
the repository of Morluto, Luo, Huang and Lee's claim; that repository claims
the value only for large $n$, and its Lean proof takes three theorems from the
literature as hypotheses. A separate Lean development by `yeqkalx` claims
the all-orders linear error and the eventual exact maximum without these
hypotheses.

**Source.** [erdosproblems.com/81](https://www.erdosproblems.com/81), accessed
2026-12-05: the problem page (last edited 15 October 2026; source key [Er95];
commentary citing [EOZ93], [CEO94] and Problem 1017), its three-comment
discussion thread and its proof-claims tab of four claims. Cite as: T. F.
Bloom, Erdős Problem #81, https://www.erdosproblems.com/81, accessed
2026-12-05.

**References.**

- [Er95] Erdős, P., Some of my favourite problems in number theory,
  combinatorics, and geometry. Resenhas 2 (1995), 165--186; Part II, item 10,
  running-head p. 12 of the author's typescript. Library home:
  [[../library/number_theory/erdos_1995_my_favourite_problems_number_theory_combinatorics/_index|erdos_1995_my_favourite_problems_number_theory_combinatorics]].
- [EOZ93] Erdős, P., Ordman, E. T. and Zalcstein, Y., Clique partitions of
  chordal graphs. Combin. Probab. Comput. 2 (1993), 409--415, DOI
  10.1017/S0963548300000808; read in the 1997 reprint, Example 4.1,
  Conjectures 1 and 2 and Theorem 4.3, p. 294. Library home:
  [[../library/extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/_index|erdos_1993_clique_partitions_chordal_graphs]];
  result pages
  [[../library/extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/theorem_4_3|Theorem 4.3]],
  [[../library/extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/conjecture_1|Conjecture 1]]
  and
  [[../library/extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/conjecture_2|Conjecture 2]].
- [CEO94] Chen, G.-T., Erdős, P. and Ordman, E. T., Clique partitions of split
  graphs. Combinatorics, Graph Theory, Algorithms and Applications (Beijing,
  1993), World Scientific (1994), 21--30; Example 1, p. 22; Theorems 1 and 2,
  p. 23; the conjecture, p. 28. Library home:
  [[../library/extremal_graph_theory/chen_1994_clique_partitions_split_graphs/_index|chen_1994_clique_partitions_split_graphs]];
  result pages
  [[../library/extremal_graph_theory/chen_1994_clique_partitions_split_graphs/example_1|Example 1]],
  [[../library/extremal_graph_theory/chen_1994_clique_partitions_split_graphs/theorem_1|Theorem 1]],
  [[../library/extremal_graph_theory/chen_1994_clique_partitions_split_graphs/theorem_2|Theorem 2]]
  and
  [[../library/extremal_graph_theory/chen_1994_clique_partitions_split_graphs/conjecture_p28|the conjecture]].
- [Ok26] Okechukwu, O., Clique partitions and bounded simplicial defect.
  arXiv:2609.20871v1 (15 September 2026), not refereed; Theorem 1.1 and
  Corollary 1.2, p. 2; Conjecture 7.1, p. 23. Library home:
  [[../library/extremal_graph_theory/okechukwu_2026_clique_partitions_bounded_simplicial_defect/_index|okechukwu_2026_clique_partitions_bounded_simplicial_defect]];
  result pages
  [[../library/extremal_graph_theory/okechukwu_2026_clique_partitions_bounded_simplicial_defect/corollary_1_2|Corollary 1.2]]
  and
  [[../library/extremal_graph_theory/okechukwu_2026_clique_partitions_bounded_simplicial_defect/conjecture_7_1|Conjecture 7.1]].
- [MLHL26] Clique partitions of chordal graphs with linear error, manuscript
  with the author line "Anonymous", dated 8 September 2026, in the GitHub
  repository [N0zoM1z0/erdos-81](https://github.com/N0zoM1z0/erdos-81),
  registered on the erdosproblems.com proof-claims tab by Morluto, Yang Luo,
  Yinzhen Huang and Grace Lee; Theorem 1.1 and Corollary 1.2, as its
  [[problems/extremal_graph_theory/E0081/claims/2026_09_08_morluto_luo_huang_lee|claim page]]
  records them.
- [Tr26a] Traverso Gianini, J. P., Linear-error clique partitions of split
  graphs via structured triangle packing (Paper III), preprint v1.5,
  23 August 2026, in the series deposited on Zenodo (concept DOI
  10.5281/zenodo.21273143); Theorem 1.1 and Corollary 1.2, as its
  [[problems/extremal_graph_theory/E0081/claims/2026_08_23_traverso|claim page]]
  records them.
- [Tr26b] Traverso Gianini, J. P., Paper IV: v0.8 of 22 September 2026,
  Clique partitions of chordal graphs: mixed rounding and construction in the
  critical regime; v1.23 of 1 October 2026 and v1.24.1, Clique partitions with
  rooted simplicial defect: quantitative stability and sharp eventual bounds,
  in the same Zenodo series (record 10.5281/zenodo.23479507 of 19 October
  2026); Theorems A and B, as its
  [[problems/extremal_graph_theory/E0081/claims/2026_09_22_traverso|claim page]]
  records them.
- [Ag26] Agbanwa, J., Partial Results on Clique Edge-Partitions of Chordal
  Graphs, Zenodo record 20736085 (17 June 2026), second version record
  20778270 (20 June 2026); Theorem 5.3, as its
  [[problems/extremal_graph_theory/E0081/claims/2026_06_17_agbanwa|claim page]]
  records it.
- [Ci26] Cipollini, R., manuscript on the shared editor Overleaf
  (https://www.overleaf.com/read/thjptfhgnmxc), registered on the
  erdosproblems.com proof-claims tab on 10 August 2026; known here from the
  tab's summary only.

**Formalization.** erdosproblems.com shows a formalized statement. In
google-deepmind/formal-conjectures,
[`ErdosProblems/81.lean`](https://github.com/google-deepmind/formal-conjectures/blob/7ac450ab82848c821bce10c22bd8fee9f94325dd/FormalConjectures/ErdosProblems/81.lean)
(last changed 2 December 2026, read 2026-12-05) states `erdos_81` as: there is
a real $C$ such that every chordal graph on `Fin n` has a clique edge
partition with at most $n^2/6+Cn$ parts; it is tagged research open. Its
variant `erdos_81.variants.split`, the $\frac3{16}n^2+Cn$ bound of [CEO94] for
split graphs, is tagged research solved and links Palomar registry entry
PALOMAR-2026-10-29-000006, the formalization of [Tr26a]. The Lean
developments of the full claims, among them that of [Tr26b] registered on the
Palomar registry as PALOMAR-2026-11-01-000021 (version 2, 3 November 2026),
are described on the claim pages. Traverso Gianini also states both
partition bounds in
[[../library/extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/_index|Note I]]
(PALOMAR-2026-11-01-000022). The December
[[../library/extremal_graph_theory/yeqkalx_2026_jsp_000098_lean/_index|formalization by yeqkalx]]
follows [MLHL26]. None of these developments was built here.

## Current assessment

**The question and its origin.** The statement is
[[../library/extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/conjecture_1|Conjecture 1]]
of Erdős, Ordman and Zalcstein [EOZ93, p. 294]: "The clique partition number
of a chordal graph, split graph, or threshold graph on $n$ vertices cannot
exceed $n^2/6$ (except by a term linear in $n$)." Erdős repeated it in [Er95],
asking whether the edges can be partitioned into "$n^2/6+cn$ cliques". Their
Conjecture 2 asks for more: that no chordal graph needs more cliques than
$K_n-K_{2n/3}$, the complete-split graph
$K_{n/3}\vee\overline{K}_{2n/3}$. That graph needs exactly $n^2/6+n/6$
cliques when $6\mid n$ ([EOZ93, Example 4.1], credited to Erdős, Faudree and
Ordman (1988);
[[../library/extremal_graph_theory/chen_1994_clique_partitions_split_graphs/example_1|CEO94, Example 1]]),
so both the coefficient $1/6$ and a linear error term are needed.

**Established results.** Every graph has $\operatorname{cp}\le n^2/4$.
[[../library/extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/theorem_4_3|EOZ93, Theorem 4.3]]
proves $\operatorname{cp}(G)\le(1-c)n^2/4$ for every chordal $G$ and some
absolute $c>0$, from the growth of a chordal graph one vertex at a time from
a maximum clique; the authors suggest $c=1/400$ without proving it. For split
graphs, a subclass that contains the extremal example, Chen, Erdős and Ordman
proved $\frac3{16}n^2+O(n)$
([[../library/extremal_graph_theory/chen_1994_clique_partitions_split_graphs/theorem_1|CEO94, Theorem 1]])
and $n^2/6+O(n)$ when every edge between the clique and the independent set is
present
([[../library/extremal_graph_theory/chen_1994_clique_partitions_split_graphs/theorem_2|Theorem 2]]),
and conjectured $n^2/6+n/6$ for all split graphs
([[../library/extremal_graph_theory/chen_1994_clique_partitions_split_graphs/conjecture_p28|p. 28]]).
The search below found no refereed improvement of these bounds.

**Claims of 2026, in order of posting.** None is refereed, and this
repository has checked none of their proofs.

- Agbanwa's Zenodo note [Ag26] of 17 June 2026 claims
  $\operatorname{cp}(G)\le(2n-1)^2/24+2$ for chordal graphs with a maximum
  clique whose edge deletion lowers the clique number by at most one, a class
  that excludes the extremal split graphs
  ([[problems/extremal_graph_theory/E0081/claims/2026_06_17_agbanwa|claim page]],
  partial).
- A comment of 19 June 2026 on the erdosproblems.com thread, by the account
  Woett, states an explicit form of [EOZ93]'s Theorem 4.3:
  $\operatorname{cp}(G)\le(1/4-c_0)n^2$ for chordal $G$ on $n\ge3$ vertices
  with $c_0\ge1/133$, that is, $c=4c_0\ge4/133$ in [EOZ93]'s form
  $(1-c)n^2/4$, where [EOZ93] suggests $c=1/400$. The comment says that the
  bound was obtained with ChatGPT 5.5 Pro and formalized in Lean by Aristotle
  ([`ErdosProblem81.lean`](https://github.com/Woett/Lean-files/blob/82a7e614f19e132a3ce0386190adb184c798bff3/ErdosProblem81.lean),
  whose header was read; not built here). It has no claim page.
- Cipollini's manuscript [Ci26], on the proof-claims tab on 10 August 2026,
  claims $n^2/6+o(n^2)$ for all chordal graphs, the sharp quadratic
  coefficient, and names the gap between $o(n^2)$ and $O(n)$ as the remaining
  difficulty. It was not read here, and it has no claim page.
- Traverso Gianini's Paper III [Tr26a] claims $n^2/6+O(n)$ for split graphs by
  packing edge-disjoint triangles, every triangle of a split graph using a
  clique edge, with a Lean development
  ([[problems/extremal_graph_theory/E0081/claims/2026_08_23_traverso|claim page]],
  partial).
- The manuscript [MLHL26], posted on 8 September 2026 and generated with
  GPT-5.6 and GPT-6 Astra as the submitters state, claims that for all large
  $n$ the maximum of $\operatorname{cp}$ over $n$-vertex chordal graphs is
  $\lfloor n(n+1)/6\rfloor$, hence the answer yes. Its Lean development
  assumes Vizing's theorem, the Häggkvist–Janssen list edge-coloring bound
  and a uniform transfer from fractional to integral packings of triangles
  and $K_4$'s
  ([[problems/extremal_graph_theory/E0081/claims/2026_09_08_morluto_luo_huang_lee|claim page]],
  full). On 16 December `yeqkalx` posted a separate proof of
  [[../library/extremal_graph_theory/yeqkalx_2026_jsp_000098_lean/erdos_81_upper|the linear-error bound]]
  and
  [[../library/extremal_graph_theory/yeqkalx_2026_jsp_000098_lean/erdos_81_eventual_exact|the eventual exact maximum]]
  in Lean, claiming both without the external hypotheses.
- Okechukwu's preprint [Ok26] of 15 September 2026 claims, as its
  [[../library/extremal_graph_theory/okechukwu_2026_clique_partitions_bounded_simplicial_defect/corollary_1_2|Corollary 1.2]],
  that every chordal graph has $\operatorname{cp}\le\lfloor
  n(n+1)/6\rfloor+O(1)$, with equality at all large $n$ exactly for the graphs
  $K_k\vee\overline{K}_{n-k}$, $k$ nearest to $(2n+1)/6$, inside a theorem for
  graphs of bounded rooted simplicial defect
  ([[problems/extremal_graph_theory/E0081/claims/2026_09_15_okechukwu|claim page]],
  full). Its author and the submitters of [MLHL26] dispute priority in the
  tab's comments of 21 and 22 September 2026.
- Traverso Gianini's Paper IV [Tr26b], registered on the proof-claims tab on
  22 September 2026, claims a partition of every chordal graph into at most
  $\lfloor n(n+1)/6\rfloor+b$ cliques of order at most four, at every $n$ and
  with an absolute $b$ (Theorem A), and the exact maximum $\lfloor
  n(n+1)/6\rfloor$ for all large $n$ (Theorem B), with a Lean development the
  author reports as free of unproved hypotheses
  ([[problems/extremal_graph_theory/E0081/claims/2026_09_22_traverso|claim page]],
  full). In Note I the same author presents the eventual and
  all-orders bounds as
  [[../library/extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/theorem_4_1|Theorem 4.1]]
  and
  [[../library/extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/corollary_4_2|Corollary 4.2]].
  The note expresses Paper IV's packing estimates in the language of
  Paper V's certificates.

The three full claims describe related methods. Each compares fractional and
integral packings of small cliques (triangles, and $K_4$'s in [MLHL26] and
[Tr26b]) through a theorem of Haxell–Rödl type, which loses only $o(n^2)$, to
reduce to graphs close to the complete-split graphs. Near those graphs each
builds an explicit partition into edges and triangles from edge colorings or
list edge colorings, with a saving for each missing or extra edge.

**erdosproblems.com and the catalogs.** The erdosproblems.com commentary,
edited on 15 October 2026, reads: "The answer to the original question is
yes, and in fact $\lfloor \frac{n(n+1)}{6}\rfloor$ cliques always suffice
(which the example above shows is best possible). A formal proof can be found
here, among other places." Its link is the repository of [MLHL26]. Two points
separate this from what the claims state. First, the linked repository claims
the value only for all sufficiently large $n$, and its README of 8 September
2026 (read 2026-12-05) says that the Lean proof is conditional on the three
hypotheses above. Second, no claim asserts the value at every $n$: Okechukwu
states it as
[[../library/extremal_graph_theory/okechukwu_2026_clique_partitions_bounded_simplicial_defect/conjecture_7_1|Conjecture 7.1]],
and Paper IV claims it at every $n$ only up to the additive constant $b$. The
community database
([teorth/erdosproblems](https://github.com/teorth/erdosproblems/blob/a3a50107c64d70acc03ff720250062c25a785cd0/data/problems.yaml),
read 2026-12-05) records the problem as proved, updated 15 October 2026;
formal-conjectures tags it research open in the version read. The
[Justin Sun Prize submission](https://github.com/TheJustinSunPrize/awards/pull/5842)
for JSP-000098 proposes listing the problem as solved. The proposal was
open on 2026-12-20.

**What remains open.** The question is answered yes if any one of the three
full claims holds; it needs only the weaker bound $n^2/6+O(n)$, which each
states as a corollary. None has a refereed version or an outside review known
here. Beyond the question, the exact maximum $\lfloor n(n+1)/6\rfloor$ at
every $n$, which for $6\mid n$ is [EOZ93]'s
[[../library/extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/conjecture_2|Conjecture 2]],
is stated by the sources only as a conjecture.

**Search scope and read depth.** The status search of 2026-12-05 covered the
erdosproblems.com problem page, thread and proof-claims tab as saved that day
and on 13 October 2026; arXiv queries for clique partitions of chordal and
split graphs (the only paper on the question found was [Ok26], still at v1
with no journal reference); Crossref records of [EOZ93]; the Palomar
registry's search for clique partition and Erdős 81 entries; the Zenodo record
of the Traverso series; the repository of [MLHL26] (no commit after
8 September 2026); the formal-conjectures file and its history; the community
database; and the erdosproblems.ai discussion record, which lists no claim.
MathSciNet, zbMATH, Google Scholar and X were not searched. [EOZ93] was read in full in its 1997
reprint, its statements checked on the page images and its proofs read for
structure; [CEO94] at the depth its card records; [Er95] item 10 in the
typescript's text layer; [Ok26] for the statements of Theorem 1.1, Corollary
1.2, Lemma 6.1 and Conjecture 7.1, without proofs. The other claims are known
from their front matter, abstracts and theorem statements as their claim pages
record, and [Ci26] from the tab's summary. No proof of any 2026 claim was
checked in full here. On 2026-12-20 the additional reading covered
Note I's deduction from its inputs, the registered Lean statements for
the note, the declarations and final steps of the separate December
formalization, its axiom log, and the prize submission. No Lean proof was
replayed here.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/extremal_graph_theory/chen_1994_clique_partitions_split_graphs/_index|chen_1994_clique_partitions_split_graphs]]
- [[../library/extremal_graph_theory/chen_1994_clique_partitions_split_graphs/conjecture_p28|chen_1994_clique_partitions_split_graphs / conjecture_p28]]
- [[../library/extremal_graph_theory/chen_1994_clique_partitions_split_graphs/example_1|chen_1994_clique_partitions_split_graphs / example_1]]
- [[../library/extremal_graph_theory/chen_1994_clique_partitions_split_graphs/theorem_1|chen_1994_clique_partitions_split_graphs / theorem_1]]
- [[../library/extremal_graph_theory/chen_1994_clique_partitions_split_graphs/theorem_2|chen_1994_clique_partitions_split_graphs / theorem_2]]
- [[../library/extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/_index|erdos_1993_clique_partitions_chordal_graphs]]
- [[../library/extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/conjecture_1|erdos_1993_clique_partitions_chordal_graphs / conjecture_1]]
- [[../library/extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/conjecture_2|erdos_1993_clique_partitions_chordal_graphs / conjecture_2]]
- [[../library/extremal_graph_theory/erdos_1993_clique_partitions_chordal_graphs/theorem_4_3|erdos_1993_clique_partitions_chordal_graphs / theorem_4_3]]
- [[../library/extremal_graph_theory/okechukwu_2026_clique_partitions_bounded_simplicial_defect/_index|okechukwu_2026_clique_partitions_bounded_simplicial_defect]]
- [[../library/extremal_graph_theory/okechukwu_2026_clique_partitions_bounded_simplicial_defect/conjecture_7_1|okechukwu_2026_clique_partitions_bounded_simplicial_defect / conjecture_7_1]]
- [[../library/extremal_graph_theory/okechukwu_2026_clique_partitions_bounded_simplicial_defect/corollary_1_2|okechukwu_2026_clique_partitions_bounded_simplicial_defect / corollary_1_2]]
- [[../library/extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/_index|traverso_gianini_2026_realizability_certificates_erdos_81_bound]]
- [[../library/extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/corollary_4_2|traverso_gianini_2026_realizability_certificates_erdos_81_bound / corollary_4_2]]
- [[../library/extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/theorem_4_1|traverso_gianini_2026_realizability_certificates_erdos_81_bound / theorem_4_1]]
- [[../library/extremal_graph_theory/yeqkalx_2026_jsp_000098_lean/_index|yeqkalx_2026_jsp_000098_lean]]
- [[../library/extremal_graph_theory/yeqkalx_2026_jsp_000098_lean/erdos_81_eventual_exact|yeqkalx_2026_jsp_000098_lean / erdos_81_eventual_exact]]
- [[../library/extremal_graph_theory/yeqkalx_2026_jsp_000098_lean/erdos_81_lower|yeqkalx_2026_jsp_000098_lean / erdos_81_lower]]
- [[../library/extremal_graph_theory/yeqkalx_2026_jsp_000098_lean/erdos_81_upper|yeqkalx_2026_jsp_000098_lean / erdos_81_upper]]

<!-- END problem library links -->
