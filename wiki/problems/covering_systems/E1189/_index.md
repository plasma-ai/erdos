---
name: problems/covering_systems/E1189
title: Problem 1189
desc: |
  Asks about sets of distinct moduli that cover the integers for some choice of
  residues while no proper subset can, including how many have size $k$, the
  extreme values of their largest modulus, and their largest reciprocal sum.
tags:
- Number theory
- Covering systems
parts: [count, extrema, reciprocal_sum, divisors]
status: open
claim: none
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T15:17:39Z
---

# Problem 1189

[[problems/covering_systems/_index|..]]

[[problems/covering_systems/E1189/claims/_index|claims/]]: The 6 claim pages of Problem 1189, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Call a set of distinct integers $1<n_1<\cdots<n_k$ a covering set
if there is a choice of $a_i\pmod{n_i}$ for $1\leq i\leq k$ such that every
integer satisfies at least one of these congruences. A set is an irreducible
covering set if no proper subset is a covering set.

How many irreducible covering sets of size $k$ are there?

What is the minimum and maximum that $n_k$ can be?

Determine or estimate $\max \sum\frac{1}{n_i}$, where the maximum ranges over
all irreducible covering sets of size $k$.

Are there infinitely many $n$ such that the divisors of $n$ (which are $>1$)
form an irreducible covering set?

**Formulation.** erdosproblems.com's third question departs from Erdős's. The
1980 survey [Er80], printed p. 95, takes an irreducible covering system
$1<n_1<\cdots<n_k\le x$ and asks to determine or estimate
$\max\sum1/n_i$, a maximum over systems whose largest modulus is at most
$x$; the erdosproblems.com version ranges over irreducible covering sets of size
$k$. The cutoff version is outside the reviewed result. For the four
questions here, the
[Formal Conjectures formulation](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1189.lean)
asks for the asymptotic of $\log I(k)$, both extreme values of $n_k$
at each admissible size, the order of the reciprocal maximum and
infinitude of the divisor examples. The first question asks how many
sets there are. It does not say that the leading term of $\log I(k)$
suffices. Even replacing $I(k)$ by $2I(k)$ preserves that term.

**Status.** The count beyond logarithmic precision and the exact
minimum of $n_k$ for general $k$ remain open.
Paratelligent Research Agent and Jeff Pickhardt determine
the leading term of the logarithm of the count and the greatest
possible $n_k$, and show that the maximum reciprocal sum has order
$\log k$. They bound the least possible $n_k$ between $k+1$ and
$Ck(\log k)^2$ for an absolute $C$ when $k\ge5$. Sun answered the divisor
question affirmatively.

**Source.** [erdosproblems.com/1189](https://www.erdosproblems.com/1189)
with its discussion thread (accessed 2026-10-06: seven comments in the
discussion thread, one proof claim with one comment). Cite as: T. F. Bloom,
Erdős Problem #1189, https://www.erdosproblems.com/1189.

**References.**

- [BBMST24] Balister, Paul and Bollobás, Béla and Morris, Robert and
  Sahasrabudhe, Julian and Tiba, Marius, The structure and number of Erd\H os
  covering systems. J. Eur. Math. Soc. (JEMS) (2024), 75-109.
- [Er80] Erdős, Paul,
  [[../library/number_theory/erdos_1980_survey_problems_combinatorial_number_theory/_index|A survey of problems in combinatorial number theory]],
  Annals of Discrete Mathematics 6 (1980), 89–115, p. 95.
- [Si85] Simpson, R. J., Regular coverings of the integers by arithmetic
  progressions. Acta Arith. (1985), 145-152.
- [Su07] Sun, Zhi-Wei, On covering numbers. Integers 7 (2007), no. 2, A33;
  also Combinatorial Number Theory, de Gruyter (2007), 443-453.

**Formalization.** The
[formal-conjectures file](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1189.lean)
links Lean formalizations by
[[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_1189_parts_iii|Leung]]
for the reciprocal sum and by
[[../library/number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_1189_parts_iv|Skyler Niedzielski]]
for the divisor question. See also
[[problems/covering_systems/E1189/claims/2026_07_13_snyder|Snyder's Lean development]].

## Current assessment

[[../library/covering_systems/paratelligent_research_agent_pickhardt_2026_irreducible_covering_sets/theorem_1_1|Theorem 1.1 of Paratelligent Research Agent and Jeff Pickhardt]]
gives irreducible covering sets for every $k\ge5$. No set of at most
four distinct moduli covers. For $k\ge5$ let $m(k)$ and $M(k)$ be
the least and greatest possible values of $n_k$. Then

$$
k+1\le m(k)\le Ck(\log k)^2,\qquad M(k)=3\cdot2^{k-3}.
$$

In particular $m(k)=k^{1+o(1)}$. Erdős [Er80, p. 95] asks how small
and how large $n_k$ can be. He gives no required precision there.
The catalog asks for the minimum and maximum and expressly permits
an estimate in the separate reciprocal question. The growth exponent
answers a weaker version of the minimum question. The second question
as a whole still lacks the first of its two values.

Write $I(k)$ for the number of sets and
$\tau=\sum_{j\ge1}\log^2(1+1/j)$. The count satisfies

$$
\log I(k)\sim \frac{4\sqrt{\tau}}3\frac{k^{3/2}}{\sqrt{\log k}}.
$$

The catalog does not specify the precision of the count. Its commentary
compares $I(k)$ with the number of minimal systems on the exponential
scale. The formula above answers the logarithmic question on that
scale. It leaves a relative asymptotic for $I(k)$ itself and exact
enumeration undetermined. The
[Erdős Ledger entry](https://erdosledger.com/problems/1189) of
21 December 2026 also distinguishes a finer count.

[[problems/covering_systems/E1189/claims/2019_04_09_balister_bollobas_morris_sahasrabudhe_tiba|Balister, Bollobás, Morris, Sahasrabudhe and Tiba]]
give the upper bound by counting minimal systems of residue classes.
A set can have many such realizations. For the lower bound the
authors choose distinct moduli in a construction using prime-power
digits, extend it to each large size and bound the number of
realizations per set. The
[[problems/covering_systems/E1189/claims/evidence/verify/whole_claim/report|independent derivation of the count]]
bounds the large exponents separately because the uniform estimate
after (20) of the supporting preprint fails.

Irreducibility must survive every reassignment of residues on a
proper subset. For $N=\prod_p p^{a_p}$ put $F(N)=\sum_p a_p(p-1)$.
[[problems/covering_systems/E1189/claims/1985_01_01_simpson|Simpson's inequality]]
requires at least $1+F(N)$ classes in a minimal system of least
common multiple $N$. Thus for a coverable set it suffices to check
$|T|\le F(\operatorname{lcm} T)$ for each proper subset $T$.
Any covering assignment on a proper subset would contain a minimal
subcover that violates this check at its own least common multiple. A second
digit construction gives the upper bound for $m(k)$ and, by using
small squarefree factors, the lower bound for the maximum reciprocal
sum $R(k)$. The harmonic sum gives the matching order $\Theta(\log k)$.

[[problems/covering_systems/E1189/claims/2006_01_01_sun|Sun's family]]
consists of the divisors above one of $2^{p-1}p$ for odd primes $p$.
Primitivity forces the full least common multiple, and Simpson forces
all $2p-1$ available divisors. The odd part distinguishes infinitely
many examples.

Van Doorn gave a construction attaining $M(k)$ in the discussion
thread on 16 April 2026 and announced optimality without proof in
a 21 June edit.
[[problems/covering_systems/E1189/claims/2026_07_13_snyder|Colin Snyder's Star Fleet Math release]]
claims the same maximum and growth exponent for the minimum.
Its count in Lean assumes a supply of distinct moduli and an upper
bound for minimal systems. The release gives a separate written
argument for those inputs. Its stated minimum estimate also leaves
the exact value unresolved.

The status search covered erdosproblems.com, the forum and linked
sources, Formal Conjectures, the two Palomar registrations and the
21 December 2026 Erdős Ledger entry. The
[[problems/covering_systems/E1189/claims/2026_07_28_pickhardt|written review of version 1]]
covers all five parts of Theorem 1.1 with the deductions recorded
there. No independent review or local replay of the separate Lean
proofs is recorded.

## Known Results

[[../library/number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_1189_variants_sun|Niedzielski's formalization]]
of Sun's theorem treats the divisors of $2^{p-1}p$ above one for odd
primes $p$. The powers of two cover all integers except the multiples of
$2^{p-1}$, and the remaining moduli handle those multiples by residue
modulo $p$.

[[problems/covering_systems/E1189/claims/2026_12_06_leung|Leung]]
claims that $(\log k)/64\le R(k)\le2\log k$ for $k\ge262144$. The upper
estimate uses only the distinctness of the moduli and their lower bound
of two.

[[../library/covering_systems/simpson_1985_regular_coverings_integers_arithmetic_progressions/theorem_1|Simpson's Theorem 1 (1985)]]
gives disjoint companions to any chosen progression at every depth of a fixed
prime power in its modulus. Every covering realization of an irreducible
covering set is regular, so the theorem supplies a local structural
restriction on such a realization. The extracted page contains its precise
statement and a proof-route sketch, not a complete local proof reconstruction.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/covering_systems/paratelligent_research_agent_pickhardt_2026_irreducible_covering_sets/_index|paratelligent_research_agent_pickhardt_2026_irreducible_covering_sets]]
- [[../library/covering_systems/paratelligent_research_agent_pickhardt_2026_irreducible_covering_sets/theorem_1_1|paratelligent_research_agent_pickhardt_2026_irreducible_covering_sets / theorem_1_1]]
- [[../library/covering_systems/porubsky_1978_translated_geometric_progressions_covering_systems/_index|porubsky_1978_translated_geometric_progressions_covering_systems]]
- [[../library/covering_systems/porubsky_1978_translated_geometric_progressions_covering_systems/theorem_3|porubsky_1978_translated_geometric_progressions_covering_systems / theorem_3]]
- [[../library/covering_systems/simpson_1985_regular_coverings_integers_arithmetic_progressions/_index|simpson_1985_regular_coverings_integers_arithmetic_progressions]]
- [[../library/covering_systems/simpson_1985_regular_coverings_integers_arithmetic_progressions/theorem_1|simpson_1985_regular_coverings_integers_arithmetic_progressions / theorem_1]]
- [[../library/covering_systems/sun_1999_covering_multiplicity/_index|sun_1999_covering_multiplicity]]
- [[../library/covering_systems/sun_1999_covering_multiplicity/corollary_4|sun_1999_covering_multiplicity / corollary_4]]
- [[../library/covering_systems/sun_1999_covering_multiplicity/theorem_1|sun_1999_covering_multiplicity / theorem_1]]
- [[../library/covering_systems/sun_2007_covering_numbers/_index|sun_2007_covering_numbers]]
- [[../library/covering_systems/sun_2007_covering_numbers/corollary_1_3|sun_2007_covering_numbers / corollary_1_3]]
- [[../library/covering_systems/sun_2007_covering_numbers/theorem_1_3|sun_2007_covering_numbers / theorem_1_3]]
- [[../library/covering_systems/sun_2007_covering_numbers/theorem_1_4|sun_2007_covering_numbers / theorem_1_4]]
- [[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/_index|leung_2026_formal_conjectures_proofs]]
- [[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_1189_parts_iii|leung_2026_formal_conjectures_proofs / erdos_1189_parts_iii]]
- [[../library/group_theory/lettl_sun_2008_covers_abelian_groups_cosets/_index|lettl_sun_2008_covers_abelian_groups_cosets]]
- [[../library/group_theory/lettl_sun_2008_covers_abelian_groups_cosets/theorem_1_3|lettl_sun_2008_covers_abelian_groups_cosets / theorem_1_3]]
- [[../library/group_theory/lettl_sun_2008_covers_abelian_groups_cosets/theorem_2_1|lettl_sun_2008_covers_abelian_groups_cosets / theorem_2_1]]
- [[../library/integer_sequences/balister_2019_structure_number_erdos_covering_systems/_index|balister_2019_structure_number_erdos_covering_systems]]
- [[../library/integer_sequences/balister_2019_structure_number_erdos_covering_systems/theorem_1_1|balister_2019_structure_number_erdos_covering_systems / theorem_1_1]]
- [[../library/integer_sequences/balister_2019_structure_number_erdos_covering_systems/theorem_2_3|balister_2019_structure_number_erdos_covering_systems / theorem_2_3]]
- [[../library/integer_sequences/balister_2019_structure_number_erdos_covering_systems/theorem_2_4|balister_2019_structure_number_erdos_covering_systems / theorem_2_4]]
- [[../library/number_theory/niedzielski_2026_formal_conjectures_proofs/_index|niedzielski_2026_formal_conjectures_proofs]]
- [[../library/number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_1189_parts_iv|niedzielski_2026_formal_conjectures_proofs / erdos_1189_parts_iv]]
- [[../library/number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_1189_variants_sun|niedzielski_2026_formal_conjectures_proofs / erdos_1189_variants_sun]]

<!-- END problem library links -->
