---
name: problems/arithmetic_functions/E0415
title: Problem 415
desc: |
  The threshold for all strict totient patterns satisfies
  $F(n)=o(\log\log\log n)$. At $826$ a decreasing block of length four
  occurs but an increasing one does not. Tied pairs have density zero.
tags:
- Number theory
status: claimed
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T15:17:39Z
---

# Problem 415

[[problems/arithmetic_functions/_index|..]]

[[problems/arithmetic_functions/E0415/claims/_index|claims/]]: The 2 claim pages of Problem 415, one per claimant's result; the problem's standing derives from them.

***

**Statement.** For any $n$ let $F(n)$ be the largest $k$ such that any of the
$k!$ possible ordering patterns appears in some sequence of
$\phi(m+1),\ldots,\phi(m+k)$ with $m+k\leq n$. Is it true that

$$
F(n)=(c+o(1))\log\log\log n
$$

for some constant $c$? Is the first pattern which fails to appear always

$$
\phi(m+1)>\phi(m+2)>\cdots >\phi(m+k)?
$$

Is it true that the 'natural' ordering which mimics what happens to
$\phi(1),\ldots,\phi(k)$ is the most likely to appear?

**Formulation.** Take $c>0$ in the first question. This follows the
reading at erdosproblems.com and the proposed positive lower and upper
bounds of order $\log\log\log n$ on p. 82 of [ErGr80]. If $c=0$ is
allowed, the displayed formula holds because $F(n)=o(\log\log\log n)$.

The count $k!$ in the first two questions calls for strict orderings
of distinct values. As Desmond Weisenberg observed, the natural order
in the last question has a tie since $\phi(1)=\phi(2)=1$. Erdős and
Graham discuss the densities of permutations on p. 82 of [ErGr80]
without saying whether to preserve ties in the natural order or break
them to obtain a permutation. Read "most likely" as having the largest
asymptotic density among patterns of the same length.

**Status.** Pollack, Pomerance and Treviño's bound for decreasing
blocks rules out every $c>0$ in the first question.
[[problems/arithmetic_functions/E0415/claims/2026_04_19_chojecki|Przemek Chojecki]]
gives the sharp asymptotic for all strict patterns and a counterexample
at $826$ to the decreasing pattern failing first. His comparison at
length two, using Erdős's work on consecutive totients, answers the
third question negatively for weak orders. The permutation reading
remains unresolved.

**Source.** [erdosproblems.com/415](https://www.erdosproblems.com/415), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #415,
https://www.erdosproblems.com/415.

**References.**

- [Er36b] Erdős, P., On a problem of Chowla and some related problems. Proc.
  Cambridge Philos. Soc. (1936), 530-540.
- [ErGr80] Erdős, P. and Graham, R., Old and new problems and results in
  combinatorial number theory. Monographies de L'Enseignement Mathematique
  (1980).
- [PPT13] Pollack, Paul and Pomerance, Carl and Treviño, Enrique, Sets of
  monotonicity for Euler's totient function. Ramanujan J. (2013), 379-398.

**Formalization.** Midhat Nashar proves the first two answers and the
weak-order comparison in
[`Erdos415.erdos_415_complete`](https://github.com/midhatn/jsp-000342-erdos415-lean/blob/97ec99b1de98660944c625dbc999b3eb895364a8/Erdos415.lean#L81-L119).
The
[[../library/arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/erdos_415_complete|combined Lean theorem]]
also gives the second term for $F(n)$ and the longest decreasing run.

## Current assessment

**Growth.** Write $L_j$ for the $j$-fold iterated natural logarithm
of $n$ and $D(n)$ for the length of the longest strictly decreasing
block ending by $n$. The decreasing pattern of length $F(n)$ must occur,
so $F(n)\le D(n)$. The
[[problems/arithmetic_functions/E0415/claims/2012_09_19_pollack_pomerance_trevino|Pollack–Pomerance–Treviño estimate]]
gives $D(n)\sim L_3/L_6$. Hence $F(n)/L_3\to0$.

Chojecki adapts their construction to prescribe the ranks in any order.
For $H\in\{F,D\}$, as $n\to\infty$,

$$
H(n)=\frac{L_3}{L_6}
+(\alpha-\gamma+o(1))\frac{L_3}{L_6^2},
$$

where $\gamma$ is Euler's constant and
$e^\alpha=\prod_{p\text{ prime}}(1-1/p)^{-1/p}$. Every fixed strict
pattern occurs infinitely often.

**First missing pattern.** A shorter pattern extends to a longer one
by appending higher ranks. Taking the prefix of a realizing block then
recovers the shorter pattern. Thus the first length missing any pattern
is $F(n)+1$. At $n=826$ all six strict patterns of length three occur.
A strictly decreasing block of length four occurs, but no strictly
increasing block of that length does. Thus $F(826)=3$ and the decreasing
pattern is present at the first incomplete length.

**Most frequent pattern.** At length two the natural weak order is
equality. Among adjacent totients the tie has density zero, while
increase and decrease each have density $1/2$. Either strict order
therefore occurs more frequently. Density zero alone says nothing
about whether infinitely many ties occur.

Breaking ties leaves both densities at $1/2$, since it changes only
a set of density zero. Both permutations then tie for first place.
Neither choice of the natural permutation gives a counterexample at
length two.

## Known Results

The bound $F(n)\asymp\log\log\log n$ attributed in [ErGr80] to [Er36b]
does not appear there. Erdős's
[[../library/arithmetic_functions/erdos_1936_problem_chowla_related_problems/theorem_p534|consequence on p. 534]]
states the density $1/2$ for $\phi(m)<\phi(m+1)$. Nashar proves both
strict densities and the zero density of ties in Lean.

[[../library/primes/pollack_et_al_2013_sets_monotonicity_euler_totient_function/_index|Theorem 1.5]]
of [PPT13] gives the estimate for nonincreasing and nondecreasing blocks.
Remark 8.1 observes that the construction gives strictly monotone
blocks, so the estimate applies to $D(n)$. This rules out the proposed
lower bound for $F(n)$. The
[[research/erdos_49/connections|collision bounds for Problem 49]]
control distinctness alone and do not prescribe the order of the values.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/arithmetic_functions/erdos_1936_problem_chowla_related_problems/_index|erdos_1936_problem_chowla_related_problems]]
- [[../library/arithmetic_functions/erdos_1936_problem_chowla_related_problems/theorem_p530|erdos_1936_problem_chowla_related_problems / theorem_p530]]
- [[../library/arithmetic_functions/erdos_1936_problem_chowla_related_problems/theorem_p534|erdos_1936_problem_chowla_related_problems / theorem_p534]]
- [[../library/arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/_index|nashar_2026_erdos_problem_415_complete_lean_4_formalization]]
- [[../library/arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/erdos_415_complete|nashar_2026_erdos_problem_415_complete_lean_4_formalization / erdos_415_complete]]
- [[../library/primes/pollack_et_al_2013_sets_monotonicity_euler_totient_function/_index|pollack_et_al_2013_sets_monotonicity_euler_totient_function]]

<!-- END problem library links -->
