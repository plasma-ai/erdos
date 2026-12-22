---
name: problems/unit_fractions/E0306/claims/evidence/verify/whole_claim
desc: |
  Review of Li's written proof of Problem 306 and its prime estimates.
created: 2026-12-22T03:34:02Z
updated: 2026-12-22T03:39:02Z
---

# problems/unit_fractions/E0306/claims/evidence/verify/whole_claim

[[problems/unit_fractions/E0306/claims/evidence/verify/_index|..]]

[[problems/unit_fractions/E0306/claims/evidence/verify/whole_claim/grade|grade]]: The grade of PASS accepts the refutation-failed verdict for Problem 306.
The necessity of squarefreeness concerns the reduced denominator.

[[problems/unit_fractions/E0306/claims/evidence/verify/whole_claim/report|report]]: The reviewer found no gap in Li's written proof of Problem 306 on
22 December 2026 UTC. The verdict was refutation-failed.

***

## Review inputs

The [subject record](../../assets/whole_claim/subject.md) preserves the
passages of the problem and claim pages read at the freeze on 22 December
2026 at 03:23:59 UTC. It identifies the passages of Shisheng Li's
[September preprint](https://arxiv.org/abs/2609.32140v1) by line in
`erdos306.tex` and restates the mathematics in place of the TeX.
The original subject included five images of formulas from Erdős,
Chvátal and Ramanujan. Their statements and source locators appear
under Prime Bounds in Lemma 2.1 in place of the images. The contract was
[verification.md](../../../../../../../../docs/verification.md) as read
on 22 December 2026 UTC.

The reviewer and grader worked in separate fresh contexts. The reviewer
reported no excluded exposure and the grader found no contamination or
defect in the assignment. The grade of **PASS** accepts the reviewer's
**refutation-failed** verdict for the whole written proof. Neither
reader audited a Lean development.

## Source checks

Separately, Plasma AI compared the supplied passages with Li's arXiv
source and checked the five displays on the pages cited in the subject
record. Erdős (3) bounds a product over primes above $10$. The full
product bound of Lemma 2.1 follows by induction from Erdős (1) and is in
Chvátal (7). Ramanujan (14) and (17) give the logarithmic weight and
the prime count bounds on $(x/2,x]$ for $x>300$. The review also derives
the needed estimates from binomial coefficients.

## Filing

The report and grade have page metadata, a separator below each title
and line wrapping. Equation numbers identify the five images in place
of their filenames. The grade links to the subject record and the
repository copy of the contract. No mathematical check or verdict changed.

The problem's Formulation specifies that squarefreeness is necessary
for the reduced denominator and that $b=1$ gives positive integers.
The Statement and the reviewed Claim and Route are unchanged. The
additional account of the proof on the claim page follows the paper
and the review.
