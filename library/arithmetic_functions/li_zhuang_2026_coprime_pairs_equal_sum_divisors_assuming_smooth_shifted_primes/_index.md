---
name: arithmetic_functions/li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes
desc: |
  A four-page preprint deriving h(x) > x^(2-epsilon) for Problem 824 from a
  hypothesis A+ on primes p with p+1 free of large prime factors, with a Lean
  proof of that implication, and arguing that OpenAI's weighted-dilation
  manuscript, rerun with a change of sign, supplies A+.
license: CC-BY-4.0
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

# arithmetic_functions/li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes

[[arithmetic_functions/_index|..]]

[[arithmetic_functions/li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes/theorem_1_3|theorem_1_3]]: If for every fixed 0 < delta < 1/4 there are y^(1-o(1)) primes p <= 5y with
p+1 free of prime factors above y^delta, then h(x) > x^(2-epsilon) for every
epsilon > 0 and all large x, with squarefree coprime pairs.

[[arithmetic_functions/li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes/theorem_1_4|theorem_1_4]]: Assuming that OpenAI's argument for its count of primes with smooth p-1 is
correct, the same argument rerun for primes 2u-1 gives x^(1-o(1)) primes p
in (2x-2, 5x] with P^+(p+1) <= x^delta for every fixed 0 < delta < 1/4.

***

Shisheng Li and Zhong Zhuang, *Coprime pairs with equal sum of divisors,
assuming smooth shifted primes*, arXiv:2610.15674v1 (11 October 2026), 4
pages, MSC 11N25, 11A25; the PDF prints "Date: Draft, 11 October 2026". The
arXiv record names the Creative Commons Attribution 4.0 license
(<https://arxiv.org/abs/2610.15674>, read 2026-12-05, when v1 was the only
version). No file of this source is held here; the card cites the edition it
names above. Earlier drafts of 7 and 11 October 2026 in the authors'
repository `daizisheng/erdos-824`, with the Lean code, are recorded on
[[../wiki/problems/arithmetic_functions/E0824/claims/2026_10_07_li_zhuang|the claim page]].

**Digest.** Section 1 (pp. 1--2) recalls that $h(x)<x^2$ trivially, that
Pollack and Pomerance proved $h(x)>x^{1.4}$, and that their argument, after
an idea of Erdős, gives $x^{(2-\varepsilon)(1-1/\theta)+o(1)}$ coprime pairs
whenever $y^\theta/(\log y)^{O(1)}$ primes $p\le y^\theta$ have
$P^+(p+1)\le y$; it cites a forum claim of $x^{13/8-o(1)}$ by a different
route and Lichtman's exponent $15/(32\sqrt e)$ for fixed shifts. Definition
1.2 states Hypothesis $\mathrm A^+$,
[[arithmetic_functions/li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes/theorem_1_3|Theorem 1.3]]
derives the problem's bound from it, and
[[arithmetic_functions/li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes/theorem_1_4|Theorem 1.4]]
derives $\mathrm A^+$ from the argument of OpenAI's manuscript, assumed
correct; Corollary 1.5 concludes $h(x)=x^{2-o(1)}$ if that argument is
correct. Section 2 (p. 2) describes the change of sign, Section 3 (pp. 2--3)
proves Theorem 1.3, Section 4 (pp. 3--4) records the Lean formalization of
its lower bound for natural $x$ (not of the squarefree addendum), and
Section 5 (p. 4) says the authors rechecked Sections 6--7 of the manuscript
for the sign and did not verify its Sections 3--5. The acknowledgments say
that AI tools were used extensively, that the project owner reports ChatGPT
produced the Lean formalization, which has had no human mathematical review,
and that the manuscript relied on is itself AI-generated. Section 4 calls
the Lean hypothesis "Theorem 1.2"; it is Definition 1.2.

**Read status.** The whole of v1 was read. Claims checked for Definition 1.2
and Theorems 1.3 and 1.4; the proof of Theorem 1.3 (Section 3) was read step
by step; Section 2 was read as written, without checking the manuscript it
modifies. Nothing here is independently reviewed, and the Lean code was not
built.

## Results

- [[arithmetic_functions/li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes/theorem_1_3|Theorem 1.3]]
  (p. 1): $\mathrm A^+$ implies $h(x)>x^{2-\varepsilon}$ for every
  $\varepsilon>0$ and all large $x$, with squarefree pairs.
- [[arithmetic_functions/li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes/theorem_1_4|Theorem 1.4]]
  (p. 2): if the manuscript's argument is correct, its rerun for primes
  $2u-1$ gives $\mathrm A^+$.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0824/_index|Problem 824]]:
  the problem's question answered yes, conditionally on the correctness of
  the argument of
  [[arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/_index|OpenAI's manuscript]];
  recorded on
  [[../wiki/problems/arithmetic_functions/E0824/claims/2026_10_07_li_zhuang|Li and Zhuang's claim page]],
  and formalized without hypothesis in the development recorded on
  [[../wiki/problems/arithmetic_functions/E0824/claims/2026_10_14_xu|Yao Xu's claim page]].
