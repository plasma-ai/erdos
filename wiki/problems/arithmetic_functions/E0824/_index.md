---
name: problems/arithmetic_functions/E0824
title: Problem 824
desc: |
  The number $h(x)$ of coprime pairs $1\le a<b<x$ with equal divisor
  sums exceeds $x^{2-\varepsilon}$ for each $\varepsilon>0$ and all
  sufficiently large $x$. Yao Xu proves the bound in Lean.
tags:
- Number theory
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:46:47Z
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

**Status.** Yes.
[[problems/arithmetic_functions/E0824/claims/2026_10_14_xu|Yao Xu's Lean proof]]
gives the bound unconditionally. It formalizes Shisheng Li and Zhong
Zhuang's reduction to a count of primes $p$ with no large prime factor
of $p+1$. Xu proves the required count using their adaptation of
OpenAI's weighted dilation graph argument.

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
  [Erdos824/Theorem.lean](https://github.com/cadamcat/equal-divisor-sums-lean4/blob/6280393739de142f3c54160ce7083110ed55f194/Erdos824/Theorem.lean#L17-L19).
  Library
  [[../library/arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/_index|source card]]
  and
  [[../library/arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/erdos_824|divisor-sum theorem]].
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

**Formalization.** Xu's `Erdos824.erdos_824` proves the lower bound
for every positive real $\varepsilon$ and all sufficiently large natural
$x$. The separate Lean proof by
[[problems/arithmetic_functions/E0824/claims/2026_10_07_li_zhuang|Li and Zhuang]]
assumes a supply of primes with smooth successors. The
[formal-conjectures file](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/824.lean),
read on 2026-12-05, states `Erdos824.erdos_824` for natural $x$ in the
reading above, tags it research solved and links Xu's theorem as its
formal proof. Its own proof is `sorry`. The tag follows pull request
7315, merged on 20 October 2026. The same file states
$h(x)/x\to\infty$ as a solved variant and the squarefree variant below as
open.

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

**The cutoff.** Xu counts each increasing pair once. The threshold
may depend on $\varepsilon$. For real $x>1$ take $n=\lceil x\rceil$
and $u=\min(\varepsilon,1)$. For integer $b$, $b<x$ holds exactly
when $b<n$. Applying the theorem at $u$ gives, for all large $x$,

$$
h(x)=h(n)>n^{2-u}\ge x^{2-u}\ge x^{2-\varepsilon}.
$$

Here $2-u>0$, so rounding up works even when $2-\varepsilon<0$.
Together with $h(x)<x^2$, this gives $\log h(x)/\log x\to2$.

**The counting method.** Following an idea of Erdős, Pollack and
Pomerance [PoPo16, §6] proved that the coprime pairs $a<b\le x$ with
$\sigma(a)=\sigma(b)$ number more than $x^{1.4}$ for all large $x$.
This gives $h(x)>(x-1)^{1.4}$ at the strict cutoff. They form products
of distinct primes $p$ for which $p+1$ has only small prime factors.
Few divisor sums are then possible, so many products share a sum.
Since the products are squarefree, dividing a pair by its greatest
common divisor preserves equality of the sums.

Write $P^+(m)$ for the largest prime factor of $m$. If
$y^\theta/(\log y)^{O(1)}$ primes $p\le y^\theta$ have $P^+(p+1)\le y$,
the argument gives $x^{(2-\varepsilon)(1-1/\theta)+o(1)}$ pairs for
every $\varepsilon>0$. Baker and Harman [BaHa98] supply $\theta$
slightly above $3.377$. For fixed nonzero shifts Lichtman states a
bound for every smoothness exponent above $15/(32\sqrt e)=0.2843\ldots$
[Li22, Theorem 1.1]. As Tao noted in the thread [Tao25], it suffices
that for every fixed $\delta>0$ there are $y^{1-o(1)}$ primes $p\le y$
with $P^+(p+1)\le y^\delta$. The search below found no refereed
exponent above $1.4$ for the pair count.

**Approaches to the lower bound.**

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
- Li and Zhuang's Hypothesis $\mathrm A^+$ [LiZh26] requires that for
  each $0<\delta<1/4$ and $\eta>0$, every large real $y$ have at least
  $y^{1-\eta}$ primes $p\le5y$ with $P^+(p+1)\le y^\delta$. Their Theorem
  1.3 derives $h(x)>x^{2-\varepsilon}$ from $\mathrm A^+$, with squarefree
  pairs, by the argument of [PoPo16, §6] with the smoothness exponent sent
  to zero. They report a Lean proof of the bound for natural $x$. Their
  Theorem 1.4 says that if OpenAI's argument for its count of primes with
  $P^+(p-1)\le x^\delta$ [OpenAI26, Theorem 1.2] is correct, the same
  argument rerun for primes $2u-1$ in place of $2u+1$ gives $x^{1-o(1)}$
  primes $p\in(2x-2,5x]$ with $P^+(p+1)\le x^\delta$ for every fixed
  $0<\delta<1/4$, hence $\mathrm A^+$. Li and Zhuang say they checked
  the two sections affected by the sign change. They did not check the
  three sections on transference and shift cancellation. The
  [[problems/arithmetic_functions/E0821/claims/2026_10_06_openai|result on Problem 821]]
  supplies a count for $p-1$. That count alone does not imply
  $\mathrm A^+$.
- Xu [Xu26] ports the conditional argument and proves the required
  estimate for $p+1$ in the same development. He reuses the parts of
  his work on Problem 821 that are independent of the sign and proves
  the estimates that change when $p=2u-1$. This makes the final
  bound unconditional.

**Variants.** The product construction uses squarefree numbers. Xu's
theorem counts all eligible coprime pairs. Its statement covers neither
the squarefree variant nor Weisenberg's unitary-divisor variant.

**Search and coverage.** The status search of 2026-12-05 covered the
erdosproblems.com problem, thread and proof-claims pages saved that day; the
erdosproblems.ai discussion endpoint for the problem (no claims beyond this
corpus's); the arXiv records of [LiZh26] (v1 only) and [Pa25]; web searches
for the problem and for primes with smooth $p+1$; the Semantic Scholar list
of works citing [PoPo16]; the formal-conjectures file; OEIS A401252; and the
GitHub records of [Cam26], [Xu26], Li and Zhuang's repository and Yao Xu's
pull request to the Justin Sun Prize awards repository (open). MathSciNet,
zbMATH Open, Google Scholar and X were not searched. That search covered
[Er59c] p. 172 and the full texts of [LiZh26] and [Cam26]. The proofs
of Theorem 1.3 and of the $13/8$ bound were read step by step without
independent verification. The search checked the claims in [PoPo16, §6],
[OpenAI26] and [Li22] and the statement of [Pa25, Theorem 1.3]. The
[[../library/arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/theorem_1_2|proof of the predecessor count]]
has a separate review under Problem 821.

**Conditional work.** Plasma AI's research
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
is void. Xu's proof supplies its own estimates independently of
those reviews.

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
- [[../library/arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/_index|xu_2026_equal_divisor_sums_lean_4]]
- [[../library/arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/erdos_824|xu_2026_equal_divisor_sums_lean_4 / erdos_824]]
- [[../library/arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/evidence/verify/statement_fidelity/erdos_824/_index|xu_2026_equal_divisor_sums_lean_4 / evidence/verify/statement_fidelity/erdos_824/_index]]
- [[../library/number_theory/erdos_1974_remarks_problems_number_theory/_index|erdos_1974_remarks_problems_number_theory]]

<!-- END problem library links -->
