---
name: arithmetic_functions/leanmeanbean_2026_partial_result_erdos_problem_824
desc: |
  An eleven-page write-up of August 2026, with no author line and hosted on
  GitHub, claiming h(x) > x^gamma for every gamma < 13/8 in Problem 824 from
  Pascadi's level 5/8 of distribution for primes with triply-well-factorable
  weights; it settles no instance of the question.
license: unstated
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

# arithmetic_functions/leanmeanbean_2026_partial_result_erdos_problem_824

[[arithmetic_functions/_index|..]]

[[arithmetic_functions/leanmeanbean_2026_partial_result_erdos_problem_824/main_theorem|main_theorem]]: Claims that for every fixed gamma < 13/8 the coprime pairs a < b < x with
sigma(a) = sigma(b) number more than x^gamma for large x, using Pascadi's
level 5/8 of distribution; unrefereed and not verified here.

***

*Partial Result for Erdős Problem #824*, subtitled *A 13/8 lower bound for
coprime equal values of the sum-of-divisors function*, an eleven-page
write-up dated August 2026 that prints no author or affiliation, hosted in
the public GitHub repository `LeanMeanBean/Erdos-824` as
`erdos_824_partial_proof_13_8.pdf`; the PDF's metadata gives the creation
date 28 August 2026. It was submitted to erdosproblems.com's Problem 824
proof-claims tab on 28 August 2026, where the claim is shown as by Cam,
using GPT 5.6 high, with the disclosure that AI supplied the core idea, the
literature search and much of the write-up, all reviewed by a human before
submission. Unrefereed; no arXiv version is known.

**Version.** The copy read for this card is the file at the repository's
first commit, `fbf066d640a1` (28 August 2026), fetched from
<https://raw.githubusercontent.com/LeanMeanBean/Erdos-824/fbf066d640a1/erdos_824_partial_proof_13_8.pdf>,
83,324 bytes; the file at the repository's head, read on 2026-12-05, has the
same size. No notice is printed in the file, and the repository has no
license file (GitHub's repository record, read 2026-12-05); the term is
unstated. No file of this source is held: no license on record permits its
redistribution, and the card cites the edition it names above.

**Digest.** The write-up states one theorem,
[[arithmetic_functions/leanmeanbean_2026_partial_result_erdos_problem_824/main_theorem|main_theorem]]:
for every fixed $\gamma<13/8$, $h(x)>x^\gamma$ for all large $x$, with
squarefree pairs. Its only deep input is
[[additive_bases/pascadi_2025_exponents_distribution_primes_smooth_numbers/theorem_1_3|Pascadi's Theorem 1.3(i)]],
applied with the residue $-1$; the rest is the prime number theorem, the
divisor bound, a Rankin bound for $\log x$-smooth numbers proved in the text,
and counting. It says it makes no claim of priority or novelty.

**Read status.** Claims checked: the theorem and the quoted form of Pascadi's
theorem (p. 2) were compared with Pascadi's arXiv v2, p. 2. The whole proof
(pp. 2--10) was read through step by step once; it is not verified here and
nothing in it is independently reviewed.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0824/_index|Problem 824]]: a
  claimed bound with exponent $13/8$, above the $1.4$ of Pollack and
  Pomerance and below the exponent $2$ the problem asks for, so it settles no
  instance of the question; it also bears on the squarefree variant at the
  same exponent.
