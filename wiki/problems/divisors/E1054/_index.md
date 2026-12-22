---
name: problems/divisors/E1054
title: Problem 1054
desc: |
  Let $f(n)$ be the least $m$ whose $k$ smallest divisors sum to $n$ for
  some $k\ge1$. The ratio $f(n)/n$ has infinite limsup on every set of
  natural density one.
tags:
- Number theory
- Divisors
status: solved
claim: answered
erdosproblems_label: open
parts: [i, ii, iii]
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T03:14:29Z
---

# Problem 1054

[[problems/divisors/_index|..]]

[[problems/divisors/E1054/claims/_index|claims/]]: The 4 claim pages of Problem 1054, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $f(n)$ be the minimal integer $m$ such that $n$ is the sum of
the $k$ smallest divisors of $m$ for some $k\geq 1$.

Is it true that $f(n)=o(n)$? Or is this true only for almost all $n$, and
$\limsup f(n)/n=\infty$?

**Formulation.** The second sentence can be read as one question, whether
$f(n)=o(n)$ holds only for almost all $n$ with $\limsup f(n)/n=\infty$, or as
two. erdosproblems.com kept the problem OPEN after crediting Tao's disproof of
$f(n)=o(n)$, and
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/1054.lean)
states three parts: (i) is $f(n)=o(n)$? (ii) is $f(n)=o(n)$ along a set of
density one? (iii) is $\limsup f(n)/n=\infty$? This page follows that
three-part reading. The second sentence read as a conjunction is false
because the almost-all assertion fails.

The minimum is over positive integers $m$ and the divisors are positive.
The formalization assigns $f(n)=0$ where no representation exists, in
particular at $2$ and $5$. A forum post by jif of 16 April 2026, with a
verifier repository, argues that $f$ is defined at every other positive
$n$, using explicit constants of Helfgott and of Rosser and Schoenfeld.

**Status.** The answers are no, no and yes.
[[problems/divisors/E1054/claims/2026_10_05_xu|Linmiao Xu]]
proves that $f(n)/n$ has infinite limsup on every set of natural
density one. Thus $f(n)=o(n)$ fails even after removing any set of
density zero.

**Source.** [erdosproblems.com/1054](https://www.erdosproblems.com/1054),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1054,
https://www.erdosproblems.com/1054.

**References.**

- [Gu04] Guy, Richard K., Unsolved problems in number theory. Third edition,
  Problem Books in Mathematics, Springer, New York (2004), xviii+437 pp.;
  doi:10.1007/978-0-387-26677-0. Section B2 "Almost perfect, quasi-perfect,
  pseudoperfect, harmonic, weird, multiperfect and hyperperfect numbers",
  printed p. 80, where the book states the question and tabulates $f(n)$ for
  $n\le28$. Library home:
  [[../library/number_theory/guy_2004_unsolved_problems_number_theory/_index|guy_2004_unsolved_problems_number_theory]].

**Formalization.** The statements are in
[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1054.lean).
In [[../library/divisors/xu_2026_erdos_1054_lean/_index|Xu's Lean proof]]
the numbered answer to (iii) names a density-one set but takes the
limsup over all natural numbers. A
[[../library/divisors/xu_2026_erdos_1054_lean/limsup_on_every_density_one|separate theorem]]
takes the limsup within every such set.

## Current assessment

For each real $A\ge1$, Xu gives a
[[../library/divisors/xu_2026_erdos_1054_lean/quantitative_odd_sharp_second_moment_logarithmic_endpoint|lower density bound]]
of $c/[A^3(1+\log A)^4]$ for the odd $n$ with $f(n)>An$, with one
absolute $c>0$. This density is measured among all integers. Deleting
$o(X)$ odd integers through $X$ preserves the bound. Thus every set of
density one contains arbitrarily large represented inputs with ratio
above any given threshold. This argument needs no classification of
the unrepresented inputs.

Xu adapts the sieve and the almost-all binary Goldbach argument from
[[problems/divisors/E1054/claims/2026_06_22_principia_math|Principia Math]].
Almost every odd $n$ has the form $1+p+q$ for distinct primes $p<q$,
so the first three divisors of $pq$ represent it. To rule out smaller
moduli $m\le An$ on a set of positive lower density, Xu groups representations
by the cofactor $m/d$ of the last divisor $d$ used. The sieve handles
small cofactors and a second moment estimate controls large ones.

In the other direction, Xu proves that $f(n)/n$ has
[[../library/divisors/xu_2026_erdos_1054_lean/frequently_represented_small_ratio|liminf zero]]
on represented inputs. The
[[../library/divisors/xu_2026_erdos_1054_lean/small_ratio_count_le_cubic|cubic bound]]
limits the number of $n\le X$ with $0<f(n)\le\delta n$ to
$O(\delta^3 X)$ uniformly in $\delta>0$ and $X$.

## Known Results

The erdosproblems.com commentary credits
[Tao's comment of 1 November 2025](https://www.erdosproblems.com/forum/thread/1054#post-1636),
first posted under Problem 468, with disproving $f(n)=o(n)$. His upper
density bound $\ll\delta^2$ for represented $n$ with $f(n)\le\delta n$
addresses parts (i) and (ii).
[[problems/divisors/E1054/claims/2026_05_11_kovac|Kovač's note]] of May 2026
claims a bound $\ll\exp(-e^{(1/\delta)^c})$ for the proportion through
$X$, uniformly in $X$ for sufficiently small $\delta>0$.

[[problems/divisors/E1054/claims/2026_06_22_principia_math|Principia Math's write-up]]
of June 2026 claims positive lower density of the $n$ with $f(n)>An$
for every fixed $A\ge1$. Anton Shakov reported an unconditional Lean
proof in July.
[[problems/divisors/E1054/claims/2026_10_03_chae_fraiture_hou_kovac_kudeba_shakov_vidal|The manuscript]]
of Chae, Fraiture, Hou, Kovač, Kudeba, Shakov and Vidal, dated 2 October
2026, claims all three answers and representability of every positive
$n\ne2,5$. The accompanying Lean project's README reports proofs of
33 of the 37 results.

Liam Price posted, on 10 May 2026, two Overleaf write-ups produced by GPT-5.5
Pro giving the bounds $O(\delta^3)$ and then $O_k(\delta^k)$; they are undated
documents linked from thread posts, superseded by Kovač's bound, and have no
page. A compilation of the thread's proofs that a user generated with ChatGPT
5.5 on 24 June 2026 is disclaimed by its poster as a working base, not a claim,
and has no page.

The community's AI-contributions wiki (data to 30 June 2026) lists only the
partial Lean result of 22 and 23 June 2026, recorded on
[[problems/divisors/E1054/claims/2026_06_22_principia_math|Principia Math's
claim page]].
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/divisors/xu_2026_erdos_1054_lean/_index|xu_2026_erdos_1054_lean]]
- [[../library/divisors/xu_2026_erdos_1054_lean/cofactor_two_lower_density_eq_even_aliquot|xu_2026_erdos_1054_lean / cofactor_two_lower_density_eq_even_aliquot]]
- [[../library/divisors/xu_2026_erdos_1054_lean/frequently_represented_small_ratio|xu_2026_erdos_1054_lean / frequently_represented_small_ratio]]
- [[../library/divisors/xu_2026_erdos_1054_lean/limsup_on_every_density_one|xu_2026_erdos_1054_lean / limsup_on_every_density_one]]
- [[../library/divisors/xu_2026_erdos_1054_lean/quantitative_odd_sharp_second_moment_logarithmic_endpoint|xu_2026_erdos_1054_lean / quantitative_odd_sharp_second_moment_logarithmic_endpoint]]
- [[../library/divisors/xu_2026_erdos_1054_lean/small_ratio_count_le_cubic|xu_2026_erdos_1054_lean / small_ratio_count_le_cubic]]
- [[../library/number_theory/guy_2004_unsolved_problems_number_theory/_index|guy_2004_unsolved_problems_number_theory]]

<!-- END problem library links -->
