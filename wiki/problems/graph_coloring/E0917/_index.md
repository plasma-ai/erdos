---
name: problems/graph_coloring/E0917
title: Problem 917
desc: |
  Asks whether the largest number $f_k(n)$ of edges in a $k$-critical graph on
  $n$ vertices satisfies $f_k(n)\gg_k n^2$, whether $f_6(n)\sim n^2/4$, and
  whether a proposed asymptotic holds for $k\geq6$. The first is proved, the
  second is open, and the third fails when $k$ is not a multiple of $3$.
tags:
- Graph theory
- Chromatic number
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T04:32:30Z
---

# Problem 917

[[problems/graph_coloring/_index|..]]

[[problems/graph_coloring/E0917/claims/_index|claims/]]: The 5 claim pages of Problem 917, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $k\geq 4$ and $f_k(n)$ be the largest number of edges in a
graph on $n$ vertices which has chromatic number $k$ and is critical (i.e.
deleting any edge reduces the chromatic number).

Is it true that

$$
f_k(n) \gg_k n^2?
$$

Is it true that

$$
f_6(n)\sim n^2/4?
$$

More generally, is it true that, for $k\geq 6$,

$$
f_k(n) \sim \frac{1}{2}\left(1-\frac{1}{\lfloor k/3\rfloor}\right)n^2?
$$

**Criticality convention.** erdosproblems.com defines edge-criticality.
Luo–Ma–Yang define a $k$-critical graph by requiring every proper subgraph to be
$(k-1)$-colorable; write $g_k(m)$ for their corresponding maximum, with
$g_k(m)=0$ when no such graph exists. Their lower constructions therefore
belong directly to erdosproblems.com's larger class. In the other direction,
delete the isolates from a site-critical graph. Every remaining vertex $v$ lies
on an edge $e$, and a $(k-1)$-coloring after deleting $e$ restricts to one after
deleting $v$. The core is therefore proper-subgraph-critical. Conversely,
padding such a core with isolates preserves site-criticality. Thus the exact
convention transfer is

$$
f_k(n)=\max_{m\leq n}g_k(m).
$$

Luo–Ma–Yang's exact-size upper bounds must be maximized over $m\leq n$ rather
than copied with the page's $n$ unchanged.

**Status.** Toft's constructions prove the quadratic lower bound and
refute the third question's asymptotic for $3\nmid k$. Gu claims a
refutation at every multiple of three from twelve on. Zagaynov gives a
separate claim at eighteen. Davis claims a lower bound that also refutes
the prediction at nine, and Nistal claims the matching leading term for
every $k\ge9$. The six-color asymptotic remains open.

**Source.** [erdosproblems.com/917](https://www.erdosproblems.com/917), snapshot
accessed 2026-09-07. Cite as: T. F. Bloom, Erdős Problem #917,
https://www.erdosproblems.com/917, accessed 2026-09-07.

**References.**

- [Di52] Dirac, G. A., A property of $4$-chromatic graphs and some remarks on
  critical graphs. J. London Math. Soc. (1952), 85–92.
- [Er69b] Erdős, P.,
  [[../library/graph_coloring/erdos_1969_problems_results_chromatic_graph_theory/_index|Problems and results in chromatic graph theory]].
  Proof Techniques in Graph Theory (1969), 27–35.
- [Er93] Erdős, Paul, Some of my favorite solved and unsolved problems in graph
  theory. Quaestiones Math. 16 (1993), 333--350; Chapter IV, printed p. 341:
  Dirac's 6-critical graph on $n$ vertices with more than $n^2/4$ edges,
  Toft's 4-chromatic critical graph with more than $n^2/16$ edges, and that
  $f_k(n)$ is unknown for $k>3$, with not even the existence of
  $\lim f_k(n)/n^2=\lambda_k$ established. erdosproblems.com cites p. 341.
  Library home:
  [[../library/extremal_graph_theory/erdos_1993_my_favorite_solved_unsolved_problems_graph_theory/_index|erdos_1993_my_favorite_solved_unsolved_problems_graph_theory]].
- [LMY23] Luo, Cong; Ma, Jie; and Yang, Tianchi,
  [[../library/graph_coloring/luo_2023_maximum_number_edges_critical_graphs/_index|On the maximum number of edges in $k$-critical graphs]].
  Combin. Probab. Comput. **32** (2023), 900–911.
- [St87] Stiebitz, M.,
  [Subgraphs of colour-critical graphs](https://doi.org/10.1007/BF02579307).
  Combinatorica **7** (1987), 303–312.
- [To70] Toft, B., On the maximal number of edges of critical $k$-chromatic
  graphs. Studia Sci. Math. Hungar. **5** (1970), 461–470.
- [Gu26] Gu, Qiyuan,
  [[../library/graph_coloring/gu_2026_twelve_critical_graphs/_index|Dense critical graphs and Erdős Problem 917]].
  Hexagon 2612.00037v1 (2026).
- [Da26] Davis, Cinna,
  [[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_917|Dense critical graphs from two selected grids]].
- [Ni26] Nistal, Jaime,
  [[../library/graph_coloring/nistal_2026_maximum_number_edges_critical_graphs_chromatic_number_least_nine/_index|The maximum number of edges in critical graphs of chromatic number at least nine]].
  aiXiv 2612.05555v1 (2026).

**Formalization.** Palomar records
[Wentao Li's odd-cycle joins](https://palomar-registry.org/entry?id=PALOMAR-2026-11-27-000059&version=1)
and
[Skyler Niedzielski's critical graph results](https://palomar-registry.org/entry?id=PALOMAR-2026-12-13-000001&version=1),
including
[[problems/graph_coloring/E0917/claims/1970_01_01_toft|Toft's bounds]]
and
[[../library/number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_917_variants_stiebitz_upper|Stiebitz's upper bound]].
Both use vertex and edge criticality. Gu, Zagaynov and Davis give Lean
developments of their respective lower constructions. No local rebuild
or replay of these proofs is recorded.

## Current assessment

**Status target and outcomes.** The three questions have distinct answers:

1. Luo–Ma–Yang report that Toft proved, for every $k\geq4$, a constant
   $c_k>0$ with $g_k(n)\geq c_kn^2$ for every $n\geq k$ except $n=k+1$.
   Since $f_k(n)\geq g_k(n)$, this proves the first question at result level.
2. No source listed below proves or refutes $f_6(n)\sim n^2/4$, and Bloom's
   catalog labeled the problem OPEN (accessed 2026-10-06).
3. The Toft constants reported by Luo–Ma–Yang exceed the proposed coefficient
   for each nonzero residue class modulo $3$ along infinitely many $n$. Thus
   the universal third assertion is false. At multiples of three,
   [[problems/graph_coloring/E0917/claims/2026_09_05_gu|Gu]]
   claims a refutation for $k\ge12$ and
   [[problems/graph_coloring/E0917/claims/2026_11_29_zagaynov|Zagaynov]]
   one at $k=18$ using a different pattern of missing edges.
   [[problems/graph_coloring/E0917/claims/2026_12_11_davis|Davis]]
   claims a lower bound starting at $k=7$ that gives $2/5$ at nine
   colors, above the predicted $1/3$.
   [[problems/graph_coloring/E0917/claims/2026_12_16_nistal|Nistal]]
   claims a matching upper bound for every $k\ge9$.

**Evidence and search scope.** Search scope: the erdosproblems.com problem page,
discussion thread and proof-claims tab (the tab also as it stood on
2026-10-06), Erdős's complete 1969 survey, and arXiv:2301.01656v1 of
Luo–Ma–Yang. The attribution of the constructions follows Luo–Ma–Yang;
erdosproblems.com's competing credit to Stiebitz is recorded on Toft's claim
page. The reading of 20 December 2026 covered Gu's revised Zenodo and
Hexagon papers, Zagaynov's submission, Davis's proof and Lean statements,
Nistal's aiXiv paper and the two Palomar records above. The new claims
were read at statement level with selected proof steps. No independent
proof review or verification of Nistal's computations is recorded here.

**Proof claims on erdosproblems.com.** On 2026-10-06 the erdosproblems.com
proof-claims tab carried one entry: Qiyuan Gu's partial claim of 5 September
2026 that the general formula fails at $k=12$, recorded as a pending claim on
its [[problems/graph_coloring/E0917/claims/2026_09_05_gu|claim page]], which
names the AI systems the entry discloses and links both Zenodo versions.

## Progress

Erdős records Dirac's construction, which gives

$$
f_6(4t+2)\geq4t^2+8t+3
$$

by completely joining two copies of the odd cycle $C_{2t+1}$. He also records
the exact divisible-by-$3$ generalization

$$
f_{3q}\bigl(q(2t+1)\bigr)
\geq \binom{q}{2}(2t+1)^2+q(2t+1),
$$

and says that even the $k=6$ limit was not then proved.

Luo–Ma–Yang's introduction attributes to Toft the all-$k$ quadratic lower
bound above. For $k\geq6$, it also reports infinitely many $n$ with

$$
g_k(n)\geq\left(\frac12-\frac{3}{2k-\delta_k}\right)n^2,
$$

where

$$
\delta_k=
\begin{cases}
0,&k=3m,\\
8/7,&k=3m+1,\\
44/23,&k=3m+2.
\end{cases}
$$

The corresponding coefficients are

$$
\frac12\left(1-\frac1m\right),\qquad
\frac12\left(1-\frac1{m+1/7}\right),\qquad
\frac12\left(1-\frac1{m+8/23}\right).
$$

Since $f_k(n)\geq g_k(n)$, the last two are strictly larger than the page's
coefficient $\frac12(1-1/m)$ and disprove the proposed asymptotic for
$k\not\equiv0\pmod3$. erdosproblems.com attributes these nonmultiple
constructions to Stiebitz, while Luo–Ma–Yang attribute the displayed formula to
Toft; Toft's claim page follows Luo–Ma–Yang and records the conflict.

For the narrower proper-subgraph-critical convention, Luo–Ma–Yang prove on
p. 3 that, for fixed $k\geq4$ and sufficiently large $n$,

$$
g_k(n)\leq e(T_{k-2}(n))-c_kn^2,
\qquad
c_k\geq\frac{1}{36(k-1)^2},
$$

and that $g_4(n)<0.164n^2$. These are upper-bound progress, not solutions to
the $k=6$ or multiples-of-$3$ asymptotics. For the erdosproblems.com convention
they must be applied to the non-isolated core and then maximized over its size.

Gu's revised Theorem 1 claims sequences with density tending to
$(k-4)/(2(k-2))$ for even $k\ge8$ and $(k-5)/(2(k-3))$ for odd $k\ge9$.
At $k=12$ this gives $2/5>3/8$, but at $k=9$ it gives exactly $1/3$.

Davis uses $k-4$ grids and claims that every edge joining different grids
survives in a critical subgraph. For $k\ge7$ this would give

$$
f_k(n)\ge\frac{k-5}{2(k-4)}n^2-O_k(n^{3/2}).
$$

Nistal claims that for every fixed $k\ge9$ the deficit from this quadratic
term has order $n^{3/2}$ for both $g_k$ and $f_k$.

## Known Results

- [[../library/graph_coloring/erdos_1969_problems_results_chromatic_graph_theory/_index|Erdős 1969, printed p. 28]]:
  Dirac's $k=6$ lower construction and the divisible-by-$3$ historical
  generalization.
- [[../library/graph_coloring/luo_2023_maximum_number_edges_critical_graphs/_index|Luo–Ma–Yang]]:
  Toft's reported all-$k$ quadratic lower bound, the exact residue-class
  constants, and Theorems 1.1–1.2 on p. 3.
- [[../library/graph_coloring/gu_2026_twelve_critical_graphs/corollary_2_revised|Gu, Corollary 2]]
  claims strict improvement over Toft for $k\ge8$ except nine.
- [[../library/graph_coloring/zagaynov_2026_erdos_917_variants_three_dvd/not_three_dvd|Zagaynov]]
  claims $f_{18}(n)>1.001(5/12)n^2$ for arbitrarily large $n$.
- Yi Yu's [first](https://doi.org/10.5281/zenodo.24739374) and
  [second](https://doi.org/10.5281/zenodo.24802080) abstracts describe
  bounds on the smallest of three parts of a six-critical graph given
  bounds on missing neighbors in other parts and on the exceptional set.
  These conditional estimates leave the six-color asymptotic open.
- [[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_917|Davis]]
  claims the lower coefficient $(k-5)/(2(k-4))$ for $k\ge7$.
  [[../library/graph_coloring/nistal_2026_maximum_number_edges_critical_graphs_chromatic_number_least_nine/theorem_1|Nistal]]
  claims this is the leading coefficient for $k\ge9$.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_917|davis_2026_solved_conjectures / erdos_917]]
- [[../library/extremal_graph_theory/erdos_1993_my_favorite_solved_unsolved_problems_graph_theory/_index|erdos_1993_my_favorite_solved_unsolved_problems_graph_theory]]
- [[../library/graph_coloring/erdos_1969_problems_results_chromatic_graph_theory/_index|erdos_1969_problems_results_chromatic_graph_theory]]
- [[../library/graph_coloring/erdos_1988_some_aspects_my_work_gabriel_dirac/_index|erdos_1988_some_aspects_my_work_gabriel_dirac]]
- [[../library/graph_coloring/erdos_1988_some_aspects_my_work_gabriel_dirac/inequality_1|erdos_1988_some_aspects_my_work_gabriel_dirac / inequality_1]]
- [[../library/graph_coloring/erdos_1988_some_aspects_my_work_gabriel_dirac/inequality_4|erdos_1988_some_aspects_my_work_gabriel_dirac / inequality_4]]
- [[../library/graph_coloring/gao_ma_2022_tight_bounds_towards_conjecture_gallai/_index|gao_ma_2022_tight_bounds_towards_conjecture_gallai]]
- [[../library/graph_coloring/gao_ma_2022_tight_bounds_towards_conjecture_gallai/lemma_5|gao_ma_2022_tight_bounds_towards_conjecture_gallai / lemma_5]]
- [[../library/graph_coloring/gao_ma_2022_tight_bounds_towards_conjecture_gallai/theorem_2|gao_ma_2022_tight_bounds_towards_conjecture_gallai / theorem_2]]
- [[../library/graph_coloring/gu_2026_twelve_critical_graphs/_index|gu_2026_twelve_critical_graphs]]
- [[../library/graph_coloring/gu_2026_twelve_critical_graphs/corollary_2_revised|gu_2026_twelve_critical_graphs / corollary_2_revised]]
- [[../library/graph_coloring/gu_2026_twelve_critical_graphs/proposition_3|gu_2026_twelve_critical_graphs / proposition_3]]
- [[../library/graph_coloring/gu_2026_twelve_critical_graphs/remark_p6|gu_2026_twelve_critical_graphs / remark_p6]]
- [[../library/graph_coloring/gu_2026_twelve_critical_graphs/theorem_1|gu_2026_twelve_critical_graphs / theorem_1]]
- [[../library/graph_coloring/jensen_2002_dense_critical_vertex_critical_graphs/_index|jensen_2002_dense_critical_vertex_critical_graphs]]
- [[../library/graph_coloring/jensen_2002_dense_critical_vertex_critical_graphs/theorem_1|jensen_2002_dense_critical_vertex_critical_graphs / theorem_1]]
- [[../library/graph_coloring/jensen_2002_dense_critical_vertex_critical_graphs/theorem_3|jensen_2002_dense_critical_vertex_critical_graphs / theorem_3]]
- [[../library/graph_coloring/jensen_2002_dense_critical_vertex_critical_graphs/theorem_4|jensen_2002_dense_critical_vertex_critical_graphs / theorem_4]]
- [[../library/graph_coloring/jensen_toft_2001_25_pretty_graph_colouring_problems/_index|jensen_toft_2001_25_pretty_graph_colouring_problems]]
- [[../library/graph_coloring/jensen_toft_2001_25_pretty_graph_colouring_problems/problem_12|jensen_toft_2001_25_pretty_graph_colouring_problems / problem_12]]
- [[../library/graph_coloring/luo_2023_maximum_number_edges_critical_graphs/_index|luo_2023_maximum_number_edges_critical_graphs]]
- [[../library/graph_coloring/luo_2023_maximum_number_edges_critical_graphs/lemma_2_1|luo_2023_maximum_number_edges_critical_graphs / lemma_2_1]]
- [[../library/graph_coloring/luo_2023_maximum_number_edges_critical_graphs/remark_p2|luo_2023_maximum_number_edges_critical_graphs / remark_p2]]
- [[../library/graph_coloring/luo_2023_maximum_number_edges_critical_graphs/theorem_1_1|luo_2023_maximum_number_edges_critical_graphs / theorem_1_1]]
- [[../library/graph_coloring/luo_2023_maximum_number_edges_critical_graphs/theorem_1_2|luo_2023_maximum_number_edges_critical_graphs / theorem_1_2]]
- [[../library/graph_coloring/nastase_et_al_2010_note_robust_critical_graphs_large_odd_girth/_index|nastase_et_al_2010_note_robust_critical_graphs_large_odd_girth]]
- [[../library/graph_coloring/nastase_et_al_2010_note_robust_critical_graphs_large_odd_girth/lemma_4|nastase_et_al_2010_note_robust_critical_graphs_large_odd_girth / lemma_4]]
- [[../library/graph_coloring/nastase_et_al_2010_note_robust_critical_graphs_large_odd_girth/lemma_7|nastase_et_al_2010_note_robust_critical_graphs_large_odd_girth / lemma_7]]
- [[../library/graph_coloring/nastase_et_al_2010_note_robust_critical_graphs_large_odd_girth/theorem_1|nastase_et_al_2010_note_robust_critical_graphs_large_odd_girth / theorem_1]]
- [[../library/graph_coloring/nistal_2026_maximum_number_edges_critical_graphs_chromatic_number_least_nine/_index|nistal_2026_maximum_number_edges_critical_graphs_chromatic_number_least_nine]]
- [[../library/graph_coloring/pegden_2011_critical_graphs_without_triangles_optimum_density_construction/_index|pegden_2011_critical_graphs_without_triangles_optimum_density_construction]]
- [[../library/graph_coloring/pegden_2011_critical_graphs_without_triangles_optimum_density_construction/lemma_2_5|pegden_2011_critical_graphs_without_triangles_optimum_density_construction / lemma_2_5]]
- [[../library/graph_coloring/pegden_2011_critical_graphs_without_triangles_optimum_density_construction/theorem_1_3|pegden_2011_critical_graphs_without_triangles_optimum_density_construction / theorem_1_3]]
- [[../library/graph_coloring/pegden_2011_critical_graphs_without_triangles_optimum_density_construction/theorem_1_4|pegden_2011_critical_graphs_without_triangles_optimum_density_construction / theorem_1_4]]
- [[../library/graph_coloring/zagaynov_2026_erdos_917_variants_three_dvd/_index|zagaynov_2026_erdos_917_variants_three_dvd]]
- [[../library/number_theory/niedzielski_2026_formal_conjectures_proofs/_index|niedzielski_2026_formal_conjectures_proofs]]
- [[../library/number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_917_parts_i|niedzielski_2026_formal_conjectures_proofs / erdos_917_parts_i]]
- [[../library/number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_917_parts_iii|niedzielski_2026_formal_conjectures_proofs / erdos_917_parts_iii]]
- [[../library/number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_917_variants_lower_construction|niedzielski_2026_formal_conjectures_proofs / erdos_917_variants_lower_construction]]
- [[../library/number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_917_variants_not_asymptotic|niedzielski_2026_formal_conjectures_proofs / erdos_917_variants_not_asymptotic]]
- [[../library/number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_917_variants_stiebitz_upper|niedzielski_2026_formal_conjectures_proofs / erdos_917_variants_stiebitz_upper]]

<!-- END problem library links -->
