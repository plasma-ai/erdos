---
name: problems/ramsey_theory/E0564
title: Problem 564
desc: |
  For the diagonal two-color Ramsey number of triples,
  $\log\log R_3(n)=O((\log n)^3)$. Thus for each fixed $c>0$
  one has $R_3(n)<2^{2^{cn}}$ for all sufficiently large $n$.
tags:
- Graph theory
- Ramsey theory
- Hypergraphs
status: solved
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:08:58Z
---

# Problem 564

[[problems/ramsey_theory/_index|..]]

[[problems/ramsey_theory/E0564/claims/_index|claims/]]: The 1 claim page of Problem 564, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $R_3(n)$ be the minimal $m$ such that if the edges of the
$3$-uniform hypergraph on $m$ vertices are $2$-coloured then there is a
monochromatic copy of the complete $3$-uniform hypergraph on $n$ vertices.

Is there some constant $c>0$ such that

$$
R_3(n) \geq 2^{2^{cn}}?
$$

**Formulation.** The erdosproblems.com wording as accessed 2026-09-17 (page last
edited 18 January 2026). $R_3(n)$ is the two-color Ramsey number of the complete
$3$-uniform hypergraph on $n$ vertices; in [EHR65] it is $g(n,3)=f(n,n,3)$, the
least $a$ with $a\to(n,n)^3$. The known upper bound has the same
double-exponential shape (statement 16.3 of [EHR65] gives
$R_3(n)\le2^{2^{4n-10}}$ for $n\ge3$), so a yes answer would fix $R_3(n)$ up to
the constant in the top exponent. erdosproblems.com files the problem as a
special case of [[problems/ramsey_theory/E0562/_index|Problem 562]], which asks
the same question for every uniformity. The wording does not say for which $n$
the bound must hold. It is read as its source reads it, for $n\ge3$ ([EHR65]
states its bounds for $2\le r\le b$), which agrees with the eventual reading up
to the value of $c$; for $n=1,2$ the inequality fails for every $c>0$, since
$R_3(1)=1$ and $R_3(2)=2$.

**Status.** No. The
[[problems/ramsey_theory/E0564/claims/2026_12_16_alweiss|proof by Codex submitted by Ryan Alweiss]]
gives $\log\log R_3(n)=O((\log n)^3)$. For every fixed $c>0$,
$R_3(n)<2^{2^{cn}}$ for all sufficiently large $n$. Even a top
exponent of $n^\epsilon$ is too large for any fixed $\epsilon>0$.

**Source.** T. F. Bloom,
[Erdős Problem #564](https://www.erdosproblems.com/564),
accessed 2026-09-17. The page was last edited on 18 January 2026.
It carried the label OPEN, listed a prize and noted that no finite
computation could resolve the question. It cited [EHR65], [Er81]
and [Er97c], and credited [EHMR84] with the four-color lower bound.

**References.**

- [Al26] Alweiss, R. (submitting contributor), *An upper bound for diagonal
  two-colour Ramsey numbers of triples*,
  [Hexagon 2612.02598v2](https://hexagonmath.org/2612.02598v2),
  19 December 2026, Theorem 1.1, p. 1. The source credits Codex with
  the argument and manuscript.
- [EHR65] Erdős, P., Hajnal, A. and Rado, R., Partition relations for
  cardinal numbers. Acta Math. Acad. Sci. Hungar. 16 (1965), no. 1--2,
  93--196, doi:10.1007/BF01886396; Section 16, printed pp. 139--140. Library
  home:
  [[../library/ramsey_theory/erdos_1965_partition_relations_cardinal_numbers/_index|erdos_1965_partition_relations_cardinal_numbers]].
- [EHMR84] Erdős, P., Hajnal, A., Máté, A. and Rado, R., Combinatorial set
  theory: partition relations for cardinals. Studies in Logic and the
  Foundations of Mathematics 106, North-Holland (1984), 347 pp. Not held;
  not consulted.
- [BHS25] Bradač, D., Hunter, Z. and Sudakov, B., Lower bounds for Ramsey
  numbers of bounded degree hypergraphs. J. Combin. Theory Ser. B 179
  (2026), 250--269, doi:10.1016/j.jctb.2026.04.002; arXiv:2502.20863 (v1 28
  February 2025; v3 15 August 2025). Library home:
  [[../library/ramsey_theory/bradac_2025_lower_bounds_ramsey_numbers_bounded_degree/_index|bradac_2025_lower_bounds_ramsey_numbers_bounded_degree]].
- [ErRa52] Erdős, P. and Rado, R., Combinatorial theorems on classifications
  of subsets of a given set. Proc. London Math. Soc. (3) 2 (1952), 417--439.
  The source [EHR65] cites for the upper bound 16.3; not held; context.
- [Er47] Erdős, P., Some remarks on the theory of graphs. Bull. Amer. Math.
  Soc. 53 (1947), 292--294. The source [EHR65] cites for 16.2 and, "without
  detailed proof", for the lower bound 16.4; not held; context.
- [Er81] Erdős, P., On the combinatorial problems which I would most like to
  see solved. Combinatorica 1 (1981), 25--42. erdosproblems.com source key; Part
  V, pp. 9--10 of the Rényi archive's re-typeset copy. Display (5)
  on p. 10 asks for a linear lower bound on the double logarithm,
  with a prize of 500 dollars for a proof or disproof. Library home:
  [[../library/set_systems/erdos_1981_combinatorial_problems_which_i_would_most/_index|erdos_1981_combinatorial_problems_which_i_would_most]].
- [Er97c] Erdős, P., Some of my favorite problems and results. The
  mathematics of Paul Erdős, I, Algorithms Combin. 13, Springer (1997),
  47--67; display (4.3) and its discussion, printed p. 63. Library home:
  [[../library/ramsey_theory/erdos_1997_some_my_favorite_problems_results/_index|erdos_1997_some_my_favorite_problems_results]];
  paged at [[../library/ramsey_theory/erdos_1997_some_my_favorite_problems_results/display_4_3|display_4_3]].

**Formalization.** The preprint gives no formal proof. In the
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/564.lean)
read on 17 September 2026, `erdos_564` asked for a positive constant
giving the lower bound for all sufficiently large $n$. Its proof was
`sorry`. The community database recorded a formal statement since
7 January 2026 and no formal proof as of 17 September 2026.

## Current assessment

**The upper bound for triples.**
[[../library/ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/theorem_1_1|Theorem 1.1 of Hexagon v2]]
covers every red-blue coloring of all triples. The proof partitions
pairs into classes and halves the size of the red clique sought at
each step. In the absence of a blue $n$-clique, the resulting estimates
force a red one when the host is large enough. For fixed $c>0$ the
proposed lower bound would require

$$
\log\log R_3(n)\ge cn\log 2+\log\log 2.
$$

The right side eventually exceeds $C(\log n)^3$. Thus the lower bound
fails even on the eventual reading. Conversely, an eventual bound would
extend to all $n\ge3$ by shrinking $c$ to cover the finitely many
omitted orders, since $R_3(n)\ge n>2$. The same upper bound disproves
[[problems/ramsey_theory/E0562/_index|Problem 562]] at uniformity three.

**Origin.** In [EHR65], §16, pp. 139–140, the
[[../library/ramsey_theory/erdos_1965_partition_relations_cardinal_numbers/conjecture_p140|conjecture after 16.4]]
asks for a positive linear top exponent. The upper bound in
[[../library/ramsey_theory/erdos_1965_partition_relations_cardinal_numbers/statement_16_3|16.3]]
specializes to $2^{2^{4n-10}}$. The lower bound in
[[../library/ramsey_theory/erdos_1965_partition_relations_cardinal_numbers/statement_16_4|16.4]]
is $2^{cn^2}$ for some $c>0$. The section omits the proofs. Erdős
asked for the corresponding lower bound on the double logarithm
in [Er81], (5). In [Er97c], (4.3), he gave the upper bound
$2^{2^n}$ also quoted by erdosproblems.com. The four-color bound
he attributed to Hajnal there concerns a different Ramsey number.

**Other regimes.** The
[[../library/ramsey_theory/bradac_2025_lower_bounds_ramsey_numbers_bounded_degree/remark_p1|bounds summarized by Bradač, Hunter and Sudakov]]
give a linear top exponent with four colors. The paper's
[[../library/ramsey_theory/bradac_2025_lower_bounds_ramsey_numbers_bounded_degree/theorem_1_2|Theorem 1.2]]
uses four colors and bounded degree. The
[[../library/ramsey_theory/bai_2026_new_tower_type_lower_bounds_hypergraph/_index|bounds of Bai, Du, Hu, Liu and Wang]]
concern $r_k(k+1,k+1)$ as the uniformity $k$ grows. None of these
results gives the proposed lower bound for two colors and triples.

**Research.** The lead
[[research/leads/two_colour_triples_stepping_up/_index|two-colour stepping-up for triples]]
records scoped obstructions proved by Plasma AI, author-recorded and not
independently reviewed. Every two-colour lift of a graph colouring to the
binary cube $\{0,1\}^M$ that reads only the two deltas of a triple, the bits
at $w$ further positions fixed by that delta pair, and the common prefix
above the upper delta has dimension $M\le n^2-2n$ when $w=0$, and
$M<(27w/4)n^4$ when $w\ge1$, if it avoids a monochromatic $n$-set. This includes
every merger of the four stepping-up colours. Squaring a two-colour system
by copying its colouring on blocks and on positions, with either natural
rule for the remaining triples, turns a monochromatic set of $n-1$ points
into one of $2n-4$. A separate argument excludes the rule that XORs the
seed colour, delta orientation and one outsider bit selected by the common
prefix: every such rule has a monochromatic set of at least $M^{1/3}/4+1$
words for $M\ge8$. The lead retains exact sufficient interfaces, their
failure within these families, and the conditional two-colour transfer from
a triple solution to Problem 562. These obstructions are not upper bounds
on the Ramsey number and do not cover every two-colour construction.

## Known Results

For suitable positive constants $a,C$ and all sufficiently large $n$,
the lower bound in [EHR65] and the upper bound of Hexagon v2 give

$$
2^{an^2}\le R_3(n)\le\exp(\exp(C(\log n)^3)).
$$

The [[../library/ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/draft_theorem_1_1|earlier Alweiss draft]]
states the weaker upper bound with exponent four. The cubic exponent
still leaves a gap above the lower bound of order $\log n$ on the
double logarithm.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/_index|alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples]]
- [[../library/ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/theorem_1_1|alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples / theorem_1_1]]
- [[../library/ramsey_theory/bai_2026_new_tower_type_lower_bounds_hypergraph/_index|bai_2026_new_tower_type_lower_bounds_hypergraph]]
- [[../library/ramsey_theory/bradac_2025_lower_bounds_ramsey_numbers_bounded_degree/_index|bradac_2025_lower_bounds_ramsey_numbers_bounded_degree]]
- [[../library/ramsey_theory/bradac_2025_lower_bounds_ramsey_numbers_bounded_degree/remark_p1|bradac_2025_lower_bounds_ramsey_numbers_bounded_degree / remark_p1]]
- [[../library/ramsey_theory/bradac_2025_lower_bounds_ramsey_numbers_bounded_degree/theorem_1_2|bradac_2025_lower_bounds_ramsey_numbers_bounded_degree / theorem_1_2]]
- [[../library/ramsey_theory/conlon_2008_hypergraph_ramsey_numbers/_index|conlon_2008_hypergraph_ramsey_numbers]]
- [[../library/ramsey_theory/conlon_2008_hypergraph_ramsey_numbers/theorem_1_1|conlon_2008_hypergraph_ramsey_numbers / theorem_1_1]]
- [[../library/ramsey_theory/conlon_2008_hypergraph_ramsey_numbers/theorem_2_4|conlon_2008_hypergraph_ramsey_numbers / theorem_2_4]]
- [[../library/ramsey_theory/conlon_2008_hypergraph_ramsey_numbers/theorem_6_2|conlon_2008_hypergraph_ramsey_numbers / theorem_6_2]]
- [[../library/ramsey_theory/erdos_1965_partition_relations_cardinal_numbers/_index|erdos_1965_partition_relations_cardinal_numbers]]
- [[../library/ramsey_theory/erdos_1965_partition_relations_cardinal_numbers/conjecture_p140|erdos_1965_partition_relations_cardinal_numbers / conjecture_p140]]
- [[../library/ramsey_theory/erdos_1965_partition_relations_cardinal_numbers/statement_16_3|erdos_1965_partition_relations_cardinal_numbers / statement_16_3]]
- [[../library/ramsey_theory/erdos_1965_partition_relations_cardinal_numbers/statement_16_4|erdos_1965_partition_relations_cardinal_numbers / statement_16_4]]
- [[../library/ramsey_theory/erdos_1997_some_my_favorite_problems_results/_index|erdos_1997_some_my_favorite_problems_results]]
- [[../library/ramsey_theory/erdos_1997_some_my_favorite_problems_results/display_4_3|erdos_1997_some_my_favorite_problems_results / display_4_3]]
- [[../library/set_systems/erdos_1981_combinatorial_problems_which_i_would_most/_index|erdos_1981_combinatorial_problems_which_i_would_most]]

<!-- END problem library links -->
