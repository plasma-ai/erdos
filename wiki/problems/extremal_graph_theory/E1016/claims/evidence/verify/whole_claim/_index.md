---
name: problems/extremal_graph_theory/E1016/claims/evidence/verify/whole_claim
desc: |
  Review of KNT's written proof of both bounds in Problem 1016.
created: 2026-12-22T03:58:27Z
updated: 2026-12-22T04:15:20Z
---

# problems/extremal_graph_theory/E1016/claims/evidence/verify/whole_claim

[[problems/extremal_graph_theory/E1016/claims/evidence/verify/_index|..]]

[[problems/extremal_graph_theory/E1016/claims/evidence/verify/whole_claim/grade|grade]]: The grader gave the review a PASS for both bounds, the forest estimate
and the consequences for Problem 1016.

[[problems/extremal_graph_theory/E1016/claims/evidence/verify/whole_claim/report|report]]: The reviewer gave KNT's written proof of Theorem 1.1 a verdict of
refutation-failed on 22 December 2026 UTC. Both bounds were checked.

***

## Review inputs

The [subject record](../../assets/whole_claim/subject.md) identifies
the passages frozen on 22 December 2026 at 03:45:55 UTC. Both readers
had the problem and claim extracts, the selected TeX from KNT's shorter
paper, four images of the spectral comparisons and the contract in
[verification.md](../../../../../../../../docs/verification.md).
The grader also read the final report. The two worked in separate
fresh contexts. Both reported no excluded exposure.

The grade of **PASS** accepts the **refutation-failed** verdict
for both bounds of Theorem 1.1 at every integer $n\ge3$, including
Theorem 1.2 and the consequences for Problem 1016. The upper constant
uses binary iteration stopping at one. The review excludes the earlier
paper, §1.2 and Appendix A of the shorter paper, the formalization,
the proofs of the comparison results and questions of priority.

## Source checks

Separately, Plasma AI matched the seven TeX ranges to the paper's
source and checked the source and nine-page print against the public
edition identified in the subject record. Section 3.3, p. 5, lines
244–271, is the spectral step. Line 245 compares the matrices with
the Ihara–Bass identity. Lines 250 and 252 use the two eigenvector
implications. The reviewer derives both under Weakest steps, part 2,
including the case of isolated vertices. Lines 254–271 transfer the
trace estimate to simple cycles.

The four images agree with the cited pages of Kotani and Sunada,
pp. 7–8, and Coste and Zhu, pp. 1 and 3. The former's connectivity
and degree assumptions need not survive deletion. The direct argument
uses neither determinant formula.

## Filing

The subject record keeps the freeze time and omits the local revision.
It identifies the page ranges, paraphrases Bondy's quoted definition
in Formulation and preserves the Statement and The claim. Section and
line locators and mathematical restatements replace the supplied TeX
and images. The source notes retain the public edition links and add
the DOI of the cited Bass paper. The record omits handling instructions.

Filing added metadata and a separator below each title to the report
and grade. In the report the local name of the TeX extract was dropped
and the four image filenames were replaced by authors and page numbers,
with line wrapping. There are no other changes to either body.

The current Formulation dates the weaker divergence question to Erdős's
account. The Statement and the reviewed part of The claim are unchanged.
The current pages distinguish the later paper's proof from the original
submission note and the separate formalization.
