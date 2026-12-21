---
name: problems/divisors/E0470
title: Problem 470
desc: |
  Asks whether there are odd weird numbers and infinitely many primitive ones,
  where $n$ is weird if $\sigma(n)\ge2n$ but $n$ is not a sum of distinct proper
  divisors of $n$, and primitive if no proper divisor of $n$ is weird.
tags:
- Number theory
- Divisors
parts:
- i
- ii
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:37:39Z
---

# Problem 470

[[problems/divisors/_index|..]]

[[problems/divisors/E0470/claims/_index|claims/]]: The 2 claim pages of Problem 470, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Call $n$ weird if $\sigma(n)\geq 2n$ and $n$ is not
pseudoperfect, that is, it is not the sum of any set of its divisors.

Are there any odd weird numbers? Are there infinitely many primitive weird
numbers, i.e. those such that no proper divisor of $n$ is weird?

**Statement (modified).** Call $n$ weird if $\sigma(n)\geq 2n$ and $n$ is not
pseudoperfect, that is, it is not the sum of any set of distinct proper divisors
of $n$.

Are there any odd weird numbers? Are there infinitely many primitive weird
numbers, i.e. those such that no proper divisor of $n$ is weird?

**Notes.** Read as Bloom's catalog words it, the gloss of pseudoperfect allows
the one-element set $\{n\}$. That would make every $n$ pseudoperfect and both
questions trivially negative. The modified Statement replaces "any set of its
divisors" by "any set of distinct proper divisors of $n$"; nothing else changes.
The sources read it with proper divisors. Erdős and Graham (1980), p. 94, the
erdosproblems.com source for the wording, call $n$ weird when $\sigma(n)/n\ge2$
and $n$ is not a sum of distinct proper divisors of $n$. Benkoski and Erdős
(1974), p. 617
([[../library/divisors/benkoski_1974_weird_pseudoperfect_numbers/_index|card]]),
define pseudoperfect that way and abundant as $\sigma(n)\ge2n$. The
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/470.lean)
statement also uses proper divisors.

**Formulation.** The formal-conjectures statement uses strict abundance. Since
perfect numbers are pseudoperfect, $\ge$ and $>$ give the same weird numbers.

**Status.** A preprint under the name
[[problems/divisors/E0470/claims/2026_02_07_ziko|ziko]]
claims there are no odd weird numbers. Its full text is under embargo.
[[problems/divisors/E0470/claims/2014_09_16_melfi|Melfi]]
proves that there are infinitely many primitive weird numbers under an
unproved prime-gap hypothesis. The unconditional question remains open.

**Source.** [erdosproblems.com/470](https://www.erdosproblems.com/470), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #470,
https://www.erdosproblems.com/470.

**References.**

- [BeEr74] Benkoski, S. J. and Erdős, P., On weird and pseudoperfect numbers.
  Math. Comp. (1974), 617-623.
- [Fa22] Searching on the boundary of abundance for odd weird numbers, W. Fang.
  arXiv:2207.12906 (2022).
- [Gu04] Guy, Richard K., Unsolved problems in number theory. Third edition,
  Problem Books in Mathematics, Springer, New York (2004), xviii+437 pp.;
  doi:10.1007/978-0-387-26677-0. Section B2 "Almost perfect, quasi-perfect,
  pseudoperfect, harmonic, weird, multiperfect and hyperperfect numbers",
  printed p. 77, where the book defines weird numbers and poses the odd and
  primitive weird questions. Library home:
  [[../library/number_theory/guy_2004_unsolved_problems_number_theory/_index|guy_2004_unsolved_problems_number_theory]].
- [LiRi18] J. Liddy and J. Riedl, An algorithm to determine all odd primitive
  abundant numbers with $d$ prime divisors. Honors Research Projects. 728
  (2018).
- [Me15] [[../library/divisors/melfi_2015_conditional_infiniteness_primitive_weird_numbers/_index|Melfi, Giuseppe, On the conditional infiniteness of primitive weird
  numbers]]. J. Number Theory (2015), 508-514.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/470.lean).

## Current assessment

The two prime windows in
[[../library/divisors/melfi_2015_conditional_infiniteness_primitive_weird_numbers/theorem_1|Melfi's
conditional construction]] occur around $x=2^{k+2}$: it needs primes $x-a,x+b$
with $b+3<a<\sqrt x/(2\sqrt2)$. A uniform prime-gap function $h$ meeting
$2h(x)+O(1)<\sqrt x/(2\sqrt2)$ would supply a sufficient interface. An exponent
$0.525$ cannot satisfy this eventually. The resulting $2^kpq$ construction is
even and supplies no odd example.

For an abundant $n$, complementation within its proper divisors converts a
subset sum of $n$ into a subset sum of the abundance $\sigma(n)-2n$, and
conversely. This is useful only if that exact complementary sum can be excluded
for the proposed odd numbers. The source hypotheses and algebra were inspected,
without a full proof audit. The finite ranges reported by
[[../library/divisors/fang_2022_searching_boundary_abundance_odd_weird_numbers/_index|Fang]]
were not replayed. Neither a larger finite search nor an even construction
settles the odd question.

An [[research/erdos_470/_index|author-recorded subset-sum criterion]] excludes a
family of odd abundant multiples of $35{,}336{,}848{,}261$ from the first
question, with a reproducible count of primitive abundant examples.

The
[[../library/divisors/ziko_2026_non_existence_odd_weird_numbers/abstract|abstract of ziko's preprint]]
claims to represent the excess for all odd abundant numbers. It leaves the
divisor set undefined, but the excess calculation suggests that it uses
proper divisors. The comparison on 2026-12-20 covered the Zenodo record
and abstract only. The case arguments could not be checked.

## Known Results

Melfi (2015) proves the infinitude of primitive weird numbers if successive
primes satisfy $p_{j+1}-p_j<\sqrt{p_j}/10$ for all sufficiently large $j$.

ziko (2026) claims that every odd $n$ with $\sigma(n)>2n$ is pseudoperfect,
using Richert's theorem when $3\mid n$ and a division into cases by the
number of distinct prime factors otherwise.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/divisors/fang_2022_searching_boundary_abundance_odd_weird_numbers/_index|fang_2022_searching_boundary_abundance_odd_weird_numbers]]
- [[../library/divisors/fang_2022_searching_boundary_abundance_odd_weird_numbers/theorem_1_1|fang_2022_searching_boundary_abundance_odd_weird_numbers / theorem_1_1]]
- [[../library/divisors/fang_2022_searching_boundary_abundance_odd_weird_numbers/theorem_1_2|fang_2022_searching_boundary_abundance_odd_weird_numbers / theorem_1_2]]
- [[../library/divisors/melfi_2015_conditional_infiniteness_primitive_weird_numbers/_index|melfi_2015_conditional_infiniteness_primitive_weird_numbers]]
- [[../library/divisors/melfi_2015_conditional_infiniteness_primitive_weird_numbers/theorem_1|melfi_2015_conditional_infiniteness_primitive_weird_numbers / theorem_1]]
- [[../library/divisors/ziko_2026_non_existence_odd_weird_numbers/_index|ziko_2026_non_existence_odd_weird_numbers]]
- [[../library/divisors/ziko_2026_non_existence_odd_weird_numbers/abstract|ziko_2026_non_existence_odd_weird_numbers / abstract]]
- [[../library/number_theory/guy_2004_unsolved_problems_number_theory/_index|guy_2004_unsolved_problems_number_theory]]

<!-- END problem library links -->
