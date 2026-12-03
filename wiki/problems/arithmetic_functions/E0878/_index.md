---
name: problems/arithmetic_functions/E0878
title: Problem 878
desc: |
  Compares $f(n)$, the sum over the primes $p\mid n$ of the largest power of $p$
  not exceeding $n$, with $F(n)$, the largest sum of distinct pairwise coprime
  integers from $2$ to $n$ built from those primes.
tags:
- Number theory
status: open
claim: none
parts: [almost_all, max_asymptotic, equal_maxima, equality_count, h_asymptotic, h_upper_bound]
created: 2026-09-04T09:17:27Z
updated: 2026-11-25T12:04:16Z
---

# Problem 878

[[problems/arithmetic_functions/_index|..]]

[[problems/arithmetic_functions/E0878/claims/_index|claims/]]: The 4 claim pages of Problem 878, one per claimant's result; the problem's standing derives from them.

***

**Statement.** If $n=\prod_{1\leq i\leq t} p_i^{k_i}$ is the factorisation of
$n$ into distinct primes then let

$$
f(n)=\sum p_i^{\ell_i},
$$

where $\ell_i$ is chosen such that $n\in [p_i^{\ell_i},p_i^{\ell_i+1})$.
Furthermore, let

$$
F(n)=\max \sum_{i} a_i
$$

where the maximum is taken over all distinct $a_1,\ldots,a_k\leq n$ such that
$(a_i,a_j)=1$ for $i\neq j$ and all prime factors of each $a_i$ are prime
factors of $n$.

Is it true that, for almost all $n$,

$$
f(n)=o(n\log\log n)
$$

and

$$
F(n) \gg n\log\log n?
$$

Is it true that

$$
\max_{n\leq x}f(n)\sim \frac{x\log x}{\log\log x}?
$$

Is it true that (for all $x$, or perhaps just for all large $x$)

$$
\max_{n\leq x}f(n)=\max_{n\leq x}F(n)?
$$

Find an asymptotic formula for the number of $n<x$ such that $f(n)=F(n)$. Find
an asymptotic formula for

$$
H(x)=\sum_{n<x}\frac{f(n)}{n}.
$$

Is it true that

$$
H(x) \ll x\log\log\log\log x?
$$

**Formulation.** In $F(n)$ the $a_i$ are distinct, pairwise coprime integers
with $2\le a_i\le n$ whose prime factors all divide $n$, and their number is
not restricted. The erdosproblems.com wording does not exclude $a_i=1$, which
has no prime factors and is coprime to every integer. Allowing it would give
$F(n)\ge f(n)+1$ for every $n$, so $f(n)=F(n)$ would never hold, the two maxima
would never agree, and the count asked for in the fourth question would be
zero.
[[../library/arithmetic_functions/erdos_1984_two_unconventional_number_theoretic_functions_related/_index|Erdős's paper]]
excludes it: he notes that $f(n)=F(n)$ when $n$ is a prime power, and his
Theorem 1 gives integers $n_k$ with $\omega(n_k)=k$ and $F(n_k)=n_k$. His
definition sets no number of summands. Requiring exactly $\omega(n)$ summands,
each at least $2$, would make each $a_i$ a power of a single prime of $n$, so
$F=f$ and the first question would have answer no. Under this reading the two
maxima differ at $x=210$, as Kevin Barreto noted in the erdosproblems.com
comments and the erdosproblems.com remark records:
$\max_{n\le210}f(n)=f(210)=383$, while $F(210)\ge128+189+125=442$. This refutes
only the form of the third question for all $x$; it says nothing about all large
$x$, so it settles no part. Erdős's own question (6) asks first whether
$m(x)=M(x)$ for infinitely many $x$, where $m$ and $M$ are the two maxima, and
only suggests erdosproblems.com's two stronger forms.

**Status.** Open.

**Source.** [erdosproblems.com/878](https://www.erdosproblems.com/878), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #878,
https://www.erdosproblems.com/878.

**References.**

- [Er84e] Erdős, P., On two unconventional number theoretic functions and on
  some related problems. (1984), 113-121.

**Formalization.** The formal-conjectures file
`FormalConjectures/ErdosProblems/878.lean`, read on 2026-11-25, states the six
questions with $F$ as in the Formulation above, splitting the third into its
forms for all $x$ and for all large $x$. It links Kenta Kitamura's Lean
development claiming proofs of the first two questions, recorded on
[[problems/arithmetic_functions/E0878/claims/2026_09_13_kitamura|Kitamura 2026]],
and Ilia Pauzner's Lean disproof of the third for all large $x$, recorded on
[[problems/arithmetic_functions/E0878/claims/2026_10_16_pauzner|Pauzner 2026]].
Rivka Lipkovitz's Lean asymptotics for the fifth and fourth questions are
recorded on
[[problems/arithmetic_functions/E0878/claims/2026_11_19_lipkovitz_i|Lipkovitz 2026 on H(x)]]
and
[[problems/arithmetic_functions/E0878/claims/2026_11_19_lipkovitz_ii|Lipkovitz 2026 on the equality count]].

## Current assessment

Bloom's catalog labeled the problem OPEN, and the derived standing is open.
Three pending partial claims and one rejected claim report Lean proofs, none
built or audited by this corpus.
[[problems/arithmetic_functions/E0878/claims/2026_09_13_kitamura|Kitamura 2026]]
claims the answer yes to the first two questions.
[[problems/arithmetic_functions/E0878/claims/2026_10_16_pauzner|Pauzner 2026]]
claims the answer no to the third, that the two maxima differ for arbitrarily
large $x$.
[[problems/arithmetic_functions/E0878/claims/2026_11_19_lipkovitz_i|Lipkovitz 2026 on H(x)]]
claims an asymptotic formula for $H(x)$, an explicit sum over the primes up to
$(\log x)^2$, which would answer the fifth question.
[[problems/arithmetic_functions/E0878/claims/2026_11_19_lipkovitz_ii|Lipkovitz 2026 on the equality count]]
claims an asymptotic equivalent for the number of $n<x$ with $f(n)=F(n)$. Its
main term does not determine the order of growth, so it is recorded as
rejected, as not improving the best known bound, and is not counted as
answering the fourth question; its claim page says why, and says nothing
against its mathematics. No claim settles the fourth or the sixth question, so
the problem stays open.

Half of the first question already follows from a published bound. Theorem 7
of [Er84e] (p. 118, on its
[[../library/arithmetic_functions/erdos_1984_two_unconventional_number_theoretic_functions_related/theorem_7|library page]])
gives $H(x)=\sum_{n<x}f(n)/n\ll x\log\log\log x$, and the erdosproblems.com
commentary records Kevin Barreto's remark that this implies
$f(n)=o(n\log\log n)$ for almost all $n$. Indeed, fix $\varepsilon>0$. Each $n$
in $[\sqrt x,x)$ with $f(n)\ge\varepsilon n\log\log n$ contributes at least
$\varepsilon(\log\log x-\log2)$ to $H(x)$, so there are
$O(x\log\log\log x/(\varepsilon\log\log x))=o(x)$ such $n$, and there are
fewer than $\sqrt x$ integers $n<\sqrt x$. So for each $\varepsilon$ the $n$
with $f(n)\ge\varepsilon n\log\log n$ have density zero, and
$f(n)=o(n\log\log n)$ on a set of density one. The proof of Theorem 7 was read
for structure only and is not reviewed here.

The other half of the first question, $F(n)\gg n\log\log n$ for almost all
$n$, does not follow from [Er84e], whose Theorem 3 gives only $F(n)/n\to\infty$
on a set of density one, with no rate. That half and the second question, the
asymptotic for $\max_{n\le x}f(n)$ for all large $x$, rest on Kitamura's
pending claim. Theorem 4 of [Er84e] gives the upper limit $1$ for the ratio in
the second question, so what remains there is the lower limit. Barreto's example
at $x=210$ (Formulation) refutes the third question for all $x$ only; the form
for all large $x$ rests on Pauzner's pending claim. The questions on the number
of $n$ with $f(n)=F(n)$ and on $H(x)$ are not assessed here beyond the results
of [Er84e] on its library pages and the pending claims above. Search scope: the
erdosproblems.com page and its commentary, the [Er84e] library card and
Kitamura's posts; no wider literature search was made. The claims of Pauzner and
Lipkovitz were found in the formal-conjectures catalog and the Palomar registry,
and searches of arXiv and Hexagon on 2026-11-25 for the problem and the
claimants found no paper.

## Prime-support criterion

The author-recorded
[[research/coprime_prime_support_partition|prime-support partition argument]]
gives an exhaustive finite criterion for $F(n)=f(n)$. It also proves the
exact value $F(210)=442$, by checking all partitions of the four prime
divisors of $210$, and $f(210)=383$. This calculation does not check the
maximum of $f$ over all $n\le210$. Its finite criterion supplies no
asymptotic count of equality cases, and the argument has not received
independent review. The pending 2026 claims above retain their exact scope
and standing.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/arithmetic_functions/erdos_1984_two_unconventional_number_theoretic_functions_related/_index|erdos_1984_two_unconventional_number_theoretic_functions_related]]
- [[../library/arithmetic_functions/erdos_1984_two_unconventional_number_theoretic_functions_related/conjecture_p113|erdos_1984_two_unconventional_number_theoretic_functions_related / conjecture_p113]]
- [[../library/arithmetic_functions/erdos_1984_two_unconventional_number_theoretic_functions_related/conjecture_p114|erdos_1984_two_unconventional_number_theoretic_functions_related / conjecture_p114]]
- [[../library/arithmetic_functions/erdos_1984_two_unconventional_number_theoretic_functions_related/theorem_2|erdos_1984_two_unconventional_number_theoretic_functions_related / theorem_2]]
- [[../library/arithmetic_functions/erdos_1984_two_unconventional_number_theoretic_functions_related/theorem_3|erdos_1984_two_unconventional_number_theoretic_functions_related / theorem_3]]
- [[../library/arithmetic_functions/erdos_1984_two_unconventional_number_theoretic_functions_related/theorem_4|erdos_1984_two_unconventional_number_theoretic_functions_related / theorem_4]]
- [[../library/arithmetic_functions/erdos_1984_two_unconventional_number_theoretic_functions_related/theorem_6|erdos_1984_two_unconventional_number_theoretic_functions_related / theorem_6]]
- [[../library/arithmetic_functions/erdos_1984_two_unconventional_number_theoretic_functions_related/theorem_7|erdos_1984_two_unconventional_number_theoretic_functions_related / theorem_7]]
- [[../library/arithmetic_functions/erdos_1984_two_unconventional_number_theoretic_functions_related/theorem_8|erdos_1984_two_unconventional_number_theoretic_functions_related / theorem_8]]

<!-- END problem library links -->
