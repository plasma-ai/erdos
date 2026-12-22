---
name: problems/extremal_graph_theory/E0612
title: Problem 612
desc: |
  Both Erdős–Pach–Pollack–Tuza diameter bounds fail for connected
  clique-free graphs, even with the prescribed divisibility conditions.
tags:
- Graph theory
status: solved
claim: disproved
parts: [i, ii]
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T05:43:40Z
---

# Problem 612

[[problems/extremal_graph_theory/_index|..]]

[[problems/extremal_graph_theory/E0612/claims/_index|claims/]]: The 5 claim pages of Problem 612, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $G$ be a connected graph with $n$ vertices, minimum degree
$d$, and diameter $D$. Show if that $G$ contains no $K_{2r}$ and
$(r-1)(3r+2)\mid d$ then

$$
D\leq \frac{2(r-1)(3r+2)}{2r^2-1}\frac{n}{d}+O(1),
$$

and if $G$ contains no $K_{2r+1}$ and $3r-1 \mid d$ then

$$
D\leq \frac{3r-1}{r}\frac{n}{d}+O(1).
$$

**Statement (modified).** Two questions, as the erdosproblems.com commentary
reads the display. Let $G$ be a connected graph with $n$ vertices, minimum
degree $d$, and diameter $D$. (i) If $G$ contains no $K_{2r}$ and
$(r-1)(3r+2)\mid d$, is $D\leq \frac{2(r-1)(3r+2)}{2r^2-1}\frac{n}{d}+O(1)$?
(ii) If $G$ contains no $K_{2r+1}$ and $3r-1\mid d$, is
$D\leq \frac{3r-1}{r}\frac{n}{d}+O(1)$? Each part is asked for every $r\geq 1$
(part (i) is empty at $r=1$), with $O(1)$ allowed to depend on $r$ and $d$; the
problem is settled when both parts are.

**Notes.** The single instruction on erdosproblems.com combines two
universal bounds. The commentary credits a disproof for $K_{2r}$-free
graphs, yet Bloom's catalog labeled the problem OPEN. The modified
Statement therefore asks about each bound separately. This reading
is inferred from the commentary and the label. The curator did not
specify it in the thread. A counterexample to either bound refutes
the conjunction. Both bounds have counterexamples, so the two
readings give the same answer. The amended conjecture discussed in
the commentary is a separate question.

**Formulation.** The erdosproblems.com wording, accessed 2026-09-17 (the page
shows no last-edited date; "Show if that" is the erdosproblems.com text), read
as the two questions of the Statement (modified). The statement is the
Conjecture of Erdős, Pach, Pollack and Tuza (1989, pp. 78--79), which fixes
natural numbers $r,\delta>1$ (erdosproblems.com writes $d$ for $\delta$) and
lets $n\to\infty$; erdosproblems.com omits the hypothesis $r,\delta>1$.
For $r=1$ part (i) is empty and part (ii) asks for the triangle-free
bound $2n/\delta+O(1)$. The divisibility conditions are
part of the statement, and the $O(1)$ may depend on $r$ and $\delta$.

**Status.** Both answers are no.
[[problems/extremal_graph_theory/E0612/claims/2020_09_05_czabarka_singgih_szekely|Czabarka, Singgih and Székely]]
refute part (i) for every $r\ge2$ and
[[problems/extremal_graph_theory/E0612/claims/2026_09_03_chen_chen|Chen and Chen]]
refute part (ii) for every $r\ge4$, in each case for every
sufficiently large admissible minimum degree.

**Source.** [erdosproblems.com/612](https://www.erdosproblems.com/612), accessed
2026-09-17: the problem page (OPEN; no last-edited date shown), its six-comment
discussion thread and its empty proof-claim tab. erdosproblems.com cites
[EPPT89] as the problem's source and [CSS21], [CDS09], [CSS23] and [CaJo25] in
its commentary, and links the entry "DiameterOfKrFreeGraph" of the graphs
problem collection. Cite as: T. F. Bloom, Erdős Problem #612,
https://www.erdosproblems.com/612, accessed 2026-09-17.

**References.**

- [EPPT89] Erdős, Paul and Pach, János and Pollack, Richard and Tuza, Zsolt,
  Radius, diameter, and minimum degree. J. Combin. Theory Ser. B 47 (1989),
  no. 1, 73--79; doi:10.1016/0095-8956(89)90066-X. Theorem 1, p. 73; Theorem
  2, p. 76; Theorem 3, p. 77; Conjecture, pp. 78--79. Library home:
  [[../library/extremal_graph_theory/erdos_1989_radius/_index|erdos_1989_radius]].
- [CSS21] Czabarka, Éva and Singgih, Inne and Székely, László A.,
  Counterexamples to a conjecture of Erdős, Pach, Pollack and Tuza. J.
  Combin. Theory Ser. B 151 (2021), 38--45; doi:10.1016/j.jctb.2021.06.001.
  The library folder
  [[../library/extremal_graph_theory/czabarka_2021_counterexamples_conjecture_erdos_pach_pollack_tuza/_index|czabarka_2021_counterexamples_conjecture_erdos_pach_pollack_tuza]] carries this
  citation and covers arXiv:2009.02611v1 (5 September 2020, 23 pages),
  titled "On the maximum diameter of $k$-colorable graphs", and the
  published article of that title, Electron. J. Combin. 28 (2021), no. 3,
  P3.52 (doi:10.37236/10382; open access). The
  preprint's parts went to the two papers: its
  Section 3 counterexample (Theorem 6, pp. 7--8) is the JCTB paper, which the
  EJC article's reference [4] (p. 20) cites as "J. Combin. Theory B 151
  (2021), 38--45" in place of reproducing it, and its $k$-colorable results
  are the EJC article (preprint Theorems 3, 4 and 11 and Conjecture 2 are EJC
  Theorems 5, 6 and 12 and Conjecture 4; the label Theorem 6 names the
  counterexample only in the preprint). Locators below are to the preprint.
  The JCTB article is not held; the EJC reference confirms its volume and
  pages, and its DOI and theorem numbering are unchecked. The reference
  lists of the preprint and the EJC article cite [EPPT89] with the pages
  279--285; the article's pages are 73--79.
- [CSS23] Czabarka, Éva and Smith, Stephen J. and Székely, László, Maximum
  diameter of 3- and 4-colorable graphs. J. Graph Theory 102 (2023), no. 2,
  262--270; doi:10.1002/jgt.22869 (online 3 August 2022). Theorem 4, p. 2 of
  arXiv:2109.13887v1 (28 September 2021). Library home:
  [[../library/extremal_graph_theory/czabarka_2023_maximum_diameter_3_4_colorable_graphs/_index|czabarka_2023_maximum_diameter_3_4_colorable_graphs]].
- [CDS09] Czabarka, É. and Dankelmann, P. and Székely, L. A., Diameter of
  4-colourable graphs. European J. Combin. 30 (2009), no. 5, 1082--1089;
  doi:10.1016/j.ejc.2008.09.005 (available online 30 September 2008).
  Conjecture 1 and the $r=2$ construction, pp. 1082--1083; Theorem 1,
  p. 1083. Library home:
  [[../library/extremal_graph_theory/czabarka_2009_diameter_4_colourable_graphs/_index|czabarka_2009_diameter_4_colourable_graphs]].
  Its theorem is quoted as Theorem 2 on p. 2 of [CSS21] and of [CSS23].
- [CaJo25] S. Cambie and J. Jooken, Sharp results for the Erdős, Pach,
  Pollack and Tuza problem. arXiv:2502.08626v1 (12 February 2025), 16 pp.;
  preprint, no later version and no journal record found on 2026-09-17.
  Table 1 and the following paragraph, p. 4; the $\delta=16$ block, p. 11.
  Library home:
  [[../library/extremal_graph_theory/cambie_2025_sharp_results_erdos_pach_pollack_tuza/_index|cambie_2025_sharp_results_erdos_pach_pollack_tuza]].
- [ChCh26] Chen, Hangdi and Chen, Yaojun, Counterexamples to two conjectures
  on the diameter of clique-free graphs. arXiv:2609.03346v1 (3 September
  2026), Theorem 2.7, pp. 6–7, and Theorem 3.5, pp. 9–10.
  [[../library/extremal_graph_theory/chen_chen_2026_counterexamples_two_conjectures_diameter_clique_free_graphs/_index|Source card]].

**Formalization.** On 17 September 2026 formal-conjectures had an open
issue 828 proposing a statement and no `ErdosProblems/612.lean`.
The erdosproblems.com entry and the community database recorded no
formalization. [[problems/extremal_graph_theory/E0612/claims/2026_09_08_kitamura|Kitamura]]
announced Lean files for particular values of $r$. The two negative
answers here follow from written constructions.

## Current assessment

The two bounds on erdosproblems.com are the
[[../library/extremal_graph_theory/erdos_1989_radius/conjecture_p78|conjecture of Erdős, Pach, Pollack and Tuza]]
for $r,\delta>1$, with the additional case $r=1$ in the wording
above. Each bound quantifies over all admissible pairs. To refute
one, fix a pair and find graphs on which the difference between
the diameter and the proposed main term tends to infinity. The
additive constant cannot absorb this difference, even if it depends
on the pair.

The conjecture asks how much excluding a clique improves the
[[../library/extremal_graph_theory/erdos_1989_radius/theorem_1|general bound]]
$D\le\lfloor3n/(\delta+1)\rfloor-1$ for connected graphs of
minimum degree $\delta\ge2$. The examples behind the general bound
can contain large cliques.

**Part (i).** Fix $r\ge2$ and put $a=(r-1)(3r+2)$. For each multiple
$\delta$ of $a$ with $\delta>2a(2r-3)$,
[[../library/extremal_graph_theory/czabarka_2021_counterexamples_conjecture_erdos_pach_pollack_tuza/theorem_6|Theorem 6 of the CSS21 preprint]]
gives connected $(2r-1)$-colorable graphs of minimum degree $\delta$
and diameter

$$
D=\frac{6r-5}{(2r-1)\delta+2r-3}n+O(1).
$$

They are $K_{2r}$-free. Cross multiplication shows that their
coefficient of $n$ exceeds the proposed $2a/((2r^2-1)\delta)$
precisely when $\delta>2a(2r-3)$. Repeating a fixed block of layers
gives arbitrarily large orders.

This leaves a window $a\le\delta\le2a(2r-3)$ for that construction.
For $r=2$ the admissible values in the window are $8$ and $16$.
[[problems/extremal_graph_theory/E0612/claims/2025_02_12_cambie_jooken|Cambie and Jooken]]
claim a further
[[../library/extremal_graph_theory/cambie_2025_sharp_results_erdos_pach_pollack_tuza/counterexample_p4|counterexample]]
at $\delta=16$ with coefficient $31/216>1/7$. Their optimality
claim there is conditional. Their data suggest $2/7$ at $\delta=8$
for $K_4$-free graphs. The disproof of part (i) does not rely on
these results.

**Part (ii).** Fix $r\ge4$, put $m=3r-1$ and choose any multiple
$\delta$ of $m$ with $\delta\ge6(6r-5)(2r-1)m$.
[[../library/extremal_graph_theory/chen_chen_2026_counterexamples_two_conjectures_diameter_clique_free_graphs/theorem_2_7|Chen and Chen's Theorem 2.7]]
gives connected $2r$-colorable graphs of minimum degree exactly
$\delta$. They contain no $K_{2r+1}$. With $p\ge1$ periods of layers
their order and diameter are

$$
n=p\left((2r-1)\delta-\frac{\delta}{m}-1\right)+4r\delta+1,
\qquad D=p(6r-5)+4.
$$

Since $(2r-1)m-r(6r-5)=1$, the excess is

$$
D-\frac{mn}{r\delta}=\frac{m(p-1)}{r\delta}+4-4m.
$$

For example, $r=4$ and $\delta=8778$ give $(p-1)/3192-40$.
This tends to infinity with $p$ at fixed minimum degree.

**Smaller parameters.** At $r=1$ part (ii) holds for every
$\delta\ge2$, even without the parity condition, by
[[../library/extremal_graph_theory/erdos_1989_radius/theorem_2|Theorem 2 of EPPT89]].
At $r=2$, the stronger assumption of $4$-colorability gives
$D\le5n/(2\delta)-1$ for every $\delta\ge1$, by
[[../library/extremal_graph_theory/czabarka_2009_diameter_4_colourable_graphs/theorem_1|Theorem 1 of CDS09]].
Kitamura claims the $K_5$-free case and a counterexample at $r=3$,
$\delta=800$. Neither assertion is needed here. The two disproofs
above do not classify every pair of parameters.

**Amended conjecture.** Czabarka, Singgih and Székely
[[../library/extremal_graph_theory/czabarka_2021_counterexamples_conjecture_erdos_pach_pollack_tuza/conjecture_2|proposed]]
the bound $(3-2/k)n/\delta+O(1)$ for $k\ge3$ and
$\delta\ge\lceil3k/2\rceil-1$. It concerns connected $K_{k+1}$-free
graphs of minimum degree at least $\delta$, with a weaker version
for $k$-colorable graphs. When $k=2r$, the
coefficient agrees with part (ii) but the amended bound requires
no divisibility. Chen and Chen refute both versions for each
$k\ge7$ and all sufficiently large $\delta$. Theorem 2.7 covers
even $k\ge8$ and
[[../library/extremal_graph_theory/chen_chen_2026_counterexamples_two_conjectures_diameter_clique_free_graphs/theorem_3_5|Theorem 3.5]]
covers odd $k\ge7$. The latter uses a different construction and
does not enter the disproof of part (ii). The colorable version
holds for $k=3,4$ by
[[../library/extremal_graph_theory/czabarka_2023_maximum_diameter_3_4_colorable_graphs/theorem_4|Theorem 4 of CSS23]].
For the colorable case the CSS21 preprint gives the weaker bounds
$(3-1/(k-1))n/\delta+O(1)$ for
[[../library/extremal_graph_theory/czabarka_2021_counterexamples_conjecture_erdos_pach_pollack_tuza/theorem_3|all $k\ge3$]]
and $57n/(23\delta)+O(1)$ for
[[../library/extremal_graph_theory/czabarka_2021_counterexamples_conjecture_erdos_pach_pollack_tuza/theorem_4|$k=3$]].
Kitamura claims results on the $K_{k+1}$-free version for $3\le k\le6$.

**Coverage.** The search on 17 September 2026 included erdosproblems.com,
the community database, formal-conjectures, Kitamura's repository
description, arXiv, Crossref and Semantic Scholar. The counterexamples
to part (i) are cited from the CSS21 preprint at statement depth.
The written proofs of both Chen and Chen constructions were
[[problems/extremal_graph_theory/E0612/claims/evidence/verify/whole_claim/_index|independently checked]].

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/extremal_graph_theory/cambie_2025_sharp_results_erdos_pach_pollack_tuza/_index|cambie_2025_sharp_results_erdos_pach_pollack_tuza]]
- [[../library/extremal_graph_theory/cambie_2025_sharp_results_erdos_pach_pollack_tuza/counterexample_p4|cambie_2025_sharp_results_erdos_pach_pollack_tuza / counterexample_p4]]
- [[../library/extremal_graph_theory/chen_chen_2026_counterexamples_two_conjectures_diameter_clique_free_graphs/_index|chen_chen_2026_counterexamples_two_conjectures_diameter_clique_free_graphs]]
- [[../library/extremal_graph_theory/chen_chen_2026_counterexamples_two_conjectures_diameter_clique_free_graphs/theorem_2_7|chen_chen_2026_counterexamples_two_conjectures_diameter_clique_free_graphs / theorem_2_7]]
- [[../library/extremal_graph_theory/chen_chen_2026_counterexamples_two_conjectures_diameter_clique_free_graphs/theorem_3_5|chen_chen_2026_counterexamples_two_conjectures_diameter_clique_free_graphs / theorem_3_5]]
- [[../library/extremal_graph_theory/czabarka_2009_diameter_4_colourable_graphs/_index|czabarka_2009_diameter_4_colourable_graphs]]
- [[../library/extremal_graph_theory/czabarka_2009_diameter_4_colourable_graphs/theorem_1|czabarka_2009_diameter_4_colourable_graphs / theorem_1]]
- [[../library/extremal_graph_theory/czabarka_2021_counterexamples_conjecture_erdos_pach_pollack_tuza/_index|czabarka_2021_counterexamples_conjecture_erdos_pach_pollack_tuza]]
- [[../library/extremal_graph_theory/czabarka_2021_counterexamples_conjecture_erdos_pach_pollack_tuza/conjecture_2|czabarka_2021_counterexamples_conjecture_erdos_pach_pollack_tuza / conjecture_2]]
- [[../library/extremal_graph_theory/czabarka_2021_counterexamples_conjecture_erdos_pach_pollack_tuza/theorem_11|czabarka_2021_counterexamples_conjecture_erdos_pach_pollack_tuza / theorem_11]]
- [[../library/extremal_graph_theory/czabarka_2021_counterexamples_conjecture_erdos_pach_pollack_tuza/theorem_3|czabarka_2021_counterexamples_conjecture_erdos_pach_pollack_tuza / theorem_3]]
- [[../library/extremal_graph_theory/czabarka_2021_counterexamples_conjecture_erdos_pach_pollack_tuza/theorem_4|czabarka_2021_counterexamples_conjecture_erdos_pach_pollack_tuza / theorem_4]]
- [[../library/extremal_graph_theory/czabarka_2021_counterexamples_conjecture_erdos_pach_pollack_tuza/theorem_6|czabarka_2021_counterexamples_conjecture_erdos_pach_pollack_tuza / theorem_6]]
- [[../library/extremal_graph_theory/czabarka_2023_maximum_diameter_3_4_colorable_graphs/_index|czabarka_2023_maximum_diameter_3_4_colorable_graphs]]
- [[../library/extremal_graph_theory/czabarka_2023_maximum_diameter_3_4_colorable_graphs/theorem_4|czabarka_2023_maximum_diameter_3_4_colorable_graphs / theorem_4]]
- [[../library/extremal_graph_theory/erdos_1989_radius/_index|erdos_1989_radius]]
- [[../library/extremal_graph_theory/erdos_1989_radius/conjecture_p78|erdos_1989_radius / conjecture_p78]]
- [[../library/extremal_graph_theory/erdos_1989_radius/theorem_1|erdos_1989_radius / theorem_1]]
- [[../library/extremal_graph_theory/erdos_1989_radius/theorem_2|erdos_1989_radius / theorem_2]]
- [[../library/extremal_graph_theory/erdos_1989_radius/theorem_3|erdos_1989_radius / theorem_3]]

<!-- END problem library links -->
