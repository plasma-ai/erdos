---
name: additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/evidence/verify/whole_claim
desc: |
  The periodic form of the characterization, both packing tests and
  the application to Problem 335 at the stated external reading depth.
created: 2026-12-22T05:43:51Z
updated: 2026-12-22T05:43:51Z
---

# additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/evidence/verify/whole_claim

[[additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/evidence/verify/_index|..]]

[[additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/evidence/verify/whole_claim/grade|grade]]: PASS for the review of the periodic form of the criterion,
with a separate argument for the scale premise in this application.

[[additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/evidence/verify/whole_claim/review|review]]: The independent written review of the full characterization,
both exact tests and the application to Problem 335.

***

## Subject

The [frozen subject](../../assets/whole_claim/subject.md) of
22 December 2026 at 04:37:38 UTC gives the Statement of
[[../wiki/problems/additive_combinatorics/E0335/_index|Problem 335]]
and the mathematical part of the
[[../wiki/problems/additive_combinatorics/E0335/claims/2026_11_12_howe_huffman_kohlmeyer_kruer|claim of Howe, Huffman, Kohlmeyer and Kruer]].
The contract was `docs/verification.md` as read that day.
The [written proof](https://github.com/Ghuffy1/erdos-335/tree/29e64ce67b4999f76657bb4b51e306076f59e689/paper)
is the version submitted on 12 November. Under `paper/notes/` the
target is `FULL_CANDIDATE_PERIODIC_FORM_20261111T0010Z.md`.
The earlier `FULL_CANDIDATE_20261110T2357Z.md` permits a different
description. The [review](review.md) lists the other eleven notes.
The reading also included `paper/gluing-details.md`. Copies excluded
status, review and finite diagnostic commentary.

## External premises

These file names identify extracts of the listed editions. Page
numbers refer to the originals. No copies of the outside notes or
reading extracts are filed here. The review's section on premises
gives the statements and specializations. The following checks are
at statement depth except for the separate proof of Theorem 8.7.

- `ackelsberg-richter.pdf` was pp. 1–6, 54–56, 61–63 and 107–108
  of [[additive_combinatorics/ackelsberg_2026_inverse_theorem_sumsets_sets_positive_density/_index|Ackelsberg and Richter]],
  [arXiv:2604.12864v1](https://arxiv.org/pdf/2604.12864v1).
  Theorem 1.3 supplies only the lower-density or ultimate-periodicity
  alternative. Its printed identity repeats $A+H$ and is unused.
  Theorem 1.4 supplies the arc conclusion for the positive rescaled
  sections. Definition 8.6 and Theorem 8.7 give the intermediate
  scales. Theorem 9.1, I–III, gives cyclic comparisons for the fixed
  prefixes. Theorem 1.1, Example 1.6 and Proposition 15.1 provide
  context and examples.
- `griesmer-compact.pdf` was pp. 1–4 of Griesmer,
  [arXiv:1112.6403v3](https://arxiv.org/pdf/1112.6403v3).
  Proposition 1.1 and Theorem 1.3 concern strict deficiency and
  equality of inner sum measure in the compact group argument.
- `griesmer-loeb.pdf` was pp. 1–7, 24–26 and 32–33 of Griesmer,
  [arXiv:1807.01694v3](https://arxiv.org/pdf/1807.01694v3).
  Proposition 10.2, Remark 10.3, Corollary 10.4 and Lemma 10.14
  enter the passage from finite cyclic windows to Loeb measure and
  back to actual residues. The subject supplies finite Kneser in
  stabilizer form.

## Review and grade

An independent mathematical reviewer (GPT-6) on 22 December 2026 at
04:54 UTC returned **refutation-failed**. A distinct independent
grader (GPT-6) gave a [grade of PASS](grade.md) at 04:57:49 UTC.
Both worked in fresh contexts. The reviewer reported no excluded
exposure and the grader found none. The judgment includes both
directions, the transition to one fixed periodic pattern, the
boundary, both exact tests and the application to the full question.

The review flags (8.14) on p. 56 of Ackelsberg and Richter. The
grade gives a separate derivation for rapidly growing prefixes.
The project owner's authorization for graded written proofs is
applied here with the
[supplementary record](../scale_theorem/_index.md), which proves
the entire scale statement independently. There is no reliance on
the printed ordering or on choosing an arbitrary subset after the
good starts are known. The review excludes Lean and any claim of
a finite decision procedure.

## Filing

The subject replaces the internal revision and reading directions
with the UTC time, contract and scope, and links the public notes.
The problem and claim extracts are unchanged. The current pages
state the same mathematical answer directly and add the proof
outline, the scale issue and the two review records. The result page
is an editorial account of the reviewed criterion.

The report is filed as `review.md`. Both records gained page metadata,
a title separator, line wrapping and house math delimiters. Bullet
markers were normalized. References to the report, frozen subject,
contract and outside readings use the filed paths or edition links.
The mathematical text, dates, exclusions and verdicts are unchanged.
