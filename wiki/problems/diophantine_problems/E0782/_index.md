---
name: problems/diophantine_problems/E0782
title: Problem 782
desc: |
  Asks whether the squares contain arbitrarily long quasi-progressions, with all
  gaps between $d$ and $d+C$ for a fixed $C$, and arbitrarily large cubes
  $a+\{\sum_i\epsilon_ib_i:\epsilon_i\in\{0,1\}\}$.
tags:
- Number theory
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-11-25T11:43:50Z
---

# Problem 782

[[problems/diophantine_problems/_index|..]]

[[problems/diophantine_problems/E0782/claims/_index|claims/]]: The 2 claim pages of Problem 782, one per claimant's result; the problem's standing derives from them.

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

**Status.** Open. Bloom's catalog labeled the problem OPEN. By the conditional
result of
[[problems/diophantine_problems/E0782/claims/2006_08_03_cilleruelo_granville|Cilleruelo and Granville]],
both questions have a negative answer under the Bombieri-Lang conjecture. Kenta
Kitamura's pending partial claim, a Lean development built on Gerver and
Ramsey's theorem on collinear points in lattice walks and on Faltings's theorem,
claims an unconditional negative answer to the first question
([[problems/diophantine_problems/E0782/claims/2026_11_18_kitamura|claim
page]]); the second question, on cubes, has no unconditional answer.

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
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/782.lean);
the Lean development on
[[problems/diophantine_problems/E0782/claims/2026_11_18_kitamura|Kitamura's
claim page]] claims a proof of the negation of the first.

## Current assessment

Current standing is as stated above; the route analysis records a scoped
mathematical comparison.

## Route analysis

The [[research/diophantine_representation_interfaces/square_cubes|Uniform curve
bounds and cubes of squares]] account records the following scope. A uniform
bound $B$ for rational points on the indicated genus-two curves would bound
proper cube dimension and force general cube dimension at most $B+2$. The
argument is conditional on that unproved uniform bound.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_combinatorics/brown_1990_quasi_progressions_descending_waves/_index|brown_1990_quasi_progressions_descending_waves]]
- [[../library/additive_combinatorics/brown_1990_quasi_progressions_descending_waves/definition_p2|brown_1990_quasi_progressions_descending_waves / definition_p2]]
- [[../library/additive_combinatorics/brown_1990_quasi_progressions_descending_waves/question_p12|brown_1990_quasi_progressions_descending_waves / question_p12]]
- [[../library/additive_combinatorics/brown_1990_quasi_progressions_descending_waves/theorem_1|brown_1990_quasi_progressions_descending_waves / theorem_1]]
- [[../library/diophantine_problems/cilleruelo_2007_lattice_points_circles_squares_arithmetic_progressions/_index|cilleruelo_2007_lattice_points_circles_squares_arithmetic_progressions]]
- [[../library/diophantine_problems/cilleruelo_2007_lattice_points_circles_squares_arithmetic_progressions/conjecture_6|cilleruelo_2007_lattice_points_circles_squares_arithmetic_progressions / conjecture_6]]

<!-- END problem library links -->
