---
name: problems/unit_fractions/E0327/claims/2026_07_29_della_pietra
title: "Della Pietra: a positive-density gain over the odd numbers"
desc: |
  Donald Della Pietra beats the odd numbers by a positive proportion
  of $N$ for the first condition and recovers Sawin's linear lower
  bound for the second. Both hold for every sufficiently large $N$.
authors:
- Donald Della Pietra
status: accepted
claim: answered
scope: full
evidence:
- reviewed
published: 2026-07-29
submitted: 2026-07-29
links:
- url: https://www.erdosproblems.com/forum/thread/327/proof-claims#proof-claim-168
  kind: discussion
  date: 2026-07-29
- url: https://github.com/donalddellapietra/erdos-327-proof/releases/download/proof-claim-v1/erdos-327-positive-density-della-pietra-v1.pdf
  kind: preprint
  date: 2026-07-29
- url: https://github.com/donalddellapietra/erdos-327-proof/blob/a7201442f71af90a8e7b930f993c8eec69f685cf/erdos-327-positive-density-della-pietra.pdf
  kind: preprint
  date: 2026-07-30
- url: https://github.com/donalddellapietra/erdos-327-proof/blob/a7201442f71af90a8e7b930f993c8eec69f685cf/variants/erdos-327-variants-della-pietra.pdf
  kind: preprint
  date: 2026-07-30
- url: https://github.com/donalddellapietra/erdos-327-proof/releases/download/proof-claim-v1/erdos-327-lean-formalization-v1.zip
  kind: formalization
  date: 2026-07-29
- url: https://github.com/donalddellapietra/erdos-327-proof/tree/5c6db2f53668edd621ec75d48821113345565ede
  kind: code
  date: 2026-07-29
created: 2026-10-07T08:27:02Z
updated: 2026-12-22T05:01:40Z
---

***

**Claim.** Let $f_k(N)$ be the largest size of a subset of
$\{1,\ldots,N\}$ in which $a+b\nmid kab$ for all distinct members
$a,b$. Donald Della Pietra proves that some absolute constants
$\varepsilon,c>0$ satisfy

$$
f_1(N)\ge(1/2+\varepsilon)N,\qquad f_2(N)\ge cN
$$

for all sufficiently large integers $N$. The first answer to
[[problems/unit_fractions/E0327/_index|Problem 327]] is yes. The second is no.

**Submission note.** Posted to erdosproblems.com as a proof claim by Donald
Della Pietra (account dondellapietra) on 29 July 2026, giving "GPT 5.6 Sol" as
the AI used:

> We prove that for some absolute $\varepsilon>0$ and every sufficiently large
> $N$ there is $A\subseteq{1,\dots,N}$ with $|A|\ge(1/2+\varepsilon)N$ and
> $a+b\nmid ab$ for distinct $a,b\in A$. We add to almost all odd integers the
> doubles of a positive-density $2$-admissible set ordered by $\Omega$. Centered
> prime-factor budgets and a three-linear-form upper sieve show that the
> mixed-conflict loss is smaller than the even gain. We also recover Sawin’s
> result for $a+b\nmid 2ab$. Notes: This gives a positive answer to the first
> question in Erdős Problem 327 by improving the density $1/2$ supplied by the
> odd integers. Sawin’s result answers the second question; the manuscript also
> gives an independent proof of that conclusion and formalizes it. The complete
> combined Lean theorem is
> Erdos327.Analytic.erdos327FullConclusion_unconditional. The pinned Lean
> 4/Mathlib development builds successfully and contains no sorry, admit,
> project-local axioms, opaque theorem interfaces, or unsafe declarations. Its
> three public theorems use only the standard axioms propext, Classical.choice,
> and Quot.sound. The versioned release also contains the complete source,
> numerical verifier, and recorded certificate. This problem was solved using
> GPT 5.6 Sol.

**Covers.** The first bound gives at least $\varepsilon N-1/2$
more members than the $\lceil N/2\rceil$ odd integers. This is a
comparison of sizes. The second bound rules out $f_2(N)=o(N)$ and
recovers the conclusion previously claimed in
[[problems/unit_fractions/E0327/claims/2026_07_16_sawin|Will Sawin's preprint]].
The sets can depend on $N$. Neither bound asserts a single infinite
set of positive density or determines the optimal constant.

**Depends on.** In the revision of 30 July 2026,
[[../library/unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/corollary_4_3|Corollary 4.3]]
proves the second bound. The proof gives a set in $[N/2,N]$ free
of small prime factors and with controlled counts of larger ones.
[[../library/unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/theorem_1_2|Theorem 1.2]]
uses these properties to add its doubles to enough odd integers
to beat $N$ by a positive proportion in $[1,2N]$.
[[../library/unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/theorem_1_1|Theorem 1.1]]
then gives the first bound for both parities of the endpoint.
The argument follows Sawin's ordering of pairs but derives its own
estimates.

**Analytic inputs.** The review checks a direct derivation of
Proposition 2.1 in place of the book citation. For
[[../library/unit_fractions/breteche_tenenbaum_2024_mean_values_arithmetic_functions_application_sums_powers/theorem_3_1|de la Bretèche and Tenenbaum's Theorem 3.1]]
it checks the statement and hypotheses in arXiv:2403.19320v6 and
their application to the actual boxes. It also proves the needed
bounds by a second sieve argument. The proof of that external theorem
was outside scope.

**Acceptance.** Plasma AI accepted both written answers on
22 December 2026 UTC under the project owner's authorization for
independently reviewed written proofs. An independent mathematical
reviewer (GPT-6) reported
[[../library/unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/evidence/verify/whole_claim/review|refutation-failed for each answer]].
A distinct mathematical grader (GPT-6) gave each verdict a
[[../library/unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/evidence/verify/whole_claim/grade|grade of PASS]].
Both worked in fresh contexts. The
[[../library/unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/evidence/verify/whole_claim/_index|review record]]
identifies the mathematical text, the two errata on p. 14 and the
independent exact calculation of the five strict margins in Table 1.

The second erratum gives an incorrect reason for weakening (14).
In the mixed coordinates $x=2u+w>w$, so $w$ cannot have a prime
factor above $x$. The stronger equality holds and implies the
inequality used. The review also checks that the lower block cutoff
is imposed before the ranges are enlarged. The calculations in the
author's supplement were read as text. The review relies on its
own arithmetic and analytic checks.

**Dating and credits.** The first release of 29 July 2026 has
14 pages. Della Pietra announced work on the full problem in a
comment under Sawin's claim before submitting his own that day.
The [[../library/unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/_index|15-page revision]]
of 30 July retains Theorem 1.1 on p. 1 and
gives Corollary 4.3 on p. 8. On p. 14 Della Pietra credits AI
assistance with data analysis, searches, proof audits, reconstruction
of estimates, formalization and proofreading. He attributes the
strategy, parameter choice, argument and manuscript to himself.

**Formalization.** The author reports a Lean 4.33.0-rc1 build with
Mathlib for the first release. Section 8 names
`Erdos327.Analytic.erdos327FullConclusion_unconditional` and
reports only `propext`, `Classical.choice` and `Quot.sound` for the
three public declarations. Page 14 says the Lean development was
not rebuilt for the revision. The written review excludes that
development, the first edition and the companion manuscript on
other multipliers.

**Search scope.** The 17 September 2026 search covered the problem
page, discussion and proof claims, the community database, Formal
Conjectures, the arXiv listings and abstract searches, Semantic
Scholar citations of Sawin's preprint, the OEIS and GitHub records.
It included the sources listed on the problem page. It found no
refereed answer and omitted MathSciNet, zbMATH, Google Scholar and X.
