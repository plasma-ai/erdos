---
name: problems/arithmetic_functions/E0824
title: Problem 824
desc: |
  Asks whether the number $h(x)$ of coprime pairs $a<b<x$ with
  $\sigma(a)=\sigma(b)$ satisfies $h(x)>x^{2-o(1)}$. An AI-assisted write-up of
  August 2026 claims $h(x)>x^{\gamma}$ for every $\gamma<13/8$, and a draft of
  October 2026 claims the answer yes under a hypothesis on primes $p$ with
  $p+1$ free of large prime factors. A Lean development of October 2026 claims
  the answer yes unconditionally.
tags:
- Number theory
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-05T02:37:01Z
---

# Problem 824

[[problems/arithmetic_functions/_index|..]]

[[problems/arithmetic_functions/E0824/claims/_index|claims/]]: The 2 claim pages of Problem 824, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $h(x)$ count the number of integers $1\leq a<b<x$ such that
$(a,b)=1$ and $\sigma(a)=\sigma(b)$, where $\sigma$ is the sum of divisors
function.

Is it true that $h(x)>x^{2-o(1)}$?

**Formulation.** The question is read, as by Li and Zhuang [LiZh26] and the
formal-conjectures statement, as asking whether for every $\varepsilon>0$
one has $h(x)>x^{2-\varepsilon}$ for all sufficiently large $x$. Trivially
$h(x)<x^2$, so this asks whether $h$ grows with exponent $2$. Since $h(x)$
depends only on the integers below $x$, $h(x)=h(\lceil x\rceil)$, and a bound
for natural $x$ gives the same bound for real $x$.

**Status.** Claimed: Yao Xu's Lean development claims the answer yes with no
hypothesis
([[problems/arithmetic_functions/E0824/claims/2026_10_14_xu|Yao Xu 2026]]).
It formalizes the argument of Shisheng Li and Zhong Zhuang's preprint
[LiZh26], which derives the bound from a supply of primes $p$ whose
successor $p+1$ has no large prime factor, and their rerun, for such primes,
of the argument of an unrefereed OpenAI manuscript [OpenAI26]; Li and Zhuang
themselves claim the answer only conditionally on that manuscript
([[problems/arithmetic_functions/E0824/claims/2026_10_07_li_zhuang|Li and Zhuang 2026]]).
The best bound in the refereed literature is Pollack and Pomerance's
[PoPo16]: more than $x^{1.4}$ coprime pairs $a<b\le x$ with
$\sigma(a)=\sigma(b)$ for all large $x$, which answered Erdős's question
[Er59c] whether the count grows faster than $x$. A write-up submitted to
erdosproblems.com in August 2026 claims $h(x)>x^{\gamma}$ for every
$\gamma<13/8$ [Cam26].

**Source.** [erdosproblems.com/824](https://www.erdosproblems.com/824), accessed
2026-12-05: the problem page (last edited 28 September 2025; source keys
[Er59c, p. 172] and [Er74b, p. 202]; formalized statement; OEIS A401252), its
discussion thread (two comments, 11 August and 24 November 2025) and its
proof-claims tab (one claim, 28 August 2026), the thread and the tab frozen on
6 October 2026. Cite as: T. F. Bloom, Erdős Problem #824,
https://www.erdosproblems.com/824, accessed 2026-12-05.

**References.**

- [Er59c] Erdős, P., Remarks on number theory. II. Some problems on the
  $\sigma$ function. Acta Arith. 5 (1959), 171--177, DOI
  10.4064/aa-5-2-171-177; the question, display (4), p. 172. Library home:
  [[../library/arithmetic_functions/erdos_1959_remarks_number_theory_ii_problems_sigma_function/_index|erdos_1959_remarks_number_theory_ii_problems_sigma_function]];
  result page
  [[../library/arithmetic_functions/erdos_1959_remarks_number_theory_ii_problems_sigma_function/question_p172|question, p. 172]].
- [Er74b] Erdős, P., Remarks on some problems in number theory. Math.
  Balkanica 4 (1974), 197--202; the count $h(x)$, display (4) and the belief
  $h(x)>x^{2-\varepsilon}$, p. 202. Library home:
  [[../library/number_theory/erdos_1974_remarks_problems_number_theory/_index|erdos_1974_remarks_problems_number_theory]].
- [PoPo16] Pollack, P. and Pomerance, C., Some problems of Erdős on the
  sum-of-divisors function. Trans. Amer. Math. Soc. Ser. B 3 (2016), 1--26,
  DOI 10.1090/btran/10; Section 6, pp. 23--24. Library home:
  [[../library/arithmetic_functions/pollack_2016_problems_erdos_sum_divisors_function/_index|pollack_2016_problems_erdos_sum_divisors_function]];
  result page
  [[../library/arithmetic_functions/pollack_2016_problems_erdos_sum_divisors_function/theorem_p24|Section 6 result]].
- [BaHa98] Baker, R. C. and Harman, G., Shifted primes without large prime
  factors. Acta Arith. 83 (1998), 331--361; Theorem 1, the input to [PoPo16,
  §6]. Library home:
  [[../library/arithmetic_functions/baker_1998_shifted_primes_without_large_prime_factors/_index|baker_1998_shifted_primes_without_large_prime_factors]].
- [Li22] Lichtman, J. D., Primes in arithmetic progressions to large moduli
  and shifted primes without large prime factors. arXiv:2211.09641v1 (2022);
  Theorem 1.1, p. 1. Library home:
  [[../library/arithmetic_functions/lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted/_index|lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted]];
  result page
  [[../library/arithmetic_functions/lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted/theorem_1_1|Theorem 1.1]].
- [Pa25] Pascadi, A., On the exponents of distribution of primes and smooth
  numbers. arXiv:2505.00653v2 (29 June 2025); Theorem 1.3(i), p. 2. Library
  home:
  [[../library/additive_bases/pascadi_2025_exponents_distribution_primes_smooth_numbers/_index|pascadi_2025_exponents_distribution_primes_smooth_numbers]];
  result page
  [[../library/additive_bases/pascadi_2025_exponents_distribution_primes_smooth_numbers/theorem_1_3|Theorem 1.3]].
- [OpenAI26] OpenAI, Weighted dilation graphs, smooth shifted primes and
  totient fibers. OpenAI Math Release preprint, 24 September 2026; Theorem
  1.2, p. 1, Theorem 5.1 and Sections 6--7. Library home:
  [[../library/arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/_index|openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers]];
  result page
  [[../library/arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/theorem_1_2|Theorem 1.2]].
- [LiZh26] Li, S. and Zhuang, Z., Coprime pairs with equal sum of divisors,
  assuming smooth shifted primes. arXiv:2610.15674v1 (11 October 2026);
  Definition 1.2 and Theorem 1.3, p. 1, Theorem 1.4, p. 2, Section 3, pp.
  2--3, Section 5, p. 4. Library home:
  [[../library/arithmetic_functions/li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes/_index|li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes]];
  result pages
  [[../library/arithmetic_functions/li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes/theorem_1_3|Theorem 1.3]]
  and
  [[../library/arithmetic_functions/li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes/theorem_1_4|Theorem 1.4]].
- [Xu26] Xu, Y., `equal-divisor-sums-lean4`, a Lean development, tag v1.0.0
  (14 October 2026); theorem `Erdos824.erdos_824` in
  [Erdos824/Theorem.lean](https://github.com/cadamcat/equal-divisor-sums-lean4/blob/6280393739de142f3c54160ce7083110ed55f194/Erdos824/Theorem.lean#L17).
  Recorded on
  [[problems/arithmetic_functions/E0824/claims/2026_10_14_xu|its claim page]].
- [Cam26] *Partial Result for Erdős Problem #824* (August 2026), an
  eleven-page write-up with no author line in the GitHub repository
  `LeanMeanBean/Erdos-824`, submitted to erdosproblems.com by Cam on 28 August
  2026; the theorem, pp. 1--2, its proof, pp. 2--10. Library home:
  [[../library/arithmetic_functions/leanmeanbean_2026_partial_result_erdos_problem_824/_index|leanmeanbean_2026_partial_result_erdos_problem_824]];
  result page
  [[../library/arithmetic_functions/leanmeanbean_2026_partial_result_erdos_problem_824/main_theorem|the theorem]].
- [Tao25] Tao, T., comment of 11 August 2025 in erdosproblems.com's
  [Problem 824 thread](https://www.erdosproblems.com/forum/thread/824).
- [OEIS] Manyama, S., Sequence A401252, The On-Line Encyclopedia of Integer
  Sequences (18 October 2026): $h(n)$, with a b-file for $n\le10000$; the
  first nonzero term is $h(12)=1$, from $\sigma(6)=\sigma(11)=12$.

**Formalization.** The
[formal-conjectures file](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/824.lean),
read on 2026-12-05, states `Erdos824.erdos_824` for natural $x$ in the
reading above, tags it research solved and links Yao Xu's theorem as its
formal proof, keeping its own proof `sorry`; the tag follows pull request
7315, merged on 20 October 2026, and is not a review. The same file states
$h(x)/x\to\infty$ as a solved variant and the squarefree variant below as
open. The Lean developments of Li and Zhuang and of Yao Xu are described on
their claim pages.

## Current assessment

**The question.** Erdős asked in 1959 whether the number of solutions of
$\sigma(a)=\sigma(b)$ with $(a,b)=1$ up to $x$ grows faster than $x$ [Er59c,
p. 172]. In 1974 he named this count $h(x)$, with $a<b<x$, sketched a proof
of $\limsup_{x\to\infty}h(x)/x=\infty$ and wrote that the proof of
$h(x)/x\to\infty$ "can be produced with a little more trouble" [Er74b, p.
202]. He added that he believed $h(x)>x^{2-\varepsilon}$ for every
$\varepsilon>0$ and $x>x_0(\varepsilon)$, and the same for the number $R(x)$
of squarefree pairs with equal $\sigma$. That belief is the problem. The
erdosproblems.com remarks also pose the question with $a,b$ squarefree in
place of coprime, and Weisenberg's variant, which asks instead that no
proper unitary divisors $u$ of $a$ and $v$ of $b$ have
$\sigma(u)=\sigma(v)$. Bloom's catalog labeled the problem OPEN until
erdosproblems.com stopped showing labels on 6 October 2026.

**What is proved.** Pollack and Pomerance [PoPo16, §6] proved, following an
idea of Erdős, that the coprime pairs $a<b\le x$ with $\sigma(a)=\sigma(b)$
number more than $x^{1.4}$ for all large $x$. Products of distinct primes
$p$ whose successor $p+1$ has only small prime factors have smooth values of
$\sigma$; there are few smooth integers, so many products share a value, and
dividing a pair by its common factor leaves a coprime pair with equal
$\sigma$, because the products are squarefree. If $y^\theta/(\log y)^{O(1)}$
primes $p\le y^\theta$ have $P^+(p+1)\le y$, where $P^+$ is the largest prime
factor, the argument gives $x^{(2-\varepsilon)(1-1/\theta)+o(1)}$ pairs for
every $\varepsilon>0$; Baker and Harman's theorem [BaHa98] supplies $\theta$
slightly above $3.377$. The argument answers the question yes once $\theta$
can be taken arbitrarily large, that is, once for every fixed $\delta>0$
there are $y^{1-o(1)}$ primes $p\le y$ with $P^+(p+1)\le y^\delta$, as Tao
noted in the thread [Tao25]. That every fixed $\delta>0$ admits infinitely
many such primes is a conjecture of Erdős; the best fixed exponent in the
literature is Lichtman's $15/(32\sqrt e)=0.2843\ldots$ for fixed nonzero
shifts [Li22, Theorem 1.1], an arXiv preprint. No bound above $x^{1.4}$
appears in refereed work found by the search below.

**Claimed progress.** Three works claim more. None is refereed; Plasma AI's
checks, described at the end of this section, cover parts of the second but
not the premise on which its answer yes rests.

- The write-up [Cam26], submitted to the proof-claims tab on 28 August 2026
  by Cam, using GPT 5.6 high, claims $h(x)>x^\gamma$ for every fixed
  $\gamma<13/8$ and all large $x$, with squarefree pairs. It does not need
  $p+1$ to be smooth. Pascadi's level $x^{5/8-o(1)}$ of distribution for
  primes against triply-well-factorable weights [Pa25, Theorem 1.3(i)]
  gives many primes $p$ with $p+1=m\,d$, where $d$ is a product of a fixed
  number of primes of a fixed size; grouping the primes by the cofactor $m$,
  products of one prime from each of $k$ groups have
  $\sigma=\bigl(\prod m\bigr)\cdot D$ with $D$ smooth, so only $D$ must
  collide. The exponent is $1$ plus Pascadi's $5/8$. The tab had no
  comments when it was frozen.
- Li and Zhuang [LiZh26] state Hypothesis $\mathrm A^+$: for every
  $0<\delta<1/4$ and $\eta>0$, every large real $y$ has at least
  $y^{1-\eta}$ primes $p\le5y$ with $P^+(p+1)\le y^\delta$. Their Theorem
  1.3 derives $h(x)>x^{2-\varepsilon}$ from $\mathrm A^+$, with squarefree
  pairs, by the argument of [PoPo16, §6] with the smoothness exponent sent
  to zero; they report a Lean proof of the bound for natural $x$. Their
  Theorem 1.4 says that if OpenAI's argument for its count of primes with
  $P^+(p-1)\le x^\delta$ [OpenAI26, Theorem 1.2] is correct, the same
  argument rerun for primes $2u-1$ in place of $2u+1$ gives $x^{1-o(1)}$
  primes $p\in(2x-2,5x]$ with $P^+(p+1)\le x^\delta$ for every fixed
  $0<\delta<1/4$, hence $\mathrm A^+$. The manuscript's theorem as stated
  concerns $p-1$; the transfer is a rerun of its proof, of which the authors
  say they rechecked the two sections the sign affects and not the three
  that carry its new transference and shift-cancellation method. The
  manuscript, which claims the answer to Problem 821, is AI-generated and
  has no outside review known. On its own this claim is conditional.
- Yao Xu's development [Xu26], posted on 14 October 2026, states
  $h(x)>x^{2-\varepsilon}$ for every $\varepsilon>0$ and all large natural
  $x$, with no hypothesis. It ports Li and Zhuang's Lean proof of Theorem 1.3
  and formalizes their Theorem 1.4, taking the modules of the manuscript's
  argument that do not involve the sign from Yao Xu's own formalization of
  that manuscript; so it claims a formal proof of $\mathrm A^+$ as well. It
  credits the mathematics to Li and Zhuang and to the manuscript and claims
  only the formalization. Its verification record reports a build, the
  standard axioms, a kernel replay and a comparison with a challenge
  statement; this repository has not rebuilt it or audited its statement.

**What remains open.** Unconditionally and on refereed work, the exponent of
$h$ is known to lie between $1.4$ and $2$. The answer yes rests on the
smooth-successor supply $\mathrm A^+$, and so on the OpenAI manuscript's
argument, unless Yao Xu's formal proof is confirmed. The same constructions
give squarefree pairs, so each claim would also bear on the squarefree
variant; Li and Zhuang's Lean proof and the Lean statement above do not
include the squarefree condition, and formal-conjectures lists that variant
as open.

**Search and coverage.** The status search of 2026-12-05 covered the
erdosproblems.com problem, thread and proof-claims pages saved that day; the
erdosproblems.ai discussion endpoint for the problem (no claims beyond this
corpus's); the arXiv records of [LiZh26] (v1 only) and [Pa25]; web searches
for the problem and for primes with smooth $p+1$; the Semantic Scholar list
of works citing [PoPo16]; the formal-conjectures file; OEIS A401252; and the
GitHub records of [Cam26], [Xu26], Li and Zhuang's repository and Yao Xu's
pull request to the Justin Sun Prize awards repository (open). MathSciNet,
zbMATH Open, Google Scholar and X were not searched. Read depth: [Er59c] p.
172, [LiZh26] and [Cam26] were read whole, with the proofs of Theorem 1.3
and of the 13/8 bound followed step by step but not verified; [PoPo16, §6],
[OpenAI26] and [Li22] are at the claims-checked depth their library pages
record; [Pa25, Theorem 1.3] was read as a statement. Plasma AI's research
notes on [[research/erdos_824/_index|this route]] write out Li and Zhuang's
reduction and the rerun for primes $2u-1$, deriving $\mathrm A^+$ from the
manuscript's shift-cancellation theorem, taken uniformly for the endpoints
used, and from its elementary estimates. Plasma AI's reviews of 16 October
2026 passed that
[[research/smooth_successor_primes/evidence/verify/conditional_chain/_index|conditional chain]],
the reduction included, and the
[[research/smooth_successor_estimates/evidence/verify/elementary_estimates/_index|elementary estimates]]
at their stated scopes; the
[[research/erdos_824_uniformity/evidence/verify/endpoint_cancellation/_index|review of the shift-cancellation premise]]
is void. The answer yes is therefore not checked here.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/arithmetic_functions/erdos_1959_remarks_number_theory_ii_problems_sigma_function/_index|erdos_1959_remarks_number_theory_ii_problems_sigma_function]]
- [[../library/arithmetic_functions/erdos_1959_remarks_number_theory_ii_problems_sigma_function/question_p172|erdos_1959_remarks_number_theory_ii_problems_sigma_function / question_p172]]
- [[../library/arithmetic_functions/leanmeanbean_2026_partial_result_erdos_problem_824/_index|leanmeanbean_2026_partial_result_erdos_problem_824]]
- [[../library/arithmetic_functions/leanmeanbean_2026_partial_result_erdos_problem_824/main_theorem|leanmeanbean_2026_partial_result_erdos_problem_824 / main_theorem]]
- [[../library/arithmetic_functions/li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes/_index|li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes]]
- [[../library/arithmetic_functions/li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes/theorem_1_3|li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes / theorem_1_3]]
- [[../library/arithmetic_functions/li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes/theorem_1_4|li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes / theorem_1_4]]
- [[../library/arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/_index|openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers]]
- [[../library/arithmetic_functions/pollack_2016_problems_erdos_sum_divisors_function/_index|pollack_2016_problems_erdos_sum_divisors_function]]
- [[../library/arithmetic_functions/pollack_2016_problems_erdos_sum_divisors_function/theorem_p24|pollack_2016_problems_erdos_sum_divisors_function / theorem_p24]]
- [[../library/number_theory/erdos_1974_remarks_problems_number_theory/_index|erdos_1974_remarks_problems_number_theory]]

<!-- END problem library links -->
