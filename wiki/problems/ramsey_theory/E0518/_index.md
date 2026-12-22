---
name: problems/ramsey_theory/E0518
title: Problem 518
desc: |
  Every red-blue edge-coloring of a complete graph on $n\ge1$ vertices
  admits a cover by at most $\lfloor\sqrt n\rfloor$ paths of one color.
  The paths may intersect, and the bound is sharp.
tags:
- Graph theory
- Ramsey theory
status: solved
claim: proved
erdosproblems_label: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T03:51:04Z
---

# Problem 518

[[problems/ramsey_theory/_index|..]]

[[problems/ramsey_theory/E0518/claims/_index|claims/]]: The 2 claim pages of Problem 518, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Is it true that, in any two-colouring of the edges of $K_n$,
there exist $\sqrt{n}$ monochromatic paths, all of the same colour, which cover
all vertices?

**Formulation.** The wording follows erdosproblems.com on 18 September
2026. The number of paths is at most $\lfloor\sqrt n\rfloor$. Paths
may share vertices, and a single vertex counts as a path of either
color. This is the convention in [ChCh26], p. 2. In [ErGy95], p. 10,
Corollary 2 covers leftover vertices by singletons. Problem 2 asks to
halve that corollary's upper bound of $2\sqrt n$ paths. The commentary
on erdosproblems.com counts vertices where the corollary counts paths.

**Status.** Yes.
[[problems/ramsey_theory/E0518/claims/2026_07_24_chen_chen|Hangdi Chen and Yaojun Chen]]
proved the bound for every positive integer $n$.
[[problems/ramsey_theory/E0518/claims/2024_09_05_pokrovskiy_versteegen_williams|Pokrovskiy, Versteegen and Williams]]
had proved it for $n>20^{40}$. Some colorings require all
$\lfloor\sqrt n\rfloor$ paths.

**Source.** T. F. Bloom, [Erdős Problem #518](https://www.erdosproblems.com/518),
accessed 2026-09-18. The commentary credits [PVW24] with the affirmative
answer and cites [ErGy95] for the question.

**References.**

- [ErGy95] Erdős, P. and Gyárfás, A., Vertex covering with monochromatic
  paths. Math. Pannon. 6 (1995), no. 1, 7--10 (received October 1994). The
  Theorem, p. 8; Corollary 2 and Problem 2, p. 10. Library home:
  [[../library/ramsey_theory/erdos_1995_vertex_covering_monochromatic_paths/_index|erdos_1995_vertex_covering_monochromatic_paths]].
- [GeGy67] Gerencsér, L. and Gyárfás, A., On Ramsey-type problems. Ann.
  Univ. Sci. Budapest. Eötvös Sect. Math. 10 (1967), 167--170 (received 10
  February 1966). Theorem 1, p. 168; the two-path remark, footnote 1 on
  p. 169. The four pages are in the journal's archive scan of the volume
  (annalesm.elte.hu). Library home:
  [[../library/ramsey_theory/gerencser_1967_ramsey_type_problems/_index|gerencser_1967_ramsey_type_problems]].
- [PVW24] Pokrovskiy, A., Versteegen, L. and Williams, E., A proof of a
  conjecture of Erdős and Gyárfás on monochromatic path covers. J. Combin.
  Theory Ser. B 176 (2026), 551--560, doi:10.1016/j.jctb.2025.10.007;
  arXiv:2409.03623 (v1 5 September 2024; v2 7 October 2025, 8 pages).
  Theorems 1.1--1.3 and the construction, pp. 1--2 of the preprint.
  Library home:
  [[../library/ramsey_theory/pokrovskiy_2024_proof_conjecture_erdos_gyarfas_monochromatic_path/_index|pokrovskiy_2024_proof_conjecture_erdos_gyarfas_monochromatic_path]].
- [ChCh26] Chen, H. and Chen, Y., On monochromatic path covers conjecture
  of Erdős--Gyárfás. arXiv:2607.21915v1 (24 July 2026), 14 pages; an
  unrefereed preprint. Theorem 1.5, p. 2. Library home:
  [[../library/ramsey_theory/chen_2026_monochromatic_path_covers_conjecture_erdos_gyarfas/_index|chen_2026_monochromatic_path_covers_conjecture_erdos_gyarfas]].
- [Gy16] Gyárfás, A., Vertex covers by monochromatic pieces---a survey of
  results and problems. Discrete Math. 339 (2016), 1970--1977. The source
  [PVW24] cites for the conjecture's attribution; not held.
- [GyLe73] Gyárfás, A. and Lehel, J., A Ramsey-type problem in directed and
  bipartite graphs. Period. Math. Hungar. 3 (1973), 299--304. The bipartite
  path lemma [PVW24] uses (its Lemma 2.1); not held.
- [LTY26] Liu, X.-C., Teodomiro, J. and Yang, X., Sharp same-color cycle
  covers in two-colored complete graphs. arXiv:2608.27331v1 (27 August
  2026); abstract only: $\lceil\sqrt n\rceil$ monochromatic cycles of
  one color cover the vertex set for all $n$. Context, the cycle variant.
- [EuMo17] Eugster, M. and Mousset, F., Vertex covering with monochromatic
  pieces of few colours. arXiv:1711.01557v2; Electron. J. Combin. 25
  (2018) per [PVW24]. Abstract only; context, the $r$-color, $s$-color
  variant.

**Formalization.** None recorded. On 18 September 2026 the
[formal-conjectures directory](https://github.com/google-deepmind/formal-conjectures/tree/62fbe629b211d6b14ce65c56df0ec92866d2af42/FormalConjectures/ErdosProblems)
had no file for this problem and erdosproblems.com listed no formalized
statement.

## Current assessment

The paths must all have the same color, which can depend on the coloring.
If the paths may differ in color, two suffice [GeGy67, p. 169, footnote
1]. For paths of one color the
[[../library/ramsey_theory/erdos_1995_vertex_covering_monochromatic_paths/theorem_p8|theorem of Erdős and Gyárfás]]
gives $\ell$ paths covering at least $n(\ell+1)/(\ell+2)$ vertices.
Taking $\ell=\lfloor\sqrt n\rfloor$ and adding a singleton for each
missed vertex gives their
[[../library/ramsey_theory/erdos_1995_vertex_covering_monochromatic_paths/corollary_2|$2\sqrt n$ bound]].
Their
[[../library/ramsey_theory/erdos_1995_vertex_covering_monochromatic_paths/problem_2|Problem 2]]
asks whether $\sqrt n$ always suffices.

**Sharpness.** In the example of [PVW24], p. 1, put
$k=\lfloor\sqrt n\rfloor$ and partition the vertices into $A,B$ with
$|B|=k-1$. Color the edges within $A$ blue and all other edges red.
Every vertex of $B$ is isolated in blue, and covering $A$ takes at least
one more blue path. A red path has no two consecutive vertices in $A$,
so it contains at most $|B|+1=k$ vertices of $A$. Since
$|A|=n-k+1>k(k-1)$, even $k-1$ red paths cannot cover $A$.

**Upper bound.** Pokrovskiy, Versteegen and Williams proved
[[../library/ramsey_theory/pokrovskiy_2024_proof_conjecture_erdos_gyarfas_monochromatic_path/theorem_1_3|Theorem 1.3]]
for $n>20^{40}$ [PVW24, arXiv v2, p. 2]. For every $n$ their
[[../library/ramsey_theory/pokrovskiy_2024_proof_conjecture_erdos_gyarfas_monochromatic_path/proposition_3_4|Proposition 3.4]]
gives fewer than $\sqrt n+20^4$ paths. Their remark on p. 2 announces
$\sqrt n+10$ without a proof.

Chen and Chen's
[[../library/ramsey_theory/chen_2026_monochromatic_path_covers_conjecture_erdos_gyarfas/theorem_1_5|Theorem 1.5]]
[ChCh26, arXiv v1, p. 2] settles every order by one argument. In a
smallest counterexample write $n=k^2+r$. A red path and a blue path
can share at most $r$ vertices. Otherwise deleting their intersection
leaves fewer than $k^2$ vertices. A cover of the remainder by at most
$k-1$ paths extends to the whole graph by adding whichever of the two
paths has its color. If the remainder is empty, one path suffices.

Take a longest monochromatic path and call it blue. Chen and Chen
use this intersection bound to control the vertices outside the path.
They pair outside vertices through blue subpaths or use them to join
red paths. For $k\ge4$ they either build a cover in one color or force
a red path with too large an intersection. The remaining orders follow
by explicit cases for $k\le3$ [ChCh26, §3, pp. 3–13].

The cycle variant [LTY26] and covers using at most $s$ of $r$ colors
[EuMo17] are separate questions.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/extremal_graph_theory/gyarfas_2023_problems_close_my_heart/_index|gyarfas_2023_problems_close_my_heart]]
- [[../library/extremal_graph_theory/gyarfas_2023_problems_close_my_heart/problem_2_2|gyarfas_2023_problems_close_my_heart / problem_2_2]]
- [[../library/ramsey_theory/chen_2026_monochromatic_path_covers_conjecture_erdos_gyarfas/_index|chen_2026_monochromatic_path_covers_conjecture_erdos_gyarfas]]
- [[../library/ramsey_theory/chen_2026_monochromatic_path_covers_conjecture_erdos_gyarfas/theorem_1_5|chen_2026_monochromatic_path_covers_conjecture_erdos_gyarfas / theorem_1_5]]
- [[../library/ramsey_theory/erdos_1995_vertex_covering_monochromatic_paths/_index|erdos_1995_vertex_covering_monochromatic_paths]]
- [[../library/ramsey_theory/erdos_1995_vertex_covering_monochromatic_paths/corollary_1|erdos_1995_vertex_covering_monochromatic_paths / corollary_1]]
- [[../library/ramsey_theory/erdos_1995_vertex_covering_monochromatic_paths/corollary_2|erdos_1995_vertex_covering_monochromatic_paths / corollary_2]]
- [[../library/ramsey_theory/erdos_1995_vertex_covering_monochromatic_paths/problem_2|erdos_1995_vertex_covering_monochromatic_paths / problem_2]]
- [[../library/ramsey_theory/erdos_1995_vertex_covering_monochromatic_paths/theorem_p8|erdos_1995_vertex_covering_monochromatic_paths / theorem_p8]]
- [[../library/ramsey_theory/gerencser_1967_ramsey_type_problems/_index|gerencser_1967_ramsey_type_problems]]
- [[../library/ramsey_theory/gerencser_1967_ramsey_type_problems/footnote_p169|gerencser_1967_ramsey_type_problems / footnote_p169]]
- [[../library/ramsey_theory/gerencser_1967_ramsey_type_problems/theorem_1|gerencser_1967_ramsey_type_problems / theorem_1]]
- [[../library/ramsey_theory/pokrovskiy_2024_proof_conjecture_erdos_gyarfas_monochromatic_path/_index|pokrovskiy_2024_proof_conjecture_erdos_gyarfas_monochromatic_path]]
- [[../library/ramsey_theory/pokrovskiy_2024_proof_conjecture_erdos_gyarfas_monochromatic_path/proposition_3_4|pokrovskiy_2024_proof_conjecture_erdos_gyarfas_monochromatic_path / proposition_3_4]]
- [[../library/ramsey_theory/pokrovskiy_2024_proof_conjecture_erdos_gyarfas_monochromatic_path/theorem_1_3|pokrovskiy_2024_proof_conjecture_erdos_gyarfas_monochromatic_path / theorem_1_3]]

<!-- END problem library links -->
