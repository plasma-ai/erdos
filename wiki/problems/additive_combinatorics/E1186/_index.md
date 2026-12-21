---
name: problems/additive_combinatorics/E1186
title: Problem 1186
desc: |
  Estimates $\delta_k$, where every $2$-coloring of $\{1,\ldots,n\}$ has at
  least $(\delta_k+o(1))n^2$ monochromatic $k$-term arithmetic progressions.
tags:
- Additive combinatorics
- Arithmetic progressions
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T04:32:30Z
---

# Problem 1186

[[problems/additive_combinatorics/_index|..]]

[[problems/additive_combinatorics/E1186/claims/_index|claims/]]: The 3 claim pages of Problem 1186, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $\delta_k$ be such that in any $2$-colouring of
$\{1,\ldots,n\}$ there exist at least $(\delta_k+o(1))n^2$ many monochromatic
$k$-term arithmetic progressions. Give reasonable bounds (or even an asymptotic
formula) for $\delta_k$.

**Status.** Open. OpenAI Codex claims a limit for each fixed $k\ge2$
and an upper bound $\exp(-c k^{3/2}/\sqrt{\log k})/(2(k-1))$ for large
$k$, with $c>0$ absolute. The dependence on $k$ remains undetermined.
For $k=3$, Parrilo, Robertson and Saracino proved
$1675/32768\le\delta_3\le117/2192$. Carlos Toledo claims equality at
the upper end.

**Source.** [erdosproblems.com/1186](https://www.erdosproblems.com/1186),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1186,
https://www.erdosproblems.com/1186.

**References.**

- [CCS07] Cameron, Peter and Cilleruelo, Javier and Serra, Oriol, On
  monochromatic solutions of equations in groups. Rev. Mat. Iberoam. (2007),
  385-395.
- [Er80] Erdős, Paul, A survey of problems in combinatorial number theory. Ann.
  Discrete Math. (1980), 89-115.
- [LuPe12] Lu, Linyuan and Peng, Xing, Monochromatic 4-term arithmetic
  progressions in 2-colorings of $\Bbb Z_n$. J. Combin. Theory Ser. A (2012),
  1048-1065.
- [PRS08] Parrilo, Pablo A. and Robertson, Aaron and Saracino, Dan, On the
  asymptotic minimum number of monochromatic 3-term arithmetic progressions. J.
  Combin. Theory Ser. A (2008), 185-192.
- [Wo10] Wolf, J., The minimum number of monochromatic 4-term progressions in
  $\Bbb Z_p$. J. Comb. (2010), 53-68.

**Formalization.** The collection lists no Lean proof for the general
limit or the large-$k$ bound.

## Current assessment

Let $A(n,k)$ be the minimum count of monochromatic progressions of
positive step in a two-coloring of $[1,n]$. The largest admissible
constant is $\delta_k=\liminf_{n\to\infty}A(n,k)/n^2$. The
[[problems/additive_combinatorics/E1186/claims/2026_12_12_openai_codex|claim in Cinna Davis's collection]]
has two parts.

- For fixed $k\ge2$, the
  [[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_1186_fixed_length|limit formula]]
  would replace the liminf by a limit. It takes an infimum over
  colorings specified by a finite partition of the interval and residues
  modulo an integer.
- For large $k$, the
  [[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_1186_counting_consequences|periodic coloring]]
  would force every monochromatic progression to have step divisible by
  a large prime. This would improve the bound $1/((k-1)2^k)$ obtained
  by coloring independently, since each progression has probability
  $2^{1-k}$ of being monochromatic and there are
  $n^2/(2(k-1))+O_k(n)$ progressions.

For $k=3$ the
[[problems/additive_combinatorics/E1186/claims/2006_09_19_parrilo_robertson_saracino|bounds of Parrilo, Robertson and Saracino]]
leave a gap that
[[problems/additive_combinatorics/E1186/claims/2026_10_05_toledo|Toledo's certificate argument]]
would close. The cyclic results of Cameron, Cilleruelo and Serra [CCS07],
Wolf [Wo10] and Lu and Peng [LuPe12] concern a different minimum over
colorings of $\mathbb Z/p\mathbb Z$. Lu and Peng also obtain
$\delta_4\le1/72$ on the interval.

The general results were compared with the collection's note and overview
on 20 December 2026. The proofs have not been checked here. The comparison
did not review the literature for each individual length.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_combinatorics/davis_2026_solved_conjectures/_index|davis_2026_solved_conjectures]]
- [[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_1186_counting_consequences|davis_2026_solved_conjectures / erdos_1186_counting_consequences]]
- [[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_1186_fixed_length|davis_2026_solved_conjectures / erdos_1186_fixed_length]]
- [[../library/additive_combinatorics/lu_2012_monochromatic_4_term_arithmetic_progressions_2/_index|lu_2012_monochromatic_4_term_arithmetic_progressions_2]]
- [[../library/additive_combinatorics/lu_2012_monochromatic_4_term_arithmetic_progressions_2/conjecture_1|lu_2012_monochromatic_4_term_arithmetic_progressions_2 / conjecture_1]]
- [[../library/additive_combinatorics/lu_2012_monochromatic_4_term_arithmetic_progressions_2/conjecture_2|lu_2012_monochromatic_4_term_arithmetic_progressions_2 / conjecture_2]]
- [[../library/additive_combinatorics/lu_2012_monochromatic_4_term_arithmetic_progressions_2/lemma_1|lu_2012_monochromatic_4_term_arithmetic_progressions_2 / lemma_1]]
- [[../library/additive_combinatorics/lu_2012_monochromatic_4_term_arithmetic_progressions_2/theorem_1|lu_2012_monochromatic_4_term_arithmetic_progressions_2 / theorem_1]]
- [[../library/additive_combinatorics/lu_2012_monochromatic_4_term_arithmetic_progressions_2/theorem_2|lu_2012_monochromatic_4_term_arithmetic_progressions_2 / theorem_2]]
- [[../library/additive_combinatorics/lu_2012_monochromatic_4_term_arithmetic_progressions_2/theorem_3|lu_2012_monochromatic_4_term_arithmetic_progressions_2 / theorem_3]]
- [[../library/additive_combinatorics/lu_2012_monochromatic_4_term_arithmetic_progressions_2/theorem_4|lu_2012_monochromatic_4_term_arithmetic_progressions_2 / theorem_4]]
- [[../library/additive_combinatorics/lu_2012_monochromatic_4_term_arithmetic_progressions_2/theorem_5|lu_2012_monochromatic_4_term_arithmetic_progressions_2 / theorem_5]]
- [[../library/additive_combinatorics/lu_2012_monochromatic_4_term_arithmetic_progressions_2/theorem_6|lu_2012_monochromatic_4_term_arithmetic_progressions_2 / theorem_6]]
- [[../library/additive_combinatorics/parrilo_2008_asymptotic_minimum_number_monochromatic_3_term/_index|parrilo_2008_asymptotic_minimum_number_monochromatic_3_term]]
- [[../library/additive_combinatorics/parrilo_2008_asymptotic_minimum_number_monochromatic_3_term/lemma_1|parrilo_2008_asymptotic_minimum_number_monochromatic_3_term / lemma_1]]
- [[../library/additive_combinatorics/parrilo_2008_asymptotic_minimum_number_monochromatic_3_term/theorem_2|parrilo_2008_asymptotic_minimum_number_monochromatic_3_term / theorem_2]]
- [[../library/additive_combinatorics/parrilo_2008_asymptotic_minimum_number_monochromatic_3_term/theorem_4|parrilo_2008_asymptotic_minimum_number_monochromatic_3_term / theorem_4]]
- [[../library/additive_combinatorics/parrilo_2008_asymptotic_minimum_number_monochromatic_3_term/theorem_5|parrilo_2008_asymptotic_minimum_number_monochromatic_3_term / theorem_5]]
- [[../library/additive_combinatorics/wolf_2010_minimum_number_monochromatic_4_term_progressions/_index|wolf_2010_minimum_number_monochromatic_4_term_progressions]]
- [[../library/additive_combinatorics/wolf_2010_minimum_number_monochromatic_4_term_progressions/lemma_2_1|wolf_2010_minimum_number_monochromatic_4_term_progressions / lemma_2_1]]
- [[../library/additive_combinatorics/wolf_2010_minimum_number_monochromatic_4_term_progressions/theorem_1_1|wolf_2010_minimum_number_monochromatic_4_term_progressions / theorem_1_1]]
- [[../library/additive_combinatorics/wolf_2010_minimum_number_monochromatic_4_term_progressions/theorem_1_2|wolf_2010_minimum_number_monochromatic_4_term_progressions / theorem_1_2]]

<!-- END problem library links -->
