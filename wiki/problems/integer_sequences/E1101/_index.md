---
name: problems/integer_sequences/E1101
title: Problem 1101
desc: |
  Every good sequence eventually exceeds each fixed power of its index,
  yet some good sequence has $\log u_n=o(n)$.
tags:
- Number theory
status: solved
claim: answered
parts: [polynomial, subexponential]
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T03:39:02Z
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

**Convention.** The $u_i$ and the $a_k$ are positive integers. A modulus
of $1$ would leave no $a_1$, and the set of all signed integers surviving
the sieve would have no least element.

**Status.** No to the first question and yes to the second, as Erdős
expected. Kruer and Kohlmeyer (JenW1N) proved that for each fixed
$k\in\mathbb N$ every good sequence satisfies $u_n>n^k$ for all large
$n$. Umaru proved that a good sequence can have $\log u_n=o(n)$.
Li's earlier manuscript claims a more precise growth rate.

**Source.** [erdosproblems.com/1101](https://www.erdosproblems.com/1101),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1101,
https://www.erdosproblems.com/1101.

**References.**

- [Er81h] Erdős, P., Some problems and results on additive and multiplicative
  number theory. Analytic number theory (Philadelphia, Pa., 1980) (1981),
  171-182.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1101.lean).
The Lean proofs establish
[[problems/integer_sequences/E1101/claims/2026_12_13_kruer_kohlmeyer|Kruer and Kohlmeyer's growth theorem]]
and
[[problems/integer_sequences/E1101/claims/2026_12_04_umaru|Umaru's existence theorem]].

## Current assessment

Erdős's
[[../library/additive_bases/erdos_1981_problems_results_additive_multiplicative_number_theory/display_3_5|construction for (3.5)]]
uses rapidly growing primes. To see what limits slower growth, put
$\delta=\prod_i(1-1/u_i)>0$, $Q_t=\prod_{i\le t}u_i$ and
$G(x)=\max_{a_k<x}(a_{k+1}-a_k)$. Goodness requires
$G(x)<(1+\epsilon)t_x/\delta$ for every $\epsilon>0$ and all sufficiently
large $x$. Even a gap ending beyond $x$ counts if it starts below $x$.

The Chinese remainder theorem gives $y\in[0,Q_t)$ with $y+i\equiv0\pmod{u_i}$,
$1\le i\le t$. It cannot be 0, since the first congruence would
give $u_1\mid1$. Thus $y+1,\ldots,y+t$ are all excluded.
Infinitely many positive integers survive. The first $s$ moduli leave
density $\prod_{i\le s}(1-1/u_i)\ge\delta$ by periodicity, and the tail
removes a proportion at most $\sum_{i>s}1/u_i$, tending to zero.
Since $1$ survives, the consecutive survivors on either side satisfy
$a_k\le y<Q_t$ and $a_{k+1}\ge y+t+1$. Thus
$$
 G(Q_t)\ge t+1,\qquad t_{Q_t}=t.
$$
The leading constant $1$ falls short of $\delta^{-1}$.

[[../library/integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/superpolynomial|Kruer and Kohlmeyer]]
use Fourier estimates and a lattice argument to force longer blocks.
If a good sequence satisfies $u_n\le n^k$ infinitely often for some
fixed $k$, they obtain a block of excluded integers
$b+1,\ldots,b+h$ with $1\le b<Q_t$ and $h\ge(1+\epsilon)t/\delta$ for
some fixed $\epsilon>0$ and arbitrarily large $t$. The gap spanning this
block gives $G(Q_t)\ge h+1$, contradicting goodness.

For the second question,
[[problems/integer_sequences/E1101/claims/2026_04_27_li|Li]] claims in
[[../library/integer_sequences/li_2026_subexponential_good_sequence/theorem_1|Theorem 1 of his April 2026 manuscript]]
that random choices of primes give a good sequence with
$\log u_n=\sqrt n+O(n^{-1/2})$.
[[../library/integer_sequences/umaru_2026_elementary_proof_erdos_problem_1101_part_2/erdos_1101_parts_ii|Umaru's construction]]
chooses primes in successive intervals between powers of $16$. A
generating function bounds the probability of long excluded blocks.
Conditional expectations give a single choice meeting the eventual gap
bound for every $\epsilon>0$, with $\log u_n=o(n)$.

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
