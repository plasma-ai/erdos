---
name: problems/integer_sequences/E0635
title: Problem 635
desc: |
  Asks how large a set $A\subseteq\{1,\ldots,N\}$ can be if $b-a\nmid b$ for all
  $a,b\in A$ with $b-a\ge t$.
tags:
- Number theory
parts:
- maximum_size
- half_bound
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:37:39Z
---

# Problem 635

[[problems/integer_sequences/_index|..]]

[[problems/integer_sequences/E0635/claims/_index|claims/]]: The 3 claim pages of Problem 635, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $t\geq 1$ and $A\subseteq \{1,\ldots,N\}$ be such that
whenever $a,b\in A$ with $b-a\geq t$ we have $b-a\nmid b$. How large can $\lvert
A\rvert$ be? Is it true that

$$
\lvert A\rvert \leq \left(\frac{1}{2}+o_t(1)\right)N?
$$

**Status.** The erdosproblems.com label was OPEN. Its commentary records that
ChatGPT-5.2, prompted by Leeham, answered the second question yes, and that a
positive answer also follows from an inequality of Elliott [El79]. The first
question is open. Rohan Arun claims a sharper upper bound of
$\lceil N/2\rceil+O_t(N\exp(-0.57\sqrt{\log N}))$ and exact values for
$t=2$ in a finite range.

**Source.** [erdosproblems.com/635](https://www.erdosproblems.com/635), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #635,
https://www.erdosproblems.com/635.

**References.**

- [El79] Elliott, P. D. T. A., Probabilistic number theory. I. (1979),
  xxii+359+xxxiii pp. (2 plates).

**Formalization.** None recorded by erdosproblems.com, and the
formal-conjectures repository has no statement file for the problem. The Lean
file accompanying Leeham's claim is credited to Aristotle. Qin Zhao's
Lean development of Theorem C.4.1 of arXiv:2608.16977 is linked from
[[problems/integer_sequences/E0635/claims/2026_08_17_zheng_zhang_avigad_tetali_welleck|that theorem's claim page]].
[[problems/integer_sequences/E0635/claims/2026_12_04_arun|Arun]] reports a
Lean formalization of the combinatorial and arithmetic steps of his bound.
None of these developments has been built or audited here.

## Current assessment

The erdosproblems.com formulation (accessed 2026-09-04) asks two things: how
large a set $A\subseteq\{1,\ldots,N\}$ can be when no difference $b-a\ge t$ of
two of its elements divides the larger element $b$, and whether
$\lvert A\rvert\le(1/2+o_t(1))N$. The problem page lists these as its two parts,
the maximum size and the half-density bound. The erdosproblems.com commentary,
which attributes the problem to a letter from Erdős to Ruzsa of around 1980,
records Erdős's observations that for $t=1$ the maximum is exactly
$\lfloor(N+1)/2\rfloor$, attained by the odd numbers, and that for $t=2$ the odd
numbers together with the powers $2^k$ with $k$ odd give a set of size at least
$N/2+c\log N$ for some $c>0$.

[[problems/integer_sequences/E0635/claims/2026_01_30_leeham|Leeham]]
posted a claimed proof of the half-density bound by GPT-5.2 Pro on 30 January
2026. Tao pointed to Lemma 4.7 of Elliott [El79] and described an error
of order $N/\log\log N$. Theorem C.4.1 of
[[problems/integer_sequences/E0635/claims/2026_08_17_zheng_zhang_avigad_tetali_welleck|Zheng et al.]]
states the upper bound $N/2+3N/\sqrt{\log\log N}$ and credits the earlier
answer to Leeham. Arun's claimed error is smaller than $N/(\log N)^k$ for
every fixed $k>0$. It still leaves a gap to the logarithmic excess in
Erdős's construction for $t\ge2$.

The [[research/divisible_difference_prime_averages|finite-prime reconstruction]]
gives a complete author-recorded proof of the known half-density subanswer.
For any fixed finite set of primes above $t$, admissibility bounds the
weighted count of their divisibilities by half its ambient mean plus a
bounded endpoint term. The exact variance over their common period controls
the discrepancy for every $A$.
First letting $N$ grow with those primes fixed, then increasing their
reciprocal sum, gives $F_t(N)/N\to1/2$. This reconstruction by Plasma AI
does not verify the external manuscript or formalization, determine the
exact maximum or its sharper error, or supply independent acceptance.

The search covered erdosproblems.com and its discussion through 7 October
2026, the community database and formal-conjectures. Further sources were
arXiv:2608.16977 and Zhao's Lean files, and on 20 December 2026 the
erdosproblems.ai submission and Arun's release. The latter was read for
its statements and proof structure.

## Known Results

[[../library/integer_sequences/arun_2026_elementary_subexponential_quantitative_upper_bound_erdos_problem_635/theorem_1|Arun's Theorem 1]]
uses a fractional cover of the graph whose edges are forbidden pairs.
The cliques have odd centers $a$ and endpoints $a\pm d$ in range, where
$d\mid a$ and $d\ge t$. Arun estimates the weight near the boundary and
counts exceptions by a bound for smooth numbers. He also
[[../library/integer_sequences/arun_2026_elementary_subexponential_quantitative_upper_bound_erdos_problem_635/section_7_item_3|reports]]
that the odd numbers together with the powers of two of odd exponent are
optimal for $t=2$ when $2\le N\le10\,000$ and when
$N=100\,000,500\,000,1\,000\,000$.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/integer_sequences/arun_2026_elementary_subexponential_quantitative_upper_bound_erdos_problem_635/_index|arun_2026_elementary_subexponential_quantitative_upper_bound_erdos_problem_635]]
- [[../library/integer_sequences/arun_2026_elementary_subexponential_quantitative_upper_bound_erdos_problem_635/section_7_item_3|arun_2026_elementary_subexponential_quantitative_upper_bound_erdos_problem_635 / section_7_item_3]]
- [[../library/integer_sequences/arun_2026_elementary_subexponential_quantitative_upper_bound_erdos_problem_635/theorem_1|arun_2026_elementary_subexponential_quantitative_upper_bound_erdos_problem_635 / theorem_1]]

<!-- END problem library links -->
