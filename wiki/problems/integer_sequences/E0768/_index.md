---
name: problems/integer_sequences/E0768
title: Problem 768
desc: |
  Asks whether the proportion of $n\le N$ such that every prime $p\mid n$ has a
  divisor $d>1$ of $n$ with $d\equiv1\pmod p$ is
  $\exp(-(c+o(1))\sqrt{\log N}\log\log N)$. Li proves this with
  $c=1/(2\sqrt{\log 2})$.
tags:
- Number theory
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:46:47Z
---

# Problem 768

[[problems/integer_sequences/_index|..]]

[[problems/integer_sequences/E0768/claims/_index|claims/]]: The 1 claim page of Problem 768, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $A\subset\mathbb{N}$ be the set of $n$ such that for every
prime $p\mid n$ there exists some $d\mid n$ with $d>1$ such that $d\equiv
1\pmod{p}$. Is it true that there exists some constant $c>0$ such that for all
large $N$

$$
\frac{\lvert A\cap [1,N]\rvert}{N}=\exp(-(c+o(1))\sqrt{\log N}\log\log N).
$$

**Status.** Yes.
[[problems/integer_sequences/E0768/claims/2026_06_23_li|Eric Li]]
proves the asymptotic with $c=1/(2\sqrt{\log 2})$.

**Source.** [erdosproblems.com/768](https://www.erdosproblems.com/768), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #768,
https://www.erdosproblems.com/768.

**Formalization.** No formalized statement on erdosproblems.com. The
[[problems/integer_sequences/E0768/claims/2026_06_23_li|claim page]]
links Li's Lean 4 development and Johan Land's independent formalization
of Li's proof. Neither was built or audited here.

## Current assessment

Write $A(x)=\lvert A\cap[1,x]\rvert$. Li's
[[../library/integer_sequences/li_2026_resolution_erdos_problem_768_sylow_divisor/theorem_1_1|Theorem 1.1]]
(arXiv:2606.24872v2) gives

$$
\lim_{x\to\infty}\frac{\log(x/A(x))}{\sqrt{\log x}\,\log\log x}
=\frac{1}{2\sqrt{\log 2}}.
$$

For the
[[../library/integer_sequences/li_2026_resolution_erdos_problem_768_sylow_divisor/theorem_4_3|lower bound]],
Li discards primes with large character sums and then chooses one
prime from each of several disjoint intervals. For almost every tuple,
each chosen prime has a witness among the nonempty products of the
others. The
[[../library/integer_sequences/li_2026_resolution_erdos_problem_768_sylow_divisor/theorem_8_3|upper bound]]
covers repeated prime factors too. Li selects prime factors of $n$
and divides out one copy of each. He recovers $n$ from the quotient
and a short record constructed from the least witness divisors.
Bounds on the number of such records and on moments of the divisor
function give the same constant.

The erdosproblems.com commentary records Erdős's own bounds: a lower bound
$\exp(-c\sqrt{\log N}\log\log N)$ for some $c>0$ and an upper bound
$\exp(-(1+o(1))\sqrt{\log N\log\log N})$, and his motive, that
$\lvert A\cap[1,N]\rvert$ bounds the number of orders $n\le N$ of non-cyclic
simple groups.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/integer_sequences/li_2026_resolution_erdos_problem_768_sylow_divisor/_index|li_2026_resolution_erdos_problem_768_sylow_divisor]]
- [[../library/integer_sequences/li_2026_resolution_erdos_problem_768_sylow_divisor/theorem_1_1|li_2026_resolution_erdos_problem_768_sylow_divisor / theorem_1_1]]
- [[../library/integer_sequences/li_2026_resolution_erdos_problem_768_sylow_divisor/theorem_4_3|li_2026_resolution_erdos_problem_768_sylow_divisor / theorem_4_3]]
- [[../library/integer_sequences/li_2026_resolution_erdos_problem_768_sylow_divisor/theorem_8_3|li_2026_resolution_erdos_problem_768_sylow_divisor / theorem_8_3]]

<!-- END problem library links -->
