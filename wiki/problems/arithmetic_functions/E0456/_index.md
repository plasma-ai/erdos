---
name: problems/arithmetic_functions/E0456
title: Problem 456
desc: |
  David Turturean’s answers are no, no and yes. The two minima agree
  on a set of positive lower density. The reconstructed proof gives
  $\gg X/(\log X)^{55}$ uniqueness primes up to $X$.
tags:
- Number theory
parts: [strict_inequality, ratio, uniqueness_primes]
status: solved
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T07:29:40Z
---

# Problem 456

[[problems/arithmetic_functions/_index|..]]

[[problems/arithmetic_functions/E0456/claims/_index|claims/]]: The 2 claim pages of Problem 456, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $p_n$ be the smallest prime $\equiv 1\pmod{n}$ and let $m_n$
be the smallest integer such that $n\mid \phi(m_n)$.

Is it true that $m_n<p_n$ for almost all $n$? Does $p_n/m_n\to \infty$ for
almost all $n$? Are there infinitely many primes $p$ such that $p-1$ is the only
$n$ for which $m_n=p$?

**Status.** The answers are **no, no and yes**. David Turturean's
[[problems/arithmetic_functions/E0456/claims/2026_05_04_turturean|May theorem]]
with the correction to (5.37) gives $m_n=p_n$ on a set of positive
lower density. Plasma AI's reconstruction of
[[problems/arithmetic_functions/E0456/claims/2026_09_23_turturean|Turturean's September outline]]
gives his lower bound of $\gg X/(\log X)^{55}$ primes $p\le X$ with
the required uniqueness property, without a prime-tuple conjecture.

**Source.** [erdosproblems.com/456](https://www.erdosproblems.com/456), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #456,
https://www.erdosproblems.com/456.

**References.**

- [Er79e] [[../library/divisors/erdos_1979_unconventional_problems_number_theory_asterisque/_index|Erdős, Paul, Some unconventional problems in number theory]]. Astérisque
  (1979), 73-82.

**Formalization.** Statement in the file
[`ErdosProblems/456.lean`](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/456.lean)
of formal-conjectures as of its last change, 18 September 2026:
`erdos_456.parts.i`, `parts.ii` and `parts.iii`, the three questions, each an
`answer(sorry)` equivalence marked `research open` with no `formal_proof`
attribute.

## Current assessment

**Strict inequality and ratio.** Turturean's
[[../library/arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/theorem_1_1|Theorem 1.1]]
gives at least $cx$ integers $n\le x$ with $m_n=p_n$ for some fixed
$c>0$ and all large $x$. Removing any set of natural density zero
leaves at least $cx-o(x)$ such integers through $x$. Each violates
$m_n<p_n$ and has $p_n/m_n=1$. Thus the ratio fails to tend to
infinity even in density. These deductions are
[[../library/arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/corollary_1_2|Corollary 1.2]].
The corrected upper limit $(\log(2X))^\delta$ in (5.37) covers the
whole interval $X<e\le2X$. The proof needs no limiting density for
the equality set.

**Uniqueness primes.** The May manuscript's
[[../library/arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/theorem_1_4|Theorem 1.4]]
shows that if $\ell,2\ell+1,8\ell+1$ are prime then $8\ell+1$ has
the required uniqueness property. Infinitude along this family assumes
Dickson's conjecture for these three forms.

In the unconditional argument, the
[[problems/arithmetic_functions/E0456/claims/evidence/verify/uniqueness_primes/_index|reconstructed proof]]
finds $\gg X/(\log X)^{55}$ distinct composite $n$ in $(X,2X]$ for
which at least two of the values $36^j n+1$, $1\le j\le54$, are prime.
Every prime factor of $n$ exceeds $(\log X)^{60}$.
Take the larger prime $p$ of one pair for each $n$. A given $p$ can
arise at most 54 times. For $r=2,3$ explicit totient identities using
the smaller prime give $m_{(p-1)/r}<p$.

By the [[../library/arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/lemma_2_3|maximal-divisor criterion]],
a failure of uniqueness therefore gives some prime $r\mid n$ with
$m_{(p-1)/r}=p$. The indices $(p-1)/r$ for distinct failures are
distinct and at most $2\cdot36^{54}X/(\log X)^{60}$. This loss is
of smaller order than the number of candidates. Taking
$X=(Y-1)/(2\cdot36^{54})$ gives $\gg Y/(\log Y)^{55}$ uniqueness
primes through every sufficiently large real $Y$.

**Search scope.** The recorded search covered the erdosproblems.com
page (label OPEN, last edited 7 October 2025), comments and proof-claims
thread, the formal-conjectures statement, the community database
(listed as open with a formalized statement on 7 June 2026) and
Turturean's postings. The written proofs examined were the corrected
May argument and the reconstruction from the public September outline.
The September manuscript was inaccessible.

## Known Results

- Trivially $m_n\le p_n$ for every $n$, since $n\mid p_n-1=\phi(p_n)$, and
  Linnik's theorem gives $p_n\le n^{O(1)}$ (erdosproblems.com commentary).
- If $n\ge2$ and $n+1$ is prime then $m_n=p_n=n+1$, since $\phi(m)<n$ for
  every $m\le n$ (erdosproblems.com commentary).
- Erdős [Er79e] states, as easy to show, that $m_n<p_n$ for infinitely many
  $n$ and that $m_n/n\to\infty$ for almost all $n$ (erdosproblems.com
  commentary).
- van Doorn observes in the erdosproblems.com comments that $n=2^{2k+1}$ with
  $k\ge1$ gives $m_n\le2n$ and $p_n\ge2n+1$, so $m_n<p_n$ along that sequence.
- The [[../library/arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/lemma_2_3|maximal-divisor criterion]]
  of Turturean gives a finite test for one prime $p=M+1$, $M\ge2$.
  It is a uniqueness prime exactly when $m_{M/r}\le M$ for every
  prime divisor $r$ of $M$.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/_index|turturean_2026_positive_density_equality_set_erdos_problem]]
- [[../library/arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/corollary_1_2|turturean_2026_positive_density_equality_set_erdos_problem / corollary_1_2]]
- [[../library/arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/lemma_2_3|turturean_2026_positive_density_equality_set_erdos_problem / lemma_2_3]]
- [[../library/arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/lemma_4_2|turturean_2026_positive_density_equality_set_erdos_problem / lemma_4_2]]
- [[../library/arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/theorem_1_1|turturean_2026_positive_density_equality_set_erdos_problem / theorem_1_1]]
- [[../library/arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/theorem_1_4|turturean_2026_positive_density_equality_set_erdos_problem / theorem_1_4]]
- [[../library/divisors/erdos_1979_unconventional_problems_number_theory_asterisque/_index|erdos_1979_unconventional_problems_number_theory_asterisque]]
- [[../library/integer_sequences/polymath_2014_variants_selberg_sieve_bounded_intervals_containing/_index|polymath_2014_variants_selberg_sieve_bounded_intervals_containing]]
- [[../library/integer_sequences/polymath_2014_variants_selberg_sieve_bounded_intervals_containing/prime_number_theorem_p78|polymath_2014_variants_selberg_sieve_bounded_intervals_containing / prime_number_theorem_p78]]
- [[../library/integer_sequences/polymath_2014_variants_selberg_sieve_bounded_intervals_containing/theorem_23_vii|polymath_2014_variants_selberg_sieve_bounded_intervals_containing / theorem_23_vii]]
- [[../library/primes/maynard_2015_small_gaps_between_primes/_index|maynard_2015_small_gaps_between_primes]]
- [[../library/primes/maynard_2015_small_gaps_between_primes/bombieri_vinogradov|maynard_2015_small_gaps_between_primes / bombieri_vinogradov]]

<!-- END problem library links -->
