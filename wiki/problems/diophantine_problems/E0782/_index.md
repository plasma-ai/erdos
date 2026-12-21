---
name: problems/diophantine_problems/E0782
title: Problem 782
desc: |
  Asks whether the squares contain arbitrarily long quasi-progressions, with all
  gaps between $d$ and $d+C$ for a fixed $C$, and arbitrarily large cubes
  $a+\{\sum_i\epsilon_ib_i:\epsilon_i\in\{0,1\}\}$.
tags:
- Number theory
parts:
- i
- ii
status: claimed
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:40:53Z
---

# Problem 782

[[problems/diophantine_problems/_index|..]]

[[problems/diophantine_problems/E0782/claims/_index|claims/]]: The 5 claim pages of Problem 782, one per claimant's result. The problem's
standing derives from them.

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
Requiring $d\geq1$ makes the sequence increase, and for squares it gives the
same answer as Brown, Erdős and Freedman's increasing sequences: an increasing
sequence of squares with $d\le0$ has every gap at most $C$, which only finitely
many squares allow, so such sequences have bounded length. The
formal-conjectures statement of the first question also takes $d\ge1$. The cube
question is unchanged.

**Status.** Kenta Kitamura claims that square quasi-progressions have
bounded length for each fixed gap diameter. Chea Luke Berg and Peilin Liu
also claim this bound. Liu and Max Guillabert claim that cubes of squares
have bounded dimension even with repeated nonzero generators. These would
give two negative answers to the modified Statement.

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
uses Gerver and Ramsey's theorem on collinear points in lattice walks and
Faltings's theorem.
[[problems/diophantine_problems/E0782/claims/2026_12_10_berg|Berg]]
also uses collinearity and Faltings's theorem. Both claim a bound depending
on $C$ alone.

[[problems/diophantine_problems/E0782/claims/2026_12_12_liu|Liu]]
claims both answers from a bound on the number of starts of five square
translates with prescribed offsets. He obtains the bound from uniformity
for genus-two curves, using OpenAI's unrefereed strong Bombieri–Lang
result. His Lean argument instead claims that whenever $X+Y$ consists
of squares, one of the two integer sets has bounded size.
[[problems/diophantine_problems/E0782/claims/2026_12_13_guillabert|Guillabert]]
claims the same obstruction and applies it to part (ii) by splitting
the generators in two. Both developments use OpenAI's Vojta work.

The December preprints, Lean statements and Palomar records cited here
were read on 2026-12-20. The arguments have not been independently
verified here.

## Known Results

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
- [[../library/number_theory/liu_2026_number_theory_notes/_index|liu_2026_number_theory_notes]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_782|liu_2026_number_theory_notes / erdos_782]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_782_lean|liu_2026_number_theory_notes / erdos_782_lean]]

<!-- END problem library links -->
