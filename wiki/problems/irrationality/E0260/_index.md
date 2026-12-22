---
name: problems/irrationality/E0260
title: Problem 260
desc: |
  Han Wang proves that $\sum_n a_n/2^{a_n}$ is irrational for every
  strictly increasing sequence of positive integers with $a_n/n\to\infty$.
tags:
- Irrationality
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T05:01:40Z
---

# Problem 260

[[problems/irrationality/_index|..]]

[[problems/irrationality/E0260/claims/_index|claims/]]: The 2 claim pages of Problem 260, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $a_1<a_2<\cdots$ be an increasing sequence such that
$a_n/n\to \infty$. Is the sum

$$
\sum_n \frac{a_n}{2^{a_n}}
$$

irrational?

**Statement (modified).** Let $a_1<a_2<\cdots$ be an increasing sequence
of positive integers such that $a_n/n\to \infty$. Is the sum

$$
\sum_n \frac{a_n}{2^{a_n}}
$$

irrational?

**Notes.** The erdosproblems.com wording omits the domain. Erdős works
with integers in
[[../library/irrationality/erdos_1981_sur_l_irrationalite_d_une_certaine/conjecture_p765|his 1981 note]],
p. 765.
Wang specifies positive integers in [Wa26], §1, p. 2. For a strictly
increasing integer sequence one may discard finitely many nonpositive
terms. This changes the sum by a rational number and preserves the
growth hypothesis.

For arbitrary real entries the answer would be no. As the
[[problems/irrationality/E0260/claims/evidence/verify/whole_claim/report|review]]
observes, choose $a_n>2$ so that

$$
a_n2^{-a_n}=2^{-(n+1)^2}-2^{-(n+2)^2}.
$$

The right side is positive and strictly decreasing to zero. Since
$x2^{-x}$ decreases continuously to zero for $x\ge2$, this defines
a strictly increasing sequence with $a_n>(n+1)^2$. The sum telescopes
to $1/16$.

**Status.** Yes for positive integers. In
[[problems/irrationality/E0260/claims/2026_06_23_wang_grau_ribas|Han Wang's proof]],
a rational sum would force the sequence to occupy a fixed positive
proportion of $(2^L,2^{L+1}]$ for every sufficiently large positive
integer $L$. The growth hypothesis rules this out.

**Source.** [erdosproblems.com/260](https://www.erdosproblems.com/260), accessed
2026-09-04, when its label was OPEN (last edited 2026-02-01).
Cite as: T. F. Bloom, Erdős Problem #260,
https://www.erdosproblems.com/260.

**References.**

- [Er81l] Erdős, Paul, Sur l'irrationalité d'une certaine série. C. R. Acad.
  Sci. Paris Sér. I Math. 292 (1981), no. 17, 765-768.
- [ErGr80] Erdős, P. and Graham, R. L.,
  [[../library/number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|Old and new problems and results in combinatorial number theory]].
  Monographies de L'Enseignement Mathématique 28, Université de Genève,
  Geneva, 1980; p. 62.
- [Va99] Various, Some of Paul's favorite problems. Booklet produced for the
  conference "Paul Erdős and his mathematics", Budapest, July 1999 (1999).
- [Wa26] Wang, Han, *Positive dyadic density for rational weighted binary
  expansions*, [arXiv:2606.24972v3](https://arxiv.org/pdf/2606.24972v3),
  17 July 2026, Theorem 1.1 and Corollary 1.2, pp. 2–3.

**Formalization.** The
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/fdd4ea2ba50f2282c67638611ed68034aa54980c/FormalConjectures/ErdosProblems/260.lean)
links Wang's Lean development. The proof used here is the written one.

## Current assessment

The integer question has a positive answer by
[[../library/irrationality/wang_2026_positive_dyadic_density_rational_weighted_binary/corollary_1_2|Corollary 1.2]]
of [Wa26].
For an infinite set $S$ of positive integers, write
$A_S(x)=\#(S\cap[1,x])$. Wang and José María Grau Ribas first stated
the density bound. Wang proves it in
[[../library/irrationality/wang_2026_positive_dyadic_density_rational_weighted_binary/theorem_1_1|Theorem 1.1]]
of [Wa26].
If $\sum_{a\in S}a2^{-a}$ is rational with reduced denominator $Q$,
then for some $c_Q>0$ depending only on $Q$,

$$
A_S(2X)-A_S(X)\ge c_QX
$$

for every sufficiently large $X=2^L$, $L$ a positive integer.
Rationality makes the scaled tails positive integers. A sparse block
would force a large total excess of the spans of overlapping gap
windows over a threshold. Counting the possible tail values for
repeated gap patterns gives a contradictory upper bound after
integrating over the threshold.

Take $S=\{a_1,a_2,\ldots\}$. For $x\ge a_1$ put $n=A_S(x)$. Then
$A_S(x)/x\le n/a_n\to0$, so $(X,2X]$ contains at most $A_S(2X)=o(X)$
terms. This contradicts the density bound without any condition on
individual gaps.

[[problems/irrationality/E0260/claims/1981_05_11_erdos|Erdős's 1981 theorem]]
proves the earlier special case $a_{n+1}-a_n\to\infty$, which implies
$a_n/n\to\infty$ by averaging the gaps. The
erdosproblems.com remarks also credit the same note with the case
$a_n\gg n\sqrt{\log n\log\log n}$; the note does not contain that condition and
says only that the case $a_n>cn\log n$ was known before (its reference [2]). The
condition is printed in [ErGr80], p. 62, one of the erdosproblems.com source
keys for this problem: Erdős and Graham write that the sum "is known to be
irrational under the stronger hypothesis that $a_n>cn\sqrt{\log n\log\log n}$",
without a proof or a reference, and in the same paragraph that the case
$a_{n+1}-a_n\to\infty$ "can be shown". The erdosproblems.com attribution of the
condition to [Er81l] is mistaken, but the condition has a printed source.

The density theorem leaves open whether a rational sum is possible
with unbounded consecutive gaps. The
[[problems/irrationality/E0260/claims/2026_06_23_wang_grau_ribas|claim page]]
records the proof coverage and the objection to the first version.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/diophantine_problems/borwein_1990_questions_erdos_graham_numbers_form_sum_g_n_2_g_n/_index|borwein_1990_questions_erdos_graham_numbers_form_sum_g_n_2_g_n]]
- [[../library/diophantine_problems/borwein_1990_questions_erdos_graham_numbers_form_sum_g_n_2_g_n/corollary_2|borwein_1990_questions_erdos_graham_numbers_form_sum_g_n_2_g_n / corollary_2]]
- [[../library/diophantine_problems/borwein_1990_questions_erdos_graham_numbers_form_sum_g_n_2_g_n/proposition_6|borwein_1990_questions_erdos_graham_numbers_form_sum_g_n_2_g_n / proposition_6]]
- [[../library/irrationality/erdos_1976_problems_results_irrationality_sum_infinite_series/_index|erdos_1976_problems_results_irrationality_sum_infinite_series]]
- [[../library/irrationality/erdos_1976_problems_results_irrationality_sum_infinite_series/question_p2|erdos_1976_problems_results_irrationality_sum_infinite_series / question_p2]]
- [[../library/irrationality/erdos_1981_sur_l_irrationalite_d_une_certaine/_index|erdos_1981_sur_l_irrationalite_d_une_certaine]]
- [[../library/irrationality/erdos_1981_sur_l_irrationalite_d_une_certaine/conjecture_p765|erdos_1981_sur_l_irrationalite_d_une_certaine / conjecture_p765]]
- [[../library/irrationality/erdos_1981_sur_l_irrationalite_d_une_certaine/theorem_p765|erdos_1981_sur_l_irrationalite_d_une_certaine / theorem_p765]]
- [[../library/irrationality/wang_2026_positive_dyadic_density_rational_weighted_binary/_index|wang_2026_positive_dyadic_density_rational_weighted_binary]]
- [[../library/irrationality/wang_2026_positive_dyadic_density_rational_weighted_binary/corollary_1_2|wang_2026_positive_dyadic_density_rational_weighted_binary / corollary_1_2]]
- [[../library/irrationality/wang_2026_positive_dyadic_density_rational_weighted_binary/theorem_1_1|wang_2026_positive_dyadic_density_rational_weighted_binary / theorem_1_1]]

<!-- END problem library links -->
