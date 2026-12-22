---
name: problems/set_theory/E1171
title: Problem 1171
desc: |
  Howe, Huffman, Kohlmeyer and Kruer prove in ZFC that
  $\omega_1^2\to(\omega_1\omega,3,\ldots,3)_{k+1}^2$ holds for every
  finite $k$.
tags:
- Set theory
- Ramsey theory
status: solved
claim: proved
erdosproblems_label: not disprovable
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T05:01:40Z
---

# Problem 1171

[[problems/set_theory/_index|..]]

[[problems/set_theory/E1171/claims/_index|claims/]]: The 5 claim pages of Problem 1171, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Is it true that, for all finite $k<\omega$,

$$
\omega_1^2\to (\omega_1\omega, 3,\ldots,3)_{k+1}^2?
$$

**Status.** Yes.
[[problems/set_theory/E1171/claims/2026_11_18_howe_huffman_kohlmeyer_kruer|Howe, Huffman, Kohlmeyer and Kruer]]
prove the relation for every finite $k$ in ZFC.
[[problems/set_theory/E1171/claims/1971_09_01_erdos_hajnal|Erdős and Hajnal]]
proved the case $k=1$ and
[[problems/set_theory/E1171/claims/1987_01_01_baumgartner_hajnal|Baumgartner and Hajnal]]
proved $k=2$.
[[problems/set_theory/E1171/claims/1989_01_01_baumgartner|Baumgartner's theorem]]
gives all finite $k$ under Martin's axiom for $\aleph_1$ dense sets.

**Source.** [erdosproblems.com/1171](https://www.erdosproblems.com/1171),
accessed 2026-09-27: the problem page (NOT DISPROVABLE; its label note says the
question is open in general and holds in some models of set theory; last edited
26 January 2026; source key [Va99, 7.84]; remark citing [Ba89b] for
$\omega_1\omega\to(\omega_1\omega,3)^2$ under a form of Martin's axiom), its
one-comment discussion thread (5 September 2026), its proof-claims tab, which
listed one partial claim (submitted 2026-09-05) and no longer lists it, and its
revision history, which shows the statement unchanged. Cite as: T. F. Bloom,
Erdős Problem #1171, https://www.erdosproblems.com/1171.

**References.**

- [Ba89b] Baumgartner, James E., Remarks on partition ordinals. In: Set theory
  and its applications (Toronto, ON, 1987), Lecture Notes in Math. 1401,
  Springer, Berlin, 1989, pp. 5-17. DOI 10.1007/BFb0097328. Not held
  (paywalled); statement from its zbMATH review. Library home:
  [[../library/set_theory/baumgartner_1989_remarks_partition_ordinals/_index|baumgartner_1989_remarks_partition_ordinals]].
- [BaHa87] Baumgartner, James E. and Hajnal, András, A remark on partition
  relations for infinite ordinals with an application to finite combinatorics.
  Contemp. Math. 65 (1987), 157-167. DOI 10.1090/conm/065/891246. Not held
  (paywalled); statements from its zbMATH review and from [Ko25]. Library
  home:
  [[../library/set_theory/baumgartner_1987_remark_partition_relations_infinite_ordinals/_index|baumgartner_1987_remark_partition_relations_infinite_ordinals]].
- [ErHa70] Erdős, P. and Hajnal, A., Some results and problems on certain
  polarized partitions. Acta Math. Acad. Sci. Hungar. 21 (1970), 369-392. Open
  scan at https://users.renyi.hu/~p_erdos/1970-25.pdf; not held. Komjáth's
  reference [40], which renders the title with "for" in place of "on", is the
  source for attributing the case $k=1$ to this paper; the attribution is
  Komjáth's and is not found in the paper, whose §1 says it does not investigate
  relations for order types and gives its definitions for cardinals only.
- [ErHa71] Erdős, P. and Hajnal, A., Ordinary partition relations for ordinal
  numbers. Period. Math. Hungar. 1 (1971), no. 3, 171-185. DOI
  10.1007/BF02029142. Open scan at https://users.renyi.hu/~p_erdos/1971-15.pdf;
  not held. Theorem 5, printed p. 181, proves
  $\omega_{\xi+1}^{(t+1)(k+1)}\to(\mu,t+2)^2$ for every
  $\mu<\omega_{\xi+1}^{k+2}$ with no hypothesis beyond ZFC, which gives the case
  $k=1$; its zbMATH review (Zbl 0257.04004) summarizes the paper's relations
  under GCH, which the paper assumes only where it says so.
- [Ga26] Gao, Lezhe, A finite-color partition relation for $\omega_1^2$ under
  $\mathrm{MA}_{\aleph_1}$. Zenodo (5 September 2026), DOI
  10.5281/zenodo.22315956. Unrefereed, AI-assisted; withdrawn by its author
  on 1 October 2026 (the Zenodo record is a tombstone giving retraction or
  withdrawal as the reason). Library home:
  [[../library/set_theory/gao_2026_finite_color_partition_relation_omega_1_squared/_index|gao_2026_finite_color_partition_relation_omega_1_squared]].
- [Ko25] Komjáth, Péter, The Erdős–Hajnal problem list. Bull. Symbolic
  Logic 31 (2025), 418-461. DOI 10.1017/bsl.2025.1. Library home:
  [[../library/set_theory/komjath_2025_erdos_hajnal_problem_list/_index|komjath_2025_erdos_hajnal_problem_list]].
- [SoTe71] Solovay, R. M. and Tennenbaum, S., Iterated Cohen extensions and
  Souslin's problem. Ann. of Math. (2) 94 (1971), 201-245. The relative
  consistency of Martin's axiom with the negation of CH; not held.
- [Va99] Some of Paul's favorite problems, booklet for the conference "Paul
  Erdős and his mathematics", Budapest, July 1999; item 7.84, which asks
  whether $\omega_1^2\to(\omega_1\omega,(3)_k)^2$ for every $k<\omega$
  (section 7). Library home:
  [[../library/number_theory/various_1999_some_pauls_favorite_problems/_index|various_1999_some_pauls_favorite_problems]].

**Formalization.** The
[Formal Conjectures file](https://github.com/google-deepmind/formal-conjectures/blob/b576d527b271b936f9e61c0e367c302d7386bc80/FormalConjectures/ErdosProblems/1171.lean)
states the problem. Chan Tin Ping's
[Lean development](https://github.com/ChanTinPing/Erdos_1171_Lean)
states `Jsp000976.erdos_1171` for every finite $k$ by a direct argument.

## Current assessment

The dated erdosproblems.com formulation
([erdosproblems.com/1171](https://www.erdosproblems.com/1171), last edited 26
January 2026, accessed 2026-09-27) asks whether

$$
\omega_1^2\to(\omega_1\omega,3,\ldots,3)^2_{k+1}
$$

holds for every finite $k$, with $k$ triangle targets: every coloring of the
pairs from $\omega_1^2$ with $k+1$ colors has a set of order type
$\omega_1\omega$ homogeneous in color $0$ or a triangle homogeneous in one of
the other colors. The booklet item [Va99, 7.84] asks the same question in the
notation $(\omega_1\omega,(3)_k)^2$. There is no requirement that
all colors occur. For $k=0$ the first $\omega$ rows suffice.

**All finite palettes.** In
[[../library/set_theory/howe_et_al_2026_finite_color_partition_relation_omega_1_squared/theorem_1_1|Theorem 1.1]],
Howe, Huffman, Kohlmeyer and Kruer write the ordinal square as
$\omega_1$ successive rows, each of order type $\omega_1$. A set
contains a copy of $\omega_1\cdot\omega$ precisely when it meets
infinitely many rows in uncountable slices. The first $\omega$ such
rows suffice. With only $m<\omega$ such rows, countable stretches
before them are absorbed by the next uncountable slice and the
remaining tail has type at most $\omega_1$. The total type is at
most $\omega_1(m+1)$.

For a coloring without a positive monochromatic triangle, the authors
obtain a color-zero set of the required type in a Cohen extension.
There a category principle gives simultaneous choices in an induction
on the colors. For each of the countably many rows needed for the
target, the authors select uncountably many ground vertices with
pairwise compatible membership witnesses across all the rows. A common
extension for each pair forces its ground color to be zero. This
recovers a homogeneous set in the ground model, proving the relation
in ZFC. Chan Tin Ping's Lean development retains the reduction to
nested edges and uses a different induction without forcing.

The relation holds in every model of $\mathrm{MA}_{\aleph_1}$, which is
consistent relative to ZFC [SoTe71]. This explains the catalog's historical
label NOT DISPROVABLE. Gao withdrew the deposit [Ga26] that prompted that
label.

**Consistency.** The consistency rests on Baumgartner's published theorem that
$\mathrm{MA}_{\aleph_1}$ makes $\omega_1\omega$ a partition ordinal,
$\omega_1\omega\to(\omega_1\omega,n)^2$ for every finite $n$
([[../library/set_theory/baumgartner_1989_remarks_partition_ordinals/main_theorem|Baumgartner 1989, §3]];
the chapter is not held, and its statement is taken from its zbMATH review and
from the introduction of
[[../library/set_theory/chen_2018_cardinal_characteristics_continuum_partitions/_index|Chen, Garti and Weinert]]).
The erdosproblems.com relation follows by an elementary step: with $n$ the
finite Ramsey number for triangles in $k$ colors, a $(k+1)$-coloring of
$[\omega_1\omega]^2$ has a color-$0$ homogeneous set of type $\omega_1\omega$ or
an $n$-element set colored from the other $k$ colors, hence a monochromatic
triangle, and $\omega_1\omega$ is an initial segment of $\omega_1^2$. This
bridging deduction is author-recorded here and not independently reviewed.
The color-reduction lemma in the unrefereed, AI-assisted Zenodo deposit
([[../library/set_theory/gao_2026_finite_color_partition_relation_omega_1_squared/lemma_2_1|Gao 2026, Lemma 2.1]])
reaches the same conclusion from the weaker case $n=3$ that
erdosproblems.com quotes. The lemma and the deposit's
[[../library/set_theory/gao_2026_finite_color_partition_relation_omega_1_squared/theorem_3_1|Theorem 3.1]]
have their proofs followed on the card, an author-recorded check, and their
research reconstructions were independently reviewed and graded faithful and
sound. The deposit was erdosproblems.com's one proof claim, listed as partial
until its author withdrew it, and it prompted the erdosproblems.com status
change; it is not load-bearing for the status, since Baumgartner's theorem in
the form above suffices. The deposit's argument is reconstructed step by step,
with Baumgartner's relation stated as the imported input in the exact case used,
in [[research/erdos_1171/_index|the research folder for this problem]]
(independently reviewed as it stood on 2026-09-28 and graded faithful and sound
in [[research/erdos_1171/evidence/verify/grade|the grade]], with no tier).

**ZFC.** The cases $k\le2$ are theorems of ZFC:
$\omega_1^2\to(\omega_1\omega,3,3)^2$
([[../library/set_theory/baumgartner_1987_remark_partition_relations_infinite_ordinals/positive_relation|Baumgartner and Hajnal 1987]],
not held, statement from its zbMATH review and from
[[../library/set_theory/komjath_2025_erdos_hajnal_problem_list/_index|Komjáth 2025]],
Problem 13 commentary), which contains $k=1$; both cases are on the accepted
partial page
[[problems/set_theory/E1171/claims/1987_01_01_baumgartner_hajnal|Baumgartner and Hajnal 1987]].
Komjáth attributes the case $k=1$, in the form
$\omega_1^2\to(\omega_1\alpha,3)^2$ for all $\alpha<\omega_1$, to Erdős and
Hajnal [ErHa70]; the attribution is Komjáth's and is not found in that paper,
which says in its §1 that it does not investigate relations for order types. The
case $k=1$ is Theorem 5 of [ErHa71] (printed p. 181) with $\xi=0$, $t=1$, the
paper's $k=0$ and $\mu=\omega_1\omega$, a refereed theorem that carries no
hypothesis beyond ZFC, although the paper's review summarizes its relations
under GCH; it is the accepted partial claim
[[problems/set_theory/E1171/claims/1971_09_01_erdos_hajnal|Erdős and Hajnal 1971]].
Komjáth's Problem 54 discussion lists $k=3$ as open in 2025. The
triangle targets are sharp. CH gives
$\omega_1^2\not\to(\omega_1\omega,4)^2$
([[../library/set_theory/baumgartner_1987_remark_partition_relations_infinite_ordinals/negative_relation|Baumgartner and Hajnal 1987]]),
and $\mathfrak d=\aleph_1$ already suffices (Chen, Garti and Weinert, Theorem
2.9). CH also gives $\omega_1\omega\not\to(\omega_1\omega,3)^2$ (Erdős and
Hajnal, as the review of [Ba89b] records), so the route through $\omega_1\omega$
needs a hypothesis beyond ZFC.

**Search scope.** The September 2026 search covered the catalog and
discussion, the community database, conjectures.io, Formal Conjectures,
Zenodo, zbMATH, arXiv, the Rényi archive and the sources cited above.
The Hexagon record and Chan's Lean statement, closing theorem and prize
submission were read on 20 December 2026. The
[[problems/set_theory/E1171/claims/2026_11_18_howe_huffman_kohlmeyer_kruer|claim page]]
distinguishes the written ZFC proof from the separate Lean development.
The review of the earlier research reconstructions covers only the
argument under Martin's axiom.

## Known Results

- **Baumgartner 1989 ($\mathrm{MA}_{\aleph_1}$).** Under
  $\mathrm{MA}_{\aleph_1}$, $\omega_1\omega$ and $\omega_1\omega^2$ are
  partition ordinals: $\omega_1\omega\to(\omega_1\omega,n)^2$ for every
  finite $n$
  ([[../library/set_theory/baumgartner_1989_remarks_partition_ordinals/main_theorem|main theorem, §3]];
  statement per the zbMATH review Zbl 0703.03027 and the introduction of
  Chen, Garti and Weinert; PDF not held). With $n$ the finite Ramsey number
  for triangles in $k$ colors and $\omega_1\omega$ an initial segment of
  $\omega_1^2$, this gives $\omega_1^2\to(\omega_1\omega,3,\ldots,3)^2_{k+1}$
  for every finite $k$ in every model of $\mathrm{MA}_{\aleph_1}$; since
  $\mathrm{MA}_{\aleph_1}$ is consistent relative to ZFC [SoTe71], the exact
  erdosproblems.com statement is not disprovable in ZFC. The bridging step is
  author-recorded here, not independently reviewed.
- **Gao 2026 ($\mathrm{MA}_{\aleph_1}$; unrefereed, AI-assisted).** Zenodo
  deposit of 5 September 2026
  ([[../library/set_theory/gao_2026_finite_color_partition_relation_omega_1_squared/_index|card]]):
  [[../library/set_theory/gao_2026_finite_color_partition_relation_omega_1_squared/lemma_2_1|Lemma 2.1]],
  if $\alpha\to(\alpha,3)^2$ then $\alpha\to(\alpha,3,\ldots,3)^2_{k+1}$ for
  every finite $k\ge1$ (merge color $0$ with one triangle color, induct, then
  split the merged color with the two-color relation on the set of type
  $\alpha$);
  [[../library/set_theory/gao_2026_finite_color_partition_relation_omega_1_squared/theorem_3_1|Theorem 3.1]],
  $\mathrm{MA}_{\aleph_1}$ implies the exact erdosproblems.com relation for
  every $k\ge1$. Was listed on erdosproblems.com as a partial proof claim with
  no comments until its author withdrew it on 1 October 2026 (see the claim
  page); it prompted the erdosproblems.com status change of 2026-09-05. Proofs
  of the lemma and theorem followed on the card (author-recorded); research
  reconstructions independently reviewed and graded faithful and sound, no tier;
  not load-bearing given Baumgartner's theorem.
- **Baumgartner and Hajnal 1987 (ZFC, $k=2$).**
  $\omega_1^2\to(\omega_1\omega,3,3)^2$ holds in ZFC
  ([[../library/set_theory/baumgartner_1987_remark_partition_relations_infinite_ordinals/positive_relation|positive relation]],
  the case $\kappa=\omega$ of $(\kappa^+)^2\to(\kappa^+\kappa,3,3)^2$ for
  regular $\kappa$ with $\kappa^{<\kappa}=\kappa$; statement per the zbMATH
  review Zbl 0635.03042 and Komjáth 2025, Problem 13 commentary); this contains
  the case $k=1$. Recorded on
  [[problems/set_theory/E1171/claims/1987_01_01_baumgartner_hajnal|its claim page]]
  as an accepted partial claim. Komjáth attributes the case $k=1$,
  $\omega_1^2\to(\omega_1\alpha,3)^2$ for $\alpha<\omega_1$, to Erdős and Hajnal
  [ErHa70]; the attribution is Komjáth's and is not found in that paper.
- **All finite $k$ in ZFC.**
  [[../library/set_theory/howe_et_al_2026_finite_color_partition_relation_omega_1_squared/theorem_1_1|Theorem 1.1]]
  of Howe, Huffman, Kohlmeyer and Kruer proves this for the ordinal square.
  The earlier discussion of Problem 54 in Komjáth 2025 lists even $k=3$
  as unknown. An author-recorded analysis on
  [[research/erdos_1171/connections|the folder's connections page]] shows that
  the color-reduction induction, even in a descent-chain form, yields from
  two-color relations that are theorems of ZFC only the case $k=1$, since under
  CH $\omega_1^2\not\to(\omega_1^2,3)^2$ and every ordinal $\gamma<\omega_1^2$
  satisfies $\gamma\not\to(\omega_1\omega,3)^2$, so every descending chain of
  length at least two has a link that fails under CH. The connections page and
  the lead
  [[research/leads/four_clique_versus_triangle_colors/_index|four-clique versus three triangle colors]]
  (primary problem [[problems/set_theory/E0592/_index|Problem 592]]) also hold
  author-recorded research relating this problem to the relation
  $\omega_1\omega\to(\omega_1\omega,3)^2$ and to
  [[problems/set_theory/E0597/_index|Problem 597]]; that research is not a
  claim, and it does not change the standing here.
- **Sharpness of the triangle targets.** CH gives
  $\omega_1^2\not\to(\omega_1\omega,4)^2$
  ([[../library/set_theory/baumgartner_1987_remark_partition_relations_infinite_ordinals/negative_relation|negative relation]],
  the case $\kappa=\omega$ of $2^\kappa=\kappa^+$ implying
  $(\kappa^+)^2\not\to(\kappa^+\kappa,4)^2$); $\mathfrak d=\aleph_1$ already
  suffices
  ([[../library/set_theory/chen_2018_cardinal_characteristics_continuum_partitions/_index|Chen, Garti and Weinert]],
  Theorem 2.9). CH also gives $\omega_1\omega\not\to(\omega_1\omega,3)^2$
  (Erdős and Hajnal, as the review of [Ba89b] records), so Baumgartner's
  route through $\omega_1\omega$ needs a hypothesis beyond ZFC.
- **Finite blocks.** Yi Yu's Zenodo abstracts of 1 December 2026 claim
  criteria in terms of labeled directed graphs for
  [a finite-block relation](https://zenodo.org/records/24715699)
  with source $\omega_1 n$ and target $\omega_1 m+\gamma$, where $m,n$
  are finite and $\gamma<\omega_1$, and for a
  [stationary version](https://zenodo.org/records/24731388).
  Neither asks for the target $\omega_1\omega$. Only the abstracts were
  read.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/number_theory/various_1999_some_pauls_favorite_problems/_index|various_1999_some_pauls_favorite_problems]]
- [[../library/set_theory/baumgartner_1987_remark_partition_relations_infinite_ordinals/_index|baumgartner_1987_remark_partition_relations_infinite_ordinals]]
- [[../library/set_theory/baumgartner_1987_remark_partition_relations_infinite_ordinals/baumgartner_1987_remark_partition_relations_infinite_ordinals|baumgartner_1987_remark_partition_relations_infinite_ordinals / baumgartner_1987_remark_partition_relations_infinite_ordinals]]
- [[../library/set_theory/baumgartner_1987_remark_partition_relations_infinite_ordinals/negative_relation|baumgartner_1987_remark_partition_relations_infinite_ordinals / negative_relation]]
- [[../library/set_theory/baumgartner_1987_remark_partition_relations_infinite_ordinals/positive_relation|baumgartner_1987_remark_partition_relations_infinite_ordinals / positive_relation]]
- [[../library/set_theory/baumgartner_1989_remarks_partition_ordinals/_index|baumgartner_1989_remarks_partition_ordinals]]
- [[../library/set_theory/baumgartner_1989_remarks_partition_ordinals/baumgartner_1989_remarks_partition_ordinals|baumgartner_1989_remarks_partition_ordinals / baumgartner_1989_remarks_partition_ordinals]]
- [[../library/set_theory/baumgartner_1989_remarks_partition_ordinals/main_theorem|baumgartner_1989_remarks_partition_ordinals / main_theorem]]
- [[../library/set_theory/chen_2018_cardinal_characteristics_continuum_partitions/_index|chen_2018_cardinal_characteristics_continuum_partitions]]
- [[../library/set_theory/erdos_1974_unsolved_solved_problems_set_theory/_index|erdos_1974_unsolved_solved_problems_set_theory]]
- [[../library/set_theory/erdos_1974_unsolved_solved_problems_set_theory/theorem_p273_hajnal|erdos_1974_unsolved_solved_problems_set_theory / theorem_p273_hajnal]]
- [[../library/set_theory/gao_2026_finite_color_partition_relation_omega_1_squared/_index|gao_2026_finite_color_partition_relation_omega_1_squared]]
- [[../library/set_theory/gao_2026_finite_color_partition_relation_omega_1_squared/lemma_2_1|gao_2026_finite_color_partition_relation_omega_1_squared / lemma_2_1]]
- [[../library/set_theory/gao_2026_finite_color_partition_relation_omega_1_squared/theorem_3_1|gao_2026_finite_color_partition_relation_omega_1_squared / theorem_3_1]]
- [[../library/set_theory/howe_et_al_2026_finite_color_partition_relation_omega_1_squared/_index|howe_et_al_2026_finite_color_partition_relation_omega_1_squared]]
- [[../library/set_theory/howe_et_al_2026_finite_color_partition_relation_omega_1_squared/theorem_1_1|howe_et_al_2026_finite_color_partition_relation_omega_1_squared / theorem_1_1]]
- [[../library/set_theory/komjath_2025_erdos_hajnal_problem_list/_index|komjath_2025_erdos_hajnal_problem_list]]

<!-- END problem library links -->
