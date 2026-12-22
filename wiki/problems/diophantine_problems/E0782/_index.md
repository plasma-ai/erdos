---
name: problems/diophantine_problems/E0782
title: Problem 782
desc: |
  Increasing quasi-progressions of squares have bounded length for each
  fixed gap diameter. Hilbert cubes of squares have bounded size.
tags:
- Number theory
parts:
- i
- ii
status: solved
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T03:14:29Z
---

# Problem 782

[[problems/diophantine_problems/_index|..]]

[[problems/diophantine_problems/E0782/claims/_index|claims/]]: The 5 claim pages of Problem 782, one per claimant's result. The problem's
standing derives from them.

[[problems/diophantine_problems/E0782/evidence/_index|evidence/]]: Evidence for Problem 782. The deduction concerns part (i) in the modified
question, with a positive integer step.

***

**Statement.** Do the squares contain arbitrarily long quasi-progressions? That
is, does there exist some constant $C>0$ such that, for any $k$, the squares
contain a sequence $x_1,\ldots,x_k$ where, for some $d$ and all $1\leq i<k$,

$$
x_i+d\leq x_{i+1}\leq x_i+d+C.
$$

Do the squares contain arbitrarily large cubes

$$
a+\left\{ \sum_i \epsilon_ib_i : \epsilon_i\in \{0,1\}\right\}?
$$

**Statement (modified).** Do the squares contain arbitrarily long
quasi-progressions? That is, does there exist some constant $C>0$ such that, for
any $k$, the squares contain a sequence $x_1,\ldots,x_k$ where, for some
$d\geq1$ and all $1\leq i<k$,

$$
x_i+d\leq x_{i+1}\leq x_i+d+C.
$$

Do the squares contain arbitrarily large cubes

$$
a+\left\{ \sum_i \epsilon_ib_i : \epsilon_i\in \{0,1\}\right\}?
$$

**Notes.** The erdosproblems.com wording does not bound $d$, and with $d\le0$
its condition admits constant sequences: a square repeated $k$ times satisfies
$x_i+d\le x_{i+1}\le x_i+d+C$ whenever $-C\le d\le0$, so the first question
would have the trivial answer yes (an observation of this page). The change
replaces "for some $d$" by "for some $d\geq1$"; nothing else changes. The
evidence is the setting of the source: Brown, Erdős and Freedman [BEF90, p. 2]
define quasi-progressions for increasing sequences $x_1<\cdots<x_k$
([[../library/additive_combinatorics/brown_1990_quasi_progressions_descending_waves/definition_p2|their definitions]]).
For integer squares, requiring $d\ge1$ is equivalent to strict increase
with the largest and smallest gaps differing by at most $C$. In one
direction take $d$ to be the smallest actual gap, a positive integer
for $k\ge2$. In the other, all gaps lie in $[d,d+C]$ and are positive.
There is no gap condition for $k=1$. The
formal-conjectures statement of the first question also takes $d\ge1$. The cube
question is unchanged.

**Status.** Both questions in the modified Statement have negative answers.
Kenta Kitamura proved that each fixed gap diameter bounds the length
of a square quasi-progression. Max Guillabert proved that cubes of
squares have bounded dimension even with repeated nonzero generators.
Peilin Liu had already claimed the cube bound in a note on both questions.

**Source.** [erdosproblems.com/782](https://www.erdosproblems.com/782), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #782,
https://www.erdosproblems.com/782.

**References.**

- [BEF90] Brown, T. C. and Erdős, P. and Freedman, A. R., Quasi-progressions and
  descending waves. J. Combin. Theory Ser. A (1990), 81-95.
- [CiGr07] Cilleruelo, Javier and Granville, Andrew, Lattice points on circles,
  squares in arithmetic progressions and sumsets of squares. (2007), 241-262.
- [So07] Solymosi, József, Elementary additive combinatorics. (2007), 29-38.

**Formalization.** Both questions are stated in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/782.lean).
Kitamura's Lean theorem negates part (i).
[[../library/number_theory/liu_2026_number_theory_notes/erdos_782_lean|Liu's Lean theorems]]
negate both. Guillabert's files include both negations, but his claim
covers only part (ii).

## Current assessment

The positive lower gap in part (i) excludes constant sequences.
[[problems/diophantine_problems/E0782/claims/2026_11_18_kitamura|Kitamura]]
subtracts the smallest gap $D$ times the index from each square. In a
final block of $N+1$ terms, where $N$ depends only on $C$,
[[../library/discrete_geometry/gerver_1979_certain_sequences_lattice_points/theorem_1|Gerver and Ramsey's theorem]]
gives six collinear points of the resulting lattice walk. The six squares
have the form $X+qh_j$ with $q>0$ rational and integer offsets
$0=h_1<\cdots<h_6\le N$. Only finitely many offset tuples occur.
The product of the six squares makes $X/q$ the first coordinate of a
rational point on a
[[../library/distance_problems/solymosi_2010_question_erdos_ulam/genus_p7|genus-two curve]]
$y^2=\prod_{j=1}^6(t+h_j)$.
[[../library/distance_problems/solymosi_2010_question_erdos_ulam/theorem_faltings|Faltings's theorem]]
bounds $X/q$ over this finite family. If $m$ terms precede the block,
then $mD\le X$ and $q\le D+C$, so $m\le(1+C)X/q$. This bounds the length.

For part (ii),
[[problems/diophantine_problems/E0782/claims/2026_12_13_guillabert|Guillabert]]
uses a bound $B$ on $\min(|X|,|Y|)$ for finite integer sets whose sumset
consists of squares. His
[[../library/diophantine_problems/guillabert_2026_erdos_problem_782_ii/not_erdos_782_ii|Lean proof]]
splits $2B$ nonzero generators into two groups of $B$. Each group gives
at least $B+1$ distinct subset sums, since each new generator extends
one end of the range. Adding the base to one set gives a contradiction.
Zero generators can be deleted without changing the vertex set.

## Known Results

[[problems/diophantine_problems/E0782/claims/2026_12_10_berg|Chea Luke Berg]]
also claims the length bound by collinearity and Faltings's theorem.
[[problems/diophantine_problems/E0782/claims/2026_12_12_liu|Liu]]
claims both answers from a bound on the number of starts of five square
translates with prescribed offsets. He obtains the bound from uniformity
for genus-two curves, using OpenAI's unrefereed strong Bombieri–Lang
result. His Lean argument instead claims that whenever $X+Y$ consists
of squares, one of the two integer sets has bounded size.
Both his Lean argument and Guillabert's use OpenAI's Vojta work.

[[problems/diophantine_problems/E0782/claims/2006_08_03_cilleruelo_granville|Cilleruelo and Granville]]
give a conditional answer via Bombieri–Lang.
[Prizmic](https://doi.org/10.5281/zenodo.24979505) claims in Corollary 9,
p. 3, that this hypothesis gives dimension at most $\max\{N/4+1,2\}$ for
a genus-two uniform bound $N$, even with repeated generators.

Two Zenodo abstracts by Yi Yu, read on 2026-12-20, claim narrower bounds.
With terms at most $X$ the
[first](https://doi.org/10.5281/zenodo.24733871) gives $O(C+\log X)$
gaps. The [second](https://doi.org/10.5281/zenodo.24803125) gives fewer
than $\max\{30,W(4,4)\}$ gaps if $C\le5$, or if $C=6$ and
$d\not\equiv7,19\pmod{32}$, with $W(4,4)$ the four-color van der Waerden
number for progressions of length four.

## Route analysis

The [[research/diophantine_representation_interfaces/square_cubes|Uniform curve
bounds and cubes of squares]] account records the following scope. A uniform
bound $B$ for rational points on the indicated genus-two curves would bound
proper cube dimension and force general cube dimension at most $B+2$. The
argument assumes that uniform bound. Liu claims to supply it in his
written proof.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_combinatorics/brown_1990_quasi_progressions_descending_waves/_index|brown_1990_quasi_progressions_descending_waves]]
- [[../library/additive_combinatorics/brown_1990_quasi_progressions_descending_waves/definition_p2|brown_1990_quasi_progressions_descending_waves / definition_p2]]
- [[../library/additive_combinatorics/brown_1990_quasi_progressions_descending_waves/question_p12|brown_1990_quasi_progressions_descending_waves / question_p12]]
- [[../library/additive_combinatorics/brown_1990_quasi_progressions_descending_waves/theorem_1|brown_1990_quasi_progressions_descending_waves / theorem_1]]
- [[../library/diophantine_problems/berg_2026_fixed_diameter_quasi_progressions_integer_squares/_index|berg_2026_fixed_diameter_quasi_progressions_integer_squares]]
- [[../library/diophantine_problems/berg_2026_fixed_diameter_quasi_progressions_integer_squares/theorem_1_2|berg_2026_fixed_diameter_quasi_progressions_integer_squares / theorem_1_2]]
- [[../library/diophantine_problems/cilleruelo_2007_lattice_points_circles_squares_arithmetic_progressions/_index|cilleruelo_2007_lattice_points_circles_squares_arithmetic_progressions]]
- [[../library/diophantine_problems/cilleruelo_2007_lattice_points_circles_squares_arithmetic_progressions/conjecture_6|cilleruelo_2007_lattice_points_circles_squares_arithmetic_progressions / conjecture_6]]
- [[../library/diophantine_problems/guillabert_2026_erdos_problem_782_ii/_index|guillabert_2026_erdos_problem_782_ii]]
- [[../library/diophantine_problems/guillabert_2026_erdos_problem_782_ii/not_erdos_782_ii|guillabert_2026_erdos_problem_782_ii / not_erdos_782_ii]]
- [[../library/discrete_geometry/gerver_1979_certain_sequences_lattice_points/theorem_1|gerver_1979_certain_sequences_lattice_points / theorem_1]]
- [[../library/distance_problems/solymosi_2010_question_erdos_ulam/_index|solymosi_2010_question_erdos_ulam]]
- [[../library/distance_problems/solymosi_2010_question_erdos_ulam/genus_p7|solymosi_2010_question_erdos_ulam / genus_p7]]
- [[../library/distance_problems/solymosi_2010_question_erdos_ulam/theorem_faltings|solymosi_2010_question_erdos_ulam / theorem_faltings]]
- [[../library/number_theory/liu_2026_number_theory_notes/_index|liu_2026_number_theory_notes]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_782|liu_2026_number_theory_notes / erdos_782]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_782_lean|liu_2026_number_theory_notes / erdos_782_lean]]

<!-- END problem library links -->
