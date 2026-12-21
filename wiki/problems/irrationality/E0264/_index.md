---
name: problems/irrationality/E0264
title: Problem 264
desc: |
  Asks whether $a_n=2^n$ or $a_n=n!$ makes $\sum 1/(a_n+b_n)$ irrational for
  every bounded sequence of nonzero integers $b_n$ with $a_n+b_n\ne0$. The case
  $a_n=2^n$ is answered no.
tags:
- Irrationality
status: open
claim: none
parts: [powers_of_two, factorial]
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:30:28Z
---

# Problem 264

[[problems/irrationality/_index|..]]

[[problems/irrationality/E0264/claims/_index|claims/]]: The 2 claim pages of Problem 264, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $a_n$ be a sequence of positive integers such that for every
bounded sequence of integers $b_n$ (with $a_n+b_n\neq 0$ and $b_n\neq 0$ for all
$n$) the sum

$$
\sum \frac{1}{a_n+b_n}
$$

is irrational. Are $a_n=2^n$ or $a_n=n!$ examples of such a sequence?

**Status.** Open for factorials. For the powers of two the answer is no by
[[problems/irrationality/E0264/claims/2024_11_27_kovac_tao|Kovač and Tao's Corollary 2.6]].
It rules out every strictly increasing sequence with bounded successive
ratios.

**Source.** [erdosproblems.com/264](https://www.erdosproblems.com/264), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #264,
https://www.erdosproblems.com/264.

**References.**

- [Er88c] Erdős, P., On the irrationality of certain series: problems and
  results. New advances in transcendence theory (Durham, 1986) (1988), 102-109.
- [ErGr80] Erdős, P. and Graham, R., Old and new problems and results in
  combinatorial number theory. Monographies de L'Enseignement Mathematique
  (1980).
- [KoTa24] Kovač, V. and Tao T., On several irrationality problems for Ahmes
  series. arXiv:2406.17593 (2024).

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/264.lean).
Skyler Niedzielski's Lean file uses integer perturbations and includes
Kovač and Tao's criterion.

## Current assessment

The powers-of-two part is answered no by Kovač and Tao's Corollary 2.6,
published in Acta Math. Hungar. 175 (2025) and recorded on its claim page; the
corpus has checked the statement against the paper and has not independently
reviewed the proof. The factorial question remains open in the sources
cited here, including the erdosproblems.com record, the Kovač–Tao paper
and the Lean files on the claim pages. The files were not replayed here.
Theorem 2.4's factorial-like denominators do not supply the bounded
perturbations required by the question.

## Known Results

Kovač and Tao's Corollary 2.6 answers the powers-of-two case negatively:
there is a bounded nonzero integer perturbation for which the reciprocal
series is rational. The result is recorded on
[[problems/irrationality/E0264/claims/2024_11_27_kovac_tao|their accepted partial claim page]],
and an independent Lean proof of the same answer by Aristotle, posted by Boris
Alexeev, on
[[problems/irrationality/E0264/claims/2025_12_18_alexeev|its own pending claim page]].
[[../library/number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_264_parts_i|Niedzielski's proof]]
uses the first term in the tail to obtain the lower bound $1/4$ needed
for an application of Theorem 2.5.

Kovač and Tao's Theorem 2.4 allows a rational sum with denominators
asymptotic to $n!$, but the perturbations it constructs are not bounded,
so it does not answer the factorial case. See
[[../library/irrationality/kovac_2024_several_irrationality_problems_ahmes_series/_index|Kovač–Tao]].

## Scope of the irrationality criterion

The negative criterion in
[[../library/irrationality/kovac_2024_several_irrationality_problems_ahmes_series/_index|Kovač–Tao's
Theorem 2.5]] applies to $a_n=2^n$, since $a_n^2\sum_{k>n}a_k^{-2}=1/3$. Its
proof and geometric example were read, with the earlier lemma dependency not
independently audited. This preserves the recorded negative answer for that
sequence.

For the exact factorial sequence, however,

$$
0<(n!)^2\sum_{k>n}\frac1{(k!)^2}
 \le\sum_{j\ge1}(n+1)^{-2j}
 =\frac1{(n+1)^2-1}\longrightarrow0.
$$

The same criterion therefore fails, as does bounded successive ratio. A
sequence asymptotic to $n!$ need not differ from it by a bounded additive
amount, and an existential nearby sequence is not the exact factorial sequence.
These elementary distinctions leave all bounded nonzero signed perturbations
unresolved. The special perturbation $-1$, with the initial denominator
repaired, already includes [[problems/irrationality/E0068/_index|Problem 68]];
no factorial irrationality proof follows here.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/irrationality/borwein_1991_irrationality_1_qn_r/_index|borwein_1991_irrationality_1_qn_r]]
- [[../library/irrationality/borwein_1991_irrationality_1_qn_r/theorem_4|borwein_1991_irrationality_1_qn_r / theorem_4]]
- [[../library/irrationality/borwein_1992_irrationality_certain_series/_index|borwein_1992_irrationality_certain_series]]
- [[../library/irrationality/borwein_1992_irrationality_certain_series/theorem_1|borwein_1992_irrationality_certain_series / theorem_1]]
- [[../library/irrationality/erdos_1988_irrationality_certain_series_problems_results/_index|erdos_1988_irrationality_certain_series_problems_results]]
- [[../library/irrationality/kovac_2024_several_irrationality_problems_ahmes_series/_index|kovac_2024_several_irrationality_problems_ahmes_series]]
- [[../library/number_theory/niedzielski_2026_formal_conjectures_proofs/_index|niedzielski_2026_formal_conjectures_proofs]]
- [[../library/number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_264_parts_i|niedzielski_2026_formal_conjectures_proofs / erdos_264_parts_i]]
- [[../library/number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_264_variants_ko_tao_neg|niedzielski_2026_formal_conjectures_proofs / erdos_264_variants_ko_tao_neg]]

<!-- END problem library links -->
