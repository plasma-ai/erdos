---
name: problems/divisors/E0143/claims/2025_02_13_koukoulopoulos_lamzouri_lichtman
title: The Koukoulopoulos, Lamzouri and Lichtman logarithmic-density theorem
desc: |
  Koukoulopoulos, Lamzouri and Lichtman prove that every set $A$ of
  reals above $1$ with $\lvert kx-y\rvert\ge1$ for all distinct
  $x,y\in A$ and positive integers $k$ has
  $\sum_{x\in A,\,x<n}1/x=o(\log n)$.
authors:
- Dimitris Koukoulopoulos
- Youness Lamzouri
- Jared Duker Lichtman
status: accepted
claim: proved
scope: partial
settles: [log_density]
evidence:
- reviewed
published: 2025-02-13
submitted: null
links:
- url: https://arxiv.org/abs/2502.09539
  kind: preprint
  date: 2025-02-13
- url: https://www.erdosproblems.com/143
  kind: discussion
  date: 2026-04-24
created: 2026-10-07T07:09:15Z
updated: 2026-12-22T04:46:47Z
---

***

**Claim.** Let $A\subset(1,\infty)$ be a countably infinite set such that
$\lvert kx-y\rvert\ge1$ for all distinct $x,y\in A$ and all integers
$k\ge1$. Then

$$
\sum_{\substack{x<n\\ x\in A}}\frac{1}{x}=o(\log n),
$$

the second displayed assertion of
[[problems/divisors/E0143/_index|Problem 143]]. This is the contrapositive
of Theorem 1 of the paper on the library card
[[../library/divisors/koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem/_index|koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem]]:
if a discrete set $A$ of positive reals satisfies
$\limsup_{x\to\infty}(\log x)^{-1}\sum_{\alpha\in A\cap[1,x]}1/\alpha>0$,
then for every $\epsilon>0$ there are distinct $\alpha,\beta\in A$ and a
positive integer $n$ with $\lvert n\alpha-\beta\rvert<\epsilon$. The
problem's hypothesis with $k=1$ keeps distinct elements at least $1$ apart,
so $A$ is discrete, and the conclusion with $\epsilon=1$ is exactly what the
hypothesis forbids; the upper logarithmic density of $A$ is therefore $0$.

**Covers.** The $o(\log n)$ assertion for every admissible set. The sum
over $x<n$ lies between zero and the sum over $x\le n$, so the strict
cutoff gives the same limit. This also applies to
[[problems/divisors/E0143/claims/2026_10_02_apicella|Apicella's counterexample]]
to the first assertion. Partial summation separately implies vanishing
lower asymptotic density. The review covers no quantitative rate or
additional density assertion. Besicovitch's primitive sets can have
positive upper asymptotic density.

**Depends on.** Koukoulopoulos, Lamzouri and Lichtman,
[[../library/divisors/koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem/theorem_1|Theorem 1]]
of [arXiv:2502.09539v1](https://arxiv.org/pdf/2502.09539v1), p. 2,
including the use of
[[../library/divisors/koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem/theorem_4_1|Theorem 4.1]]
through Corollary 4.2. The review follows the proof through §11 and
derives the needed outside estimates. No other claim is a premise.

**Proof qualifications.** The reviewer corrected the endpoint and
sieve factors in §§2–3 and derived the graph bounds for rational
vertices and signed valuations. In §8 the printed right sum $S_2$ on
p. 38 can vanish even for a positive edge. Its denominator condition
must be $B^-r'\asymp Y$ by (8.15). The reviewer used actual reduced
tuples to obtain primitive numerators at each fixed denominator and
gave a separate cancellation argument for the enlarged sum. The
printed product bound is **refuted-as-stated**. The corrected bounds
give Proposition 6.2 and hence the estimate required in Proposition
2.15. As the grader notes, Lemma 11.1 gives Proposition 7.14 directly
only for maximal input. Section 8 starts with maximal $G_2$ and
maintains maximality, so this is enough.

**Acceptance.** Plasma AI accepted the written theorem and its
application on 22 December 2026 UTC with these corrections. Part B of
the [[problems/divisors/E0143/claims/evidence/verify/whole_claim/report|independent review]]
returned **refutation-failed** for that argument. A separate
mathematical grader
[[problems/divisors/E0143/claims/evidence/verify/whole_claim/grade|graded part B]]
**PASS** with the maximality qualification. Both readers were GPT-6
in separate fresh contexts. The erdosproblems.com page dated
24 April 2026 credits the $o(\log n)$ result as a partial resolution
and labels the problem OPEN. The source is the 47-page preprint of
13 February 2025. The bibliographic check on 2026-10-07 found no
journal reference.
