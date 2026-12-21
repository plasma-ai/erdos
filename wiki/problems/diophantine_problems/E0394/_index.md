---
name: problems/diophantine_problems/E0394
title: Problem 394
desc: |
  With $t_k(n)$ the least $m$ such that $n\mid m(m+1)\cdots(m+k-1)$, asks
  whether $\sum_{n\le x}t_2(n)\ll x^2/(\log x)^c$ for some $c>0$, and whether
  $\sum_{n\le x}t_{k+1}(n)=o\bigl(\sum_{n\le x}t_k(n)\bigr)$ for $k\ge2$.
tags:
- Number theory
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:40:53Z
---

# Problem 394

[[problems/diophantine_problems/_index|..]]

[[problems/diophantine_problems/E0394/claims/_index|claims/]]: The 2 claim pages of Problem 394. The problem's standing derives from them.

***

**Statement.** Let $t_k(n)$ denote the least $m$ such that

$$
n\mid m(m+1)(m+2)\cdots (m+k-1).
$$

Is it true that

$$
\sum_{n\leq x}t_2(n)\ll \frac{x^2}{(\log x)^c}
$$

for some $c>0$?

Is it true that, for $k\geq 2$,

$$
\sum_{n\leq x}t_{k+1}(n) =o\left(\sum_{n\leq x}t_k(n)\right)?
$$

**Status.** Claimed.
[[problems/diophantine_problems/E0394/claims/2026_07_15_snyder|Colin Snyder]]
and
[[problems/diophantine_problems/E0394/claims/2026_12_12_koch|Bennet Luis Koch]]
each claim both answers are yes. Snyder gives $c=1/2048$ and Koch claims
the optimal exponent is $1/2$.

**Source.** [erdosproblems.com/394](https://www.erdosproblems.com/394), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #394,
https://www.erdosproblems.com/394.

**References.**

- [ErGr80] Erdős, P. and Graham, R., Old and new problems and results in
  combinatorial number theory. Monographies de L'Enseignement Mathematique
  (1980).
- [ErHa78] Erdős, P. and Hall, R. R., On some unconventional problems on the
  divisors of integers. J. Austral. Math. Soc. Ser. A (1978), 479-485.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/394.lean),
whose two parts are marked `research solved` with `formal_proof` attributes
pointing at a hosted copy of the Lean development of Snyder's claim (edits of
2026-08-07, 2026-08-24 and 2026-09-11); the claim page records the development.
The statement file supplies no local verification, and nothing was built or
audited here. The
[formal-conjectures file](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/394.lean)
read on 2026-12-20 also links
[Mira Leung's Lean disproof](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-10-000005&version=1)
of the stronger variant `hall_conjecture`. It claims failure of the little-o
bound at $c=2/3<\log 2$, which leaves the question about some $c>0$ open
on that argument alone.

## Current assessment

The standing judges the erdosproblems.com formulation of 2026-09-04 above: two
questions about the averages of $t_k(n)$, the least positive $m$ with
$n\mid m(m+1)\cdots(m+k-1)$. Erdős and Graham [ErGr80] record Erdős's conjecture
that the sum of $t_2$ is $o(x^2)$, which Erdős and Hall [ErHa78] proved in the
form $\sum_{n\le x}t_2(n)\ll x^2\log\log\log x/\log\log x$; Erdős and Hall also
conjectured that the sum is $\ll x^2/(\log x)^c$ for some fixed $c>0$, adding
that any fixed $c<\log2$ is likely to do (p. 481), and since $t_2(p)=p-1$ for a
prime $p$ the sum is trivially $\gg x^2/\log x$. They further note
$t_{n-1}(n!)=2$ and $t_{n-2}(n!)\ll n$, sharp for $n=2^r$, and ask about
$t_{n-3}(n!)$ and whether $t_k(n!)<t_{k-1}(n!)-1$ for all $1\le k<n$ holds for
infinitely many $n$, as it does for $n=10$ by their work with Selfridge. The
erdosproblems.com curator moved the problem from solved to open on 2025-10-28
after locating the Erdős–Hall reference, by the discussion thread.

Snyder's claim of 2026-07-15 gives $c=1/2048$ and the little-o relation for
every fixed $k\ge2$. Snyder reports that the
[[problems/diophantine_problems/E0394/claims/2026_07_15_snyder|Lean proof]]
uses only the standard axioms.
Pickhardt's partial claim of 2026-07-22, written with the Omniscience Research
Agent (called the Paratelligent Research Agent on the paper), claims to prove
$\sum_{n\le x}t_2(n)\gg x^2/((\log x)^{1/2}\log\log x)$, which would leave no
exponent above $1/2$ possible in the first question and would contradict Erdős
and Hall's remark that any fixed $c<\log2$ is likely to do, for every $c$ in
$(1/2,\log2)$, though not their conjecture that some $c>0$ works; it is Theorem
1.5 of the
[paper](https://paratelligent.com/research/papers/erdos-problem-394-and-the-average-order-of-t-2-a-counterexample-6CWZNbA5)
dated 2026-07-22, posted as a
[partial proof claim](https://www.erdosproblems.com/forum/thread/394/proof-claims#proof-claim-123)
on 2026-07-23. It only limits the admissible exponents and settles no instance
of either question (the first asks only for some $c>0$, and the paper does not
treat the second), so it has no claim page; it is unrefereed and unreviewed. The
bound is compatible with Snyder's claim.

Koch's
[[problems/diophantine_problems/E0394/claims/2026_12_12_koch|December 2026 claim]]
would sharpen Pickhardt's lower bound by a factor of $\log\log x$ and match
it with an upper bound of the same order. It would also quantify Snyder's
little-o relation for every fixed $k\ge2$.

The search covered the erdosproblems.com discussion and claims, Snyder's
write-up and Lean archive, the formal-conjectures file and its history,
Pickhardt's manuscript and, on 2026-12-20, Koch's preprint and Leung's
variant. No proof was independently reviewed here.

## Known Results

Writing $S_k(x)=\sum_{n\le x}t_k(n)$, Koch's
[[../library/diophantine_problems/koch_2026_average_order_least_starting_point_divisible_product_consecutive_integers/theorem_1|Theorem 1]]
claims $S_k(x)\asymp_k x^2(\log x)^{1/k-1}$ for each fixed $k\ge2$, hence
$S_{k+1}(x)/S_k(x)\asymp_k(\log x)^{-1/(k(k+1))}$. The upper bound uses a
fourth moment over prime residue classes. The lower bound counts products of
a squarefree integer and a large prime. The theorem gives no limiting
constant.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/diophantine_problems/koch_2026_average_order_least_starting_point_divisible_product_consecutive_integers/_index|koch_2026_average_order_least_starting_point_divisible_product_consecutive_integers]]
- [[../library/divisors/erdos_1978_unconventional_problems_divisors_integers/_index|erdos_1978_unconventional_problems_divisors_integers]]
- [[../library/divisors/erdos_1978_unconventional_problems_divisors_integers/theorem_3|erdos_1978_unconventional_problems_divisors_integers / theorem_3]]

<!-- END problem library links -->
