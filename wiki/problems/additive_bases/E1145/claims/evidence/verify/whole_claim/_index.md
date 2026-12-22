---
name: problems/additive_bases/E1145/claims/evidence/verify/whole_claim
desc: |
  Review of the counterexample of Howe, Huffman, Kohlmeyer and Kruer to
  Problem 1145.
created: 2026-12-22T04:27:39Z
updated: 2026-12-22T04:46:47Z
---

# problems/additive_bases/E1145/claims/evidence/verify/whole_claim

[[problems/additive_bases/E1145/claims/evidence/verify/_index|..]]

[[problems/additive_bases/E1145/claims/evidence/verify/whole_claim/grade|grade]]: Grade for Problem 1145. The same two positive sequences meet all three
bounds. The argument covers the ordered count.

[[problems/additive_bases/E1145/claims/evidence/verify/whole_claim/report|report]]: Review for Problem 1145. The same two positive sequences meet all three
bounds. The argument covers the ordered count.

***

## Review inputs

The [frozen subject](../../assets/whole_claim/subject.md) preserves
the Statement, Formulation and Claim as examined on 22 December 2026
UTC. Its line numbers match the 04:22:08 UTC extraction. The review
contract `verification.md` was `docs/verification.md` as read that day.

The [November 2026 source](https://github.com/Ghuffy1/erdos-1145/blob/9caddccde51364623c3c985c9fddd0b52a023e6b/paper/erdos1145.tex)
of Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer supplied
`howe.tex`. To recover its 601 lines, concatenate lines 1–49, 55–581
and 588–612 of `paper/erdos1145.tex` in that order. The extract omits
contact information and acknowledgments. It is available from the
linked source and is not held here.

In the extract, lines 68–82 define the ordered count and the
question. Lines 86–95 give Theorem 1.1 and lines 105–541 give
the proof in §§2–6. Section 7, beginning at line 544, gives a
variant with zero allowed and every nonnegative integer covered.
It is outside the verdict.

The [review](report.md) returned **refutation-failed** for the
three bounds together and for the negative answer. The independent
[grade](grade.md) was **PASS**. No computation or formal proof
was used.

## Filing

The subject omits the local revision identifier and replaces handling
instructions with the contract path. The report and grade have page
metadata, a separator below each title and wiki display math delimiters.
The grade omits one adjective describing its circulation. Its references
to report lines count the title as line 1 and skip the added separator
and its following blank line. No check, date, scope or verdict changed.
