---
name: problems/ramsey_theory/E0562
title: Problem 562
desc: |
  The proposed order $\log_{r-1}R_r(n)\asymp_r n$ for every $r\ge3$
  fails at $r=3$. For triples the double logarithm is $O((\log n)^3)$.
tags:
- Graph theory
- Ramsey theory
- Hypergraphs
status: solved
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T04:32:30Z
---

# Problem 562

[[problems/ramsey_theory/_index|..]]

[[problems/ramsey_theory/E0562/claims/_index|claims/]]: The 1 claim page of Problem 562, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $R_r(n)$ denote the $r$-uniform hypergraph Ramsey number: the
minimal $m$ such that if we $2$-colour all edges of the complete $r$-uniform
hypergraph on $m$ vertices then there must be some monochromatic copy of the
complete $r$-uniform hypergraph on $n$ vertices.

Prove that, for $r\geq 3$,

$$
\log_{r-1} R_r(n) \asymp_r n,
$$

where $\log_{r-1}$ denotes the $(r-1)$-fold iterated logarithm. That is, does
$R_r(n)$ grow like

$$
2^{2^{\cdots n}}
$$

where the tower of exponentials has height $r-1$?

**Formulation.** The erdosproblems.com wording as accessed 2026-09-17 (page last
edited 18 January 2026). $R_r(n)$ is the two-color Ramsey number of the complete
$r$-uniform hypergraph on $n$ vertices; in [EHR65] it is $g(n,r)=f(n,n,r)$,
the least $a$ with $a\to(n,n)^r$, and in the recent literature $r_r(n,n)$ or
$r(K_n^{(r)};2)$. The relation $\log_{r-1}R_r(n)\asymp_rn$ asks for constants
$c_r,C_r>0$ with $c_rn\le\log_{r-1}R_r(n)\le C_rn$ for all large $n$, that is,
for $R_r(n)$ to lie between two towers of $r-1$ exponentiations above a linear
function of $n$ (for $r=3$, between $2^{2^{c_3n}}$ and $2^{2^{C_3n}}$). The
upper half is a theorem of Erdős and Rado (1952), so the problem is the lower
half: a tower of height $r-1$ as a lower bound. The case $r=3$ is
[[problems/ramsey_theory/E0564/_index|Problem 564]], which erdosproblems.com
files as a special case of this one. This page counts tower height as the number
of exponentiations above the top term, as erdosproblems.com's picture does;
[EHR65] counts "factors", one more than that, and the recent literature writes
$\mathrm{twr}_i$ with $\mathrm{twr}_1(x)=x$, so that the problem asks for
$R_r(n)\ge\mathrm{twr}_r(c_rn)$.

**Status.** No. The
[[problems/ramsey_theory/E0562/claims/2026_12_16_alweiss|proof by Codex submitted by Ryan Alweiss]]
gives $\log\log R_3(n)=O((\log n)^3)=o(n)$. The lower bound fails
at $r=3$, even with constants depending on $r$. This answers the
universal question without settling any individual case $r\ge4$.

**Source.** T. F. Bloom,
[Erdős Problem #562](https://www.erdosproblems.com/562),
accessed 2026-09-17. The commentary attributes the question to [EHR65]
and identifies Problem 564 as its special case for triples. The page
was last edited on 18 January 2026. It carried the label OPEN and the
note that no finite computation could resolve the question.

**References.**

- [Al26] Alweiss, R. (submitting contributor), *An upper bound for diagonal
  two-colour Ramsey numbers of triples*,
  [Hexagon 2612.02598v2](https://hexagonmath.org/2612.02598v2),
  19 December 2026, Theorem 1.1, p. 1. The source credits Codex with
  the argument and manuscript.
- [EHR65] Erdős, P., Hajnal, A. and Rado, R., Partition relations for
  cardinal numbers. Acta Math. Acad. Sci. Hungar. 16 (1965), no. 1--2,
  93--196, doi:10.1007/BF01886396; Section 16, printed pp. 139--140.
  Library home:
  [[../library/ramsey_theory/erdos_1965_partition_relations_cardinal_numbers/_index|erdos_1965_partition_relations_cardinal_numbers]].
- [ErRa52] Erdős, P. and Rado, R., Combinatorial theorems on
  classifications of subsets of a given set. Proc. London Math. Soc. (3) 2
  (1952), 417--439, doi:10.1112/plms/s3-2.1.417. The source of the upper
  bound 16.3; not held.
- [Er47] Erdős, P., Some remarks on the theory of graphs. Bull. Amer. Math.
  Soc. 53 (1947), 292--294. The source [EHR65] cites for 16.2 and, "without
  detailed proof", for the $r=3$ lower bound 16.4; not held; context.
- [EHMR84] Erdős, P., Hajnal, A., Máté, A. and Rado, R., Combinatorial set
  theory: partition relations for cardinals. Studies in Logic and the
  Foundations of Mathematics 106, North-Holland (1984). Credited by
  erdosproblems.com's Problem 564 commentary with the four-color, 3-uniform
  double-exponential lower bound; [BHS25] does not cite it, crediting the
  general four-color bound to the Erdős--Hajnal stepping-up construction
  via Graham, Rothschild and Spencer. Not held.
- [BHS25] Bradač, D., Hunter, Z. and Sudakov, B., Lower bounds for Ramsey
  numbers of bounded degree hypergraphs. J. Combin. Theory Ser. B 179
  (2026), 250--269, doi:10.1016/j.jctb.2026.04.002; arXiv:2502.20863v3.
  Its introduction's summary of the tower bounds, p. 1. Library home:
  [[../library/ramsey_theory/bradac_2025_lower_bounds_ramsey_numbers_bounded_degree/_index|bradac_2025_lower_bounds_ramsey_numbers_bounded_degree]];
  result page
  [[../library/ramsey_theory/bradac_2025_lower_bounds_ramsey_numbers_bounded_degree/remark_p1|remark, p. 1]].
- [BDHLW26] Bai, H., Du, L., Hu, X., Liu, R. and Wang, G., New tower-type
  lower bounds for hypergraph Ramsey numbers. arXiv:2606.24198v1 (23 June
  2026), 14 pages; preprint, no journal record; its introduction's
  restatement of the general bounds, pp. 1--2, and Theorems 1.2--1.3.
  Library home:
  [[../library/ramsey_theory/bai_2026_new_tower_type_lower_bounds_hypergraph/_index|bai_2026_new_tower_type_lower_bounds_hypergraph]].
- [PRW26] Pudlák, P., Rödl, V. and Wesley, W. J., A lower bound on the
  Ramsey number $R_k(k+1,k+1)$. Adv. Comb. 2026, Paper No. 3,
  doi:10.19086/aic.2026.3 (Crossref record dated 24 April 2026). Not held;
  known here through [BDHLW26].
- [CFS10] Conlon, D., Fox, J. and Sudakov, B., Hypergraph Ramsey numbers.
  J. Amer. Math. Soc. 23 (2010), 247--266; arXiv:0808.3760 (abstract
  read). Off-diagonal and three-color bounds; not held.
- [CFS13] Conlon, D., Fox, J. and Sudakov, B., An improved bound for the
  stepping-up lemma. Discrete Appl. Math. 161 (2013), 1191--1196;
  arXiv:0907.0283 (abstract read). Not held.
- [DoMu26] Dobák, D. and Mulrenin, E., Recursive upper bounds for the
  vertex online Ramsey game with applications to hypergraph Ramsey numbers.
  arXiv:2605.16607v1 (15 May 2026). Preprint; abstract only.

**Formalization.** The preprint gives no formal proof. In the
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/562.lean)
for this problem, `erdos_562` used the $(r-1)$-fold iterate of
the natural logarithm and asymptotic order at infinity for each
$r\ge3$. Its proof was `sorry`. The community database recorded a
formal statement since 30 December 2025 and no formal proof as of
17 September 2026.

## Current assessment

**Where the lower bound fails.** At $r=3$ the subscript on the
logarithm counts two iterations. The two-color Ramsey number in
[[../library/ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/theorem_1_1|Theorem 1.1 of Hexagon v2]]
is exactly $R_3(n)$. Its proof refines classes of pairs, halving
the target clique size at each step. The resulting upper bound gives

$$
0\le\frac{\log\log R_3(n)}{n}\le\frac{C(\log n)^3}{n}\longrightarrow0
$$

for all sufficiently large $n$, since $R_3(n)\ge n$. Changing the
logarithm base above one rescales the double logarithm and adds a
constant. No choice of base supplies the missing positive lower
constant $c_3$. This is the obstruction in
[[problems/ramsey_theory/E0564/_index|Problem 564]].

**Origin.** In [EHR65], §16, pp. 139–140, the
[[../library/ramsey_theory/erdos_1965_partition_relations_cardinal_numbers/conjecture_p140|conjecture in (1)]]
has $r$ factors, including its final argument $c_rn$. This means
$r-1$ exponentiations. At $r=3$ the preceding display spells out
$2^{2^{c_3n}}$. The
[[../library/ramsey_theory/erdos_1965_partition_relations_cardinal_numbers/statement_16_4|lower bound 16.4]]
is $2^{cn^2}$ for triples. The section omits proofs. Its Lemma 6 gives
a stepping-up inequality for $r>4$ in print, although the subsequent
deduction starts at $r=4$. The disproof uses neither this inequality
nor the historical lower bound.

**Other regimes.** The
[[../library/ramsey_theory/bai_2026_new_tower_type_lower_bounds_hypergraph/theorem_1_2|bound for a clique one larger than the uniformity]]
and the
[[../library/ramsey_theory/bai_2026_new_tower_type_lower_bounds_hypergraph/theorem_1_3|auxiliary tower estimates]]
in [BDHLW26] concern growing uniformity. The three-color result in
[CFS10] and the four-color construction described by [BHS25] change
the number of colors. None supplies the proposed two-color lower
bound for fixed $r$.

## Known Results

The
[[../library/ramsey_theory/erdos_1965_partition_relations_cardinal_numbers/statement_16_3|Erdős–Rado upper bound]]
gives $\log_{r-1}R_r(n)=O_r(n)$. For fixed $r\ge3$, [BHS25], p. 1,
records the two-color lower bound
$R_r(n)\ge\mathrm{twr}_{r-1}(\Omega_r(n^2))$ and a four-color lower
bound with one more exponentiation. At $r=3$ the two-color bounds
therefore leave a gap between order $\log n$ below and order
$(\log n)^3$ above for the double logarithm.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/_index|alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples]]
- [[../library/ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/theorem_1_1|alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples / theorem_1_1]]
- [[../library/ramsey_theory/bai_2026_new_tower_type_lower_bounds_hypergraph/_index|bai_2026_new_tower_type_lower_bounds_hypergraph]]
- [[../library/ramsey_theory/bai_2026_new_tower_type_lower_bounds_hypergraph/theorem_1_2|bai_2026_new_tower_type_lower_bounds_hypergraph / theorem_1_2]]
- [[../library/ramsey_theory/bai_2026_new_tower_type_lower_bounds_hypergraph/theorem_1_3|bai_2026_new_tower_type_lower_bounds_hypergraph / theorem_1_3]]
- [[../library/ramsey_theory/bradac_2025_lower_bounds_ramsey_numbers_bounded_degree/_index|bradac_2025_lower_bounds_ramsey_numbers_bounded_degree]]
- [[../library/ramsey_theory/bradac_2025_lower_bounds_ramsey_numbers_bounded_degree/remark_p1|bradac_2025_lower_bounds_ramsey_numbers_bounded_degree / remark_p1]]
- [[../library/ramsey_theory/erdos_1965_partition_relations_cardinal_numbers/_index|erdos_1965_partition_relations_cardinal_numbers]]
- [[../library/ramsey_theory/erdos_1965_partition_relations_cardinal_numbers/conjecture_p140|erdos_1965_partition_relations_cardinal_numbers / conjecture_p140]]
- [[../library/ramsey_theory/erdos_1965_partition_relations_cardinal_numbers/statement_16_3|erdos_1965_partition_relations_cardinal_numbers / statement_16_3]]
- [[../library/ramsey_theory/erdos_1965_partition_relations_cardinal_numbers/statement_16_4|erdos_1965_partition_relations_cardinal_numbers / statement_16_4]]
- [[../library/ramsey_theory/erdos_1997_some_my_favorite_problems_results/display_4_3|erdos_1997_some_my_favorite_problems_results / display_4_3]]

<!-- END problem library links -->
