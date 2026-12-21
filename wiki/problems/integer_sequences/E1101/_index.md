---
name: problems/integer_sequences/E1101
title: Problem 1101
desc: |
  Asks whether a good sequence of pairwise coprime integers with convergent
  reciprocal sum can have $u_n<n^{O(1)}$, or at least $u_n\le e^{o(n)}$.
tags:
- Number theory
status: claimed
claim: answered
parts: [polynomial, subexponential]
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:37:39Z
---

# Problem 1101

[[problems/integer_sequences/_index|..]]

[[problems/integer_sequences/E1101/claims/_index|claims/]]: The 3 claim pages of Problem 1101, one per claimant's result. The
problem's standing derives from them.

***

**Statement.** If $u=\{u_1<u_2<\cdots\}$ is a sequence of integers such that
$(u_i,u_j)=1$ for all $i\neq j$ and $\sum \frac{1}{u_i}<\infty$ then let
$\{a_1<a_2<\cdots\}$ be the sequence of integers which are not divisible by any
of the $u_i$. For any $x$ define $t_x$ by

$$
u_1\cdots u_{t_x}\leq x< u_1\cdots u_{t_x}u_{t_x+1}.
$$

We call such a sequence $u_i$ good if, for all $\epsilon>0$, if $x$ is
sufficiently large then

$$
\max_{a_k<x} (a_{k+1}-a_k) < (1+\epsilon)t_x \prod_{i}\left(1-\frac{1}{u_i}\right)^{-1}.
$$

Is there a good sequence such that $u_n< n^{O(1)}$? Is there a good sequence
such that $u_n\leq e^{o(n)}$?

**Status.** Li and, independently, Umaru claim good sequences of
subexponential growth. Kruer and Kohlmeyer claim that every good sequence
eventually exceeds each fixed power of its index. Together these would give
the answers Erdős expected, no to the first question and yes to the second.

**Source.** [erdosproblems.com/1101](https://www.erdosproblems.com/1101),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1101,
https://www.erdosproblems.com/1101.

**References.**

- [Er81h] Erdős, P., Some problems and results on additive and multiplicative
  number theory. Analytic number theory (Philadelphia, Pa., 1980) (1981),
  171-182.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1101.lean).
Lean proofs are claimed for
[[problems/integer_sequences/E1101/claims/2026_12_04_umaru|subexponential existence]]
and
[[problems/integer_sequences/E1101/claims/2026_12_13_kruer_kohlmeyer|the polynomial obstruction]].

## Current assessment

[[problems/integer_sequences/E1101/claims/2026_04_27_li|Li]]
claims a good sequence of primes with $\log u_n=\sqrt n+O(n^{-1/2})$.
This growth is subexponential and exceeds every fixed power of $n$.
Umaru's claimed construction uses conditional expectations to keep long
blocks of excluded integers from occurring. In the other direction, Kruer
and Kohlmeyer claim to force such blocks if $u_n\le n^k$ infinitely often.

In the nondegenerate setting $u_i>1$, pairwise coprime, $\sum1/u_i<\infty$, put
$\delta=\prod_i(1-1/u_i)>0$, $Q_t=\prod_{i\le t}u_i$, and
$G(x)=\max_{a_k<x}(a_{k+1}-a_k)$ for the free integers. Goodness requires for
every $\epsilon>0$ the uniform eventual bound $G(x)<(1+\epsilon)t_x/\delta$, not
merely a most-$x$ assertion.

CRT gives $y\in[0,Q_t)$ with $y+i\equiv0\pmod{u_i}$,
$1\le i\le t$. It cannot be 0, since the first congruence would
give $u_1\mid1$. Thus $y+1,\ldots,y+t$ are all excluded.
There are infinitely many free integers: the first $s$ divisors give
density $\prod_{i\le s}(1-1/u_i)$ by CRT, and the tail removes
a proportion at most $\sum_{i>s}1/u_i$, tending to zero.
Since 1 is free, the nearest free integers on either side satisfy
$a\le y<Q_t$, $b\ge y+t+1$. They are consecutive, so
$$
 G(Q_t)\ge t+1,\qquad t_{Q_t}=t.
$$
Its leading constant 1 is below $\delta^{-1}$. This neither
disproves polynomial goodness nor certifies any construction.

Kruer and Kohlmeyer's
[[../library/integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/superpolynomial|block argument]]
uses Fourier estimates to place the start of a longer block before a
prefix product, with length at least $(1+\epsilon)t/\delta$ for some
fixed $\epsilon>0$ and arbitrarily large $t$. This would contradict
goodness.

The assessment covers Li's manuscript as described in the
[[../library/integer_sequences/li_2026_subexponential_good_sequence/_index|library]],
the two new Lean statements and their public records through 20 December
2026. The new proofs have not been independently checked or replayed here.

Source interfaces:
[[../library/additive_bases/erdos_1981_problems_results_additive_multiplicative_number_theory/display_3_5|Displays
(3.3')-(3.5), question and proof pointer]].

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_bases/erdos_1981_problems_results_additive_multiplicative_number_theory/_index|erdos_1981_problems_results_additive_multiplicative_number_theory]]
- [[../library/additive_bases/erdos_1981_problems_results_additive_multiplicative_number_theory/display_3_5|erdos_1981_problems_results_additive_multiplicative_number_theory / display_3_5]]
- [[../library/integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/_index|kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth]]
- [[../library/integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/superpolynomial|kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth / superpolynomial]]
- [[../library/integer_sequences/li_2026_subexponential_good_sequence/_index|li_2026_subexponential_good_sequence]]
- [[../library/integer_sequences/li_2026_subexponential_good_sequence/lemma_1|li_2026_subexponential_good_sequence / lemma_1]]
- [[../library/integer_sequences/li_2026_subexponential_good_sequence/theorem_1|li_2026_subexponential_good_sequence / theorem_1]]
- [[../library/integer_sequences/umaru_2026_elementary_proof_erdos_problem_1101_part_2/_index|umaru_2026_elementary_proof_erdos_problem_1101_part_2]]
- [[../library/integer_sequences/umaru_2026_elementary_proof_erdos_problem_1101_part_2/erdos_1101_parts_ii|umaru_2026_elementary_proof_erdos_problem_1101_part_2 / erdos_1101_parts_ii]]

<!-- END problem library links -->
