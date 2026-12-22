---
name: problems/integer_sequences/E0768/claims/evidence/verify/whole_claim
desc: |
  Review of Li's written proof of the Sylow divisor asymptotic.
created: 2026-12-22T04:34:10Z
updated: 2026-12-22T04:46:47Z
---

# problems/integer_sequences/E0768/claims/evidence/verify/whole_claim

[[problems/integer_sequences/E0768/claims/evidence/verify/_index|..]]

[[problems/integer_sequences/E0768/claims/evidence/verify/whole_claim/grade|grade]]: PASS on 22 December 2026 for the refutation-failed verdict on Li's written
proof. The grade excludes stronger intermediate assertions.

[[problems/integer_sequences/E0768/claims/evidence/verify/whole_claim/report|report]]: The review on 22 December 2026 returned refutation-failed for Li's Theorem
1.1 and the full answer to Problem 768 with local corrections.

***

## Review inputs

The [frozen extracts and source locators](../../assets/whole_claim/subject.md)
identify `subject.md`, frozen at 04:22:45 UTC on 22 December 2026.
The contract `verification.md` was `docs/verification.md` as read
that day. Both readers examined Li's written proof in
[arXiv:2606.24872v2](https://arxiv.org/pdf/2606.24872v2), including
the two counts and the limit. The grader also read the [report](report.md).
The names `li.pdf`, `johnston-yang.pdf`, `bombieri-davenport.pdf`
and `sieve.pdf` designate excerpts of the editions listed in the
extracts. The excerpts are not held here.

Johnston and Yang's Corollary 1.3 supplies the prime-counting estimate.
Bombieri and Davenport (3) gives an additive estimate. The reviewer
derived the multiplicative inequality and also gave a direct argument
for a sufficient additive bound. Theorem 2.3 on p. 6 of
[[../library/arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/_index|OpenAI's paper on totient fibers]]
served only as a cross-check. The readers checked the statements and
applications. The proofs of the outside results, Li's [7] and [10],
version 1 and the formalizations were outside the review.

## Verdict

The independent mathematical reviewer (GPT-6) reported
**refutation-failed** for Theorem 1.1 and its application to the
Statement. The distinct mathematical grader (GPT-6) gave the report
a [grade](grade.md) of **PASS**. They worked in separate fresh
contexts and disclosed no excluded exposure. The grader found no
contamination from the historical context in Li's introduction.

The verdict includes the corrections to intermediate estimates in
the report. In particular, (6.7) is used only for quotients at most
the cutoff, (7.2) is a lower bound and Lemma 8.2 needs only upper
estimates for the counts. The Statement and mathematical Claim agree
with the frozen extracts. The theorem and its hypotheses are unchanged.

## Filing

The subject omits the internal revision and handling instructions.
Its problem and claim extracts retain their wording. The proof and
premise directions are restated as edition and page locators with
the supplied coverage. The report and grade gained page metadata,
title separators and line wrapping, including list indentation and
spacing around displays. The grade omits two adjectives describing
circulation. No mathematical text, date, scope or verdict changed.
