---
name: diophantine_problems/kamegai_2026_pairwise_coprime_nonrepresentable_integers_two_coprime_bases
desc: |
  Tadayoshi Kamegai claims pairwise coprime families of non-representable
  integers for the three pairs of bases left by Yu and Chen.
license: unstated
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

# diophantine_problems/kamegai_2026_pairwise_coprime_nonrepresentable_integers_two_coprime_bases

[[diophantine_problems/_index|..]]

[[diophantine_problems/kamegai_2026_pairwise_coprime_nonrepresentable_integers_two_coprime_bases/corollary_2|corollary_2]]: Kamegai claims infinitely many pairwise coprime exceptions for every
eligible pair of bases other than $\{2,3\}$.

[[diophantine_problems/kamegai_2026_pairwise_coprime_nonrepresentable_integers_two_coprime_bases/lemma_3|lemma_3]]: Kamegai states a uniqueness lemma for a congruence in a rectangle of
exponents under the size hypothesis $p^r<q^s$.

[[diophantine_problems/kamegai_2026_pairwise_coprime_nonrepresentable_integers_two_coprime_bases/theorem_1|theorem_1]]: Kamegai claims an infinite pairwise coprime family of exceptions prime to
$pq$ for each of $(p,q)=(5,2),(9,2),(5,3)$.

***

Tadayoshi Kamegai, *Pairwise Coprime Nonrepresentable Integers for Two
Coprime Bases*,
[preprint](https://apiros3.github.io/Notes/publication/pairwise-coprime-nonrepresentable-integers.pdf),
dated 8 October 2026. The five-page PDF gives no license terms (read
20 December 2026). No file of this source is held.

[[diophantine_problems/kamegai_2026_pairwise_coprime_nonrepresentable_integers_two_coprime_bases/theorem_1|Theorem 1]]
uses a
[[diophantine_problems/kamegai_2026_pairwise_coprime_nonrepresentable_integers_two_coprime_bases/lemma_3|lemma on low rows]]
to construct new exceptions from small ones.
[[diophantine_problems/kamegai_2026_pairwise_coprime_nonrepresentable_integers_two_coprime_bases/corollary_2|Corollary 2]]
combines this with Yu and Chen's theorem. Section 3 credits GPT-5.6 and
GPT-5.5 with proof assistance and GPT-5.6 with generating the Lean
formalization. It cites
[the Lean source](https://github.com/Apiros3/erdos1110/tree/arxiv-v1)
under the name `arxiv-v1`.

**Read status.** Claims checked against pp. 1–2. The construction on
pp. 2–4 and Section 3 were read. Neither proof nor formalization was
independently verified here.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E1110/_index|Problem 1110]]
  asks for coprime exceptions outside the pair $\{2,3\}$.
