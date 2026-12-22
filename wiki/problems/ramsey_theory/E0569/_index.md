---
name: problems/ramsey_theory/E0569
title: Problem 569
desc: |
  Asks for the least constant $c_k$ such that $R(C_{2k+1},H)\le c_km$ for every
  graph $H$ with $m$ edges and no isolated vertices. Mira Leung proves
  the value $c_k=2k+1$ given by Cambie and Freschi.
tags:
- Graph theory
- Ramsey theory
status: solved
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T00:51:06Z
---

# Problem 569

[[problems/ramsey_theory/_index|..]]

[[problems/ramsey_theory/E0569/claims/_index|claims/]]: The 4 claim pages of Problem 569, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Let $k\geq 1$. What is the best possible $c_k$ such that

$$
R(C_{2k+1},H)\leq c_k m
$$

for any graph $H$ on $m$ edges without isolated vertices?

**Status.** The best constant is $c_k=2k+1$ for every $k\ge1$.
[[problems/ramsey_theory/E0569/claims/2026_12_01_leung|Mira Leung]]
proved this in Lean. The one-edge graph attains the bound.
[[problems/ramsey_theory/E0569/claims/2026_06_09_cambie_freschi|Cambie and Freschi]]
gave this answer in a preprint whose stronger bound for cycles of
all lengths is disputed.
The triangle case $c_1=3$ follows from $R(C_3,K_2)=3$ and the bound
$R(C_3,H)\le 2m+1$ proved independently by
[[problems/ramsey_theory/E0569/claims/1993_07_01_sidorenko|Sidorenko]]
and
[[problems/ramsey_theory/E0569/claims/1994_02_01_goddard_kleitman|Goddard and Kleitman]].

**Source.** [erdosproblems.com/569](https://www.erdosproblems.com/569), accessed
2026-09-09; the displayed formulation was unchanged from the 2026-09-04
import. Cite as: T. F. Bloom, Erdős Problem #569,
https://www.erdosproblems.com/569.

**Formalization.** The
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/569.lean)
sets the infimum of the positive admissible coefficients equal to $2k+1$
and links
[[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_569|Mira Leung's proof]].
The
[[../library/analysis/plby_2026_lean_proofs/erdos_569|development in Boris Alexeev's repository]]
states a least element. The account jackanderson123456 supplies another
[infimum proof](https://github.com/jackanderson123456/jsp000459-lean/blob/26713d59321b0c79c8ff9716e66dcc61a3d9f45a/Prize.lean).

## Current assessment

Leung's theorem gives the infimum of the admissible positive coefficients
as $2k+1$. The set is nonempty since in Lean the infimum of the empty
set of reals is zero. For $m>0$, the ratio $R(C_{2k+1},H)/m$ is a lower
bound for the set of admissible coefficients and hence is at most its
infimum. The only eligible graph with $m=0$ has no vertices and embeds
already at order zero. Thus $2k+1$ itself works for every eligible $H$.

For $H=K_2$ one has $R(C_\ell,K_2)=\ell$ for every $\ell\ge3$. Below
$\ell$ vertices an all-red coloring avoids both a red $C_\ell$ and a
blue edge. At order $\ell$, any coloring with no blue edge is entirely
red and contains $C_\ell$. Thus $H=K_2$ attains the ratio $2k+1$.

The case $k=1$ also follows from the classical triangle bound.
[[../library/ramsey_theory/goddard_1994_upper_bound_ramsey_numbers_triangle_graph/main_theorem|Goddard--Kleitman's theorem]]
(p. 1 of the author manuscript) gives
$R(C_3,H)\leq2m+1\leq3m$ for every $m\geq1$ and every eligible $H$.
Together with $R(C_3,K_2)=3$, this proves $c_1=3$.

Cambie and Freschi's Theorem 3 states that for every integer $\ell\geq3$,
every $m\geq1$, and every $m$-edge graph $H$ without isolated vertices,

$$
R(C_\ell,H)\leq(\ell-1)m+1\leq\ell m.
$$

For $\ell=2k+1$ the second bound gives the optimal coefficient. The
first bound would improve the estimate for each $m>1$ by $m-1$.
Leung's theorem specifies only the coefficient and concerns odd cycles.

The proof of Theorem 3 is not self-contained. Its case $\ell=3$, and its
last step for every $\ell\geq7$ (the bound $R(C_\ell,C_3)\leq2\ell+1$),
use the theorem of Goddard and Kleitman and of Sidorenko that
$R(C_3,H)\leq2m+1$, which has accepted claim pages under Problem 570
([[problems/ramsey_theory/E0570/claims/1994_02_01_goddard_kleitman|Goddard and Kleitman 1994]],
[[problems/ramsey_theory/E0570/claims/1993_07_01_sidorenko|Sidorenko 1993]]).
Its cases $\ell\in\{4,5,6\}$ rest on the preprint's Lemma 4 (p. 2), which
for connected $H$ cites Theorems 4.1, 4.5 and 4.7 of Jayawardene's 1999
thesis together with four small Ramsey numbers from Radziszowski's dynamic
survey. In particular the case $k=2$, that is $\ell=5$, comes through Lemma
4 from the thesis's Theorem 4.5, reported there as $R(C_5,H)\leq2m+2$ for
every connected $H$ on at least four vertices (printed as an equality; the
lemma uses the upper bound). This corpus does not hold the thesis, and
records the result second-hand on
[[problems/ramsey_theory/E0570/claims/1999_01_01_jayawardene|Jayawardene 1999]].

The selected source is the seven-page arXiv:2606.11174v1 preprint, submitted
9 June 2026. Its arXiv record listed only v1 on 9 September 2026 and on
7 October 2026. The erdosproblems.com page, accessed 9 September 2026, labeled
the problem OPEN with a last-edit date of 18 January 2026, but [the author's 10
June comment](https://www.erdosproblems.com/forum/thread/569#post-6917) links
the preprint as a solution. A later [full-proof
claim](https://www.erdosproblems.com/forum/thread/569/proof-claims#proof-claim-139)
links the same paper; that listing expressly does not certify that
erdosproblems.com has examined the proof. Both postings and the dispute below
are recorded on
[[problems/ramsey_theory/E0569/claims/2026_06_09_cambie_freschi|the claim page]]. The community database's
[entry](https://github.com/teorth/erdosproblems/blob/5308c57c700559416b9f205df274b136784203e7/data/problems.yaml#L9320-L9334),
on the same day, likewise carried the label open.

The three Lean developments address the same coefficient. Leung treats
the five-cycle directly by a second-neighborhood argument. The
[[../library/analysis/plby_2026_lean_proofs/erdos_569_cycle_bound|additive bound in Alexeev's repository]]
uses its own four-cycle and longer-cycle results, including the five-cycle
case for which the preprint cites Jayawardene's thesis.

[A 27 July 2026 comment on proof claim 139](https://www.erdosproblems.com/forum/thread/proof-claim:85e3a202633f4f7b8aaf1dd06d006ef4#post-8151)
links an automated audit, by the AI model the commenter names as GPT-5.6
Sol, alleging five repairable defects in the v1 proof,
including an auxiliary-graph mismatch in the second-neighborhood step and
induction applied to a subgraph that may contain isolated vertices. The
commenter had not checked the allegations manually. The checks of the
arXiv record through 7 October 2026 found only v1. The Lean developments
do not determine whether the printed argument has these defects.

The searches covered the erdosproblems.com problem, discussion and
proof-claim pages, the arXiv record and v1 PDF, and the community database's
entry. Exact-title web and OpenAlex searches located the
arXiv preprint but no journal version; Crossref returned no exact-title
publication record, and arXiv supplied no journal reference. This bounded
search does not establish that no publication or additional review exists.
The theorem, endpoint and start of its proof were checked on pp. 1--2; the
classical triangle theorem, historical question and two contextual results
below were checked at their cited pages.

## Progress

[[../library/ramsey_theory/erdos_1993_ramsey_size_linear_graphs/question_4|Erdős--Faudree--Rousseau--Schelp Question 4]]
(1993, printed p. 398) asks the same coefficient question in the normalized
form

$$
r(C_{2k+1},H_n)\leq c(2k+1)n.
$$

Here size $n$ means $n$ edges. For a fixed $k$, the two notations satisfy
$c_k=c(2k+1)$, so the optimal normalized value is $c=1$.

Two early-2026 papers gave sharper asymptotic information in restricted
regimes. Cambie, Freschi, Morawski, Petrova, and Pokrovskiy obtained an exact
eventual bound for fixed odd cycle lengths at least seven. Hng, Ji, and
Lamaison bounded a fixed odd cycle against a graph in terms of both its edge
and vertex counts. Cambie and Freschi's June preprint states a bound for
every cycle length and every positive $m$. Leung proves the resulting
coefficient for odd cycles, including the one-edge endpoint.

## Known Results

- [[problems/ramsey_theory/E0569/claims/2026_12_01_leung|Leung's Lean theorem]]
  gives $R(C_{2k+1},H)\le(2k+1)m$ for every $k\ge1$, with equality when
  $H=K_2$.

- [[../library/ramsey_theory/cambie_2026_general_bound_r_c_k_h/theorem_3|Cambie--Freschi Theorem 3]], p. 1 of
  arXiv:2606.11174v1, claims
  $R(C_\ell,H)\leq(\ell-1)m+1\leq\ell m$ for every $\ell\geq3$ and every
  positive $m$, with no size restriction relating $\ell$ and $m$.

- [[../library/ramsey_theory/cambie_2026_ramsey_number_cycle_versus_graph_given/theorem_3|Cambie--Freschi--Morawski--Petrova--Pokrovskiy Theorem 3]],
  p. 2 of arXiv:2601.10238v1, proves that for every fixed odd
  $\ell\geq7$ and all sufficiently large $m$,

  $$
  R(C_\ell,H)\leq2m+\left\lfloor\frac{\ell-1}{2}\right\rfloor.
  $$

  This is a sharper eventual bound for individual target sizes, but it does
  not determine the coefficient required uniformly down to $m=1$.

- [[../library/ramsey_theory/hng_2026_ramsey_size_linear_generalization/theorem_2|Hng--Ji--Lamaison Theorem 2]], p. 2 of
  arXiv:2603.25453v2, states that for every fixed $k\geq2$ there is $B_k$
  such that every no-isolate graph $G$ with $p$ vertices and $m$ edges
  satisfies

  $$
  r(C_{2k+1},G)\leq2m\bigl(1+B_km^{-1/20}\bigr)+p.
  $$

  The additional $p$ term and error term mean this result did not by itself
  identify the exact edge-only coefficient.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/analysis/plby_2026_lean_proofs/_index|plby_2026_lean_proofs]]
- [[../library/analysis/plby_2026_lean_proofs/erdos_569|plby_2026_lean_proofs / erdos_569]]
- [[../library/analysis/plby_2026_lean_proofs/erdos_569_cycle_bound|plby_2026_lean_proofs / erdos_569_cycle_bound]]
- [[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_569|leung_2026_formal_conjectures_proofs / erdos_569]]
- [[../library/ramsey_theory/cambie_2026_general_bound_r_c_k_h/_index|cambie_2026_general_bound_r_c_k_h]]
- [[../library/ramsey_theory/cambie_2026_general_bound_r_c_k_h/theorem_3|cambie_2026_general_bound_r_c_k_h / theorem_3]]
- [[../library/ramsey_theory/cambie_2026_ramsey_number_cycle_versus_graph_given/_index|cambie_2026_ramsey_number_cycle_versus_graph_given]]
- [[../library/ramsey_theory/cambie_2026_ramsey_number_cycle_versus_graph_given/theorem_3|cambie_2026_ramsey_number_cycle_versus_graph_given / theorem_3]]
- [[../library/ramsey_theory/erdos_1993_ramsey_size_linear_graphs/_index|erdos_1993_ramsey_size_linear_graphs]]
- [[../library/ramsey_theory/erdos_1993_ramsey_size_linear_graphs/question_4|erdos_1993_ramsey_size_linear_graphs / question_4]]
- [[../library/ramsey_theory/goddard_1994_upper_bound_ramsey_numbers_triangle_graph/_index|goddard_1994_upper_bound_ramsey_numbers_triangle_graph]]
- [[../library/ramsey_theory/goddard_1994_upper_bound_ramsey_numbers_triangle_graph/main_theorem|goddard_1994_upper_bound_ramsey_numbers_triangle_graph / main_theorem]]
- [[../library/ramsey_theory/hng_2026_ramsey_size_linear_generalization/_index|hng_2026_ramsey_size_linear_generalization]]
- [[../library/ramsey_theory/hng_2026_ramsey_size_linear_generalization/theorem_2|hng_2026_ramsey_size_linear_generalization / theorem_2]]

<!-- END problem library links -->
