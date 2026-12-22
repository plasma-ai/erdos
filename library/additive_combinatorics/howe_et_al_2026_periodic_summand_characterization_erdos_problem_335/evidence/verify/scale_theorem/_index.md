---
name: additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/evidence/verify/scale_theorem
desc: |
  The defect in (8.14) of Ackelsberg and Richter, an independent
  proof of Theorem 8.7 and the application to Problem 335.
created: 2026-12-22T05:43:51Z
updated: 2026-12-22T05:43:51Z
---

# additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/evidence/verify/scale_theorem

[[additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/evidence/verify/_index|..]]

[[additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/evidence/verify/scale_theorem/grade|grade]]: PASS for the findings on the printed proof and its replacement
and for the application to the common scales in Problem 335.

[[additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/evidence/verify/scale_theorem/review|review]]: A counterexample to the printed scale ordering, an independent
proof of Theorem 8.7 and a check of its use in Problem 335.

***

## Subject

The [subject](../../assets/scale_theorem/subject.md), frozen
22 December 2026 at 04:58:18 UTC, gives the theorem, the reading
map and the application. The contract was `docs/verification.md`
as read that day. An independent mathematical reviewer (GPT-6)
examined this material separately from the
[whole-claim review](../whole_claim/_index.md). The reviewer reported
no exposure to other verdicts. An independent grader (GPT-6) in
another fresh context found no excluded exposure.

- `ackelsberg-richter.pdf` contained the 37 pages mapped in the
  subject from [arXiv:2604.12864v1](https://arxiv.org/pdf/2604.12864v1),
  including the scale order on p. 45, Definition 8.6 and Theorem 8.7
  on pp. 54–55 and its entire proof on pp. 56–60.
- `tao-higher.pdf` was the
  [preliminary text](https://terrytao.wordpress.com/wp-content/uploads/2012/12/gsm-142-tao7-higher-book-05june2012.pdf)
  of Tao, *Higher Order Fourier Analysis*, §1.2.2, pp. 33–39.
  The review derives the finite variant and interval norm comparison.
  The page of Tao and Vu cited beside (6.2) was unavailable and unused.
- `335-overview.pdf` was the opening notation and formulas
  (1.1)–(1.2) and (4.1)–(4.2) on pp. 1 and 3 of
  [Hexagon 2611.00773v1](https://hexagonmath.org/abs/2611.00773v1).
  `335-scales.md` contained the five passages from the
  [proof notes](https://github.com/Ghuffy1/erdos-335/tree/29e64ce67b4999f76657bb4b51e306076f59e689/paper)
  listed by path and line range in Part II of the review.
  These labels identify the reading extracts. No outside files
  were copied here.

## Printed proof and independent replacement

Part I of the [review](review.md) on 22 December 2026 at 05:05 UTC
returns **proof defective; statement unresolved** by the printed
argument. With $N_s=K_s^+=2^{s^2}$ and
$K_s^-=\lfloor N_s/\log N_s\rfloor$ on a tail, the proposed
scale is asymptotic to $N_s(\log N_s)^{\lambda+\eta-1}$. The
ratio for $(1/4,1)$ over $(1/2,0)$ diverges, contradicting (8.14)
on every subsequence. This defeats the construction. The report
also checks the limit, precision and frequency estimates.

The [grade](grade.md) at 05:08:50 UTC gives **PASS** for the finding
on the printed proof and separately checks an independent proof of
the full statement. It is in Part I of the review under “Three weakest
steps rederived in an independent proof”. With $R=K^+/K^-$ it takes
blocks of lengths comparable to $\lfloor K^-R^q\rfloor$ for rational
$0<q<1$. Countably many pairings and frequency tests admit common
limits. At an irrational $x$ where the energy and every frequency
test have matching one-sided limits, the proof constructs a single
structured function on successive intervals of the positive integers.
It uses bounds

$$
H^\pm=\lfloor K^-R^x(\log R)^{\pm1}\rfloor.
$$

The same subsequence works for **every** $H$ with $H^-/H\to0$ and
$H/H^+\to0$. The proof checks coefficient and frequency constancy,
frequency separation and the mean-zero residual with vanishing
averaged interval $U^2$ norm on the smaller scale $H'=H^-$.

## Application and grade

Part II returns **refutation-failed** and receives **PASS** for the
application with that proof. The common scale dominates prefix and
profile errors and works for both indicators at every fixed positive
integer multiple of the ambient length. Good starts can be shared by
the two orientations with possibly different moduli. Counts at shifted
windows follow from the profile limits. Goodness at the shifted starts
is not inferred.

The whole characterization uses fixed external prefixes under
Theorem 9.1, I–III. A stronger order of quantifiers for other subsets
would require additional input. The supplement examines Theorems 9.9
and 4.7 with (9.5) for this purpose, allowing the trims to depend on
the subset. These cyclic theorems remain external statements. The
supplement stops before classifying the profiles. The
[whole-claim grade](../whole_claim/grade.md) covers the classification
and has its own narrower argument for the scale premise.

## Filing

The subject replaces the internal revision and reading directions
with the UTC time, contract and scope. The outside revision appears
in the link. The theorem, problem and mathematical application are
unchanged. Both records gained page metadata, a title separator and
line wrapping. The report is filed as `review.md`. References to it,
the contract, the subject and the outside revision use the filed paths
or edition links. Display spacing is normalized and the frequency
alternative in Part I's restatement is set inline. The two verdicts,
independent proof, dates and scope are unchanged.
