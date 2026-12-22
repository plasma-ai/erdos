---
name: problems/integer_sequences/E0536/claims/evidence/verify/whole_claim
desc: |
  Review of Wang's proof that the largest subset of the first N integers
  with no lcm triangle has size o(N).
created: 2026-12-22T05:01:40Z
updated: 2026-12-22T05:01:40Z
---

# problems/integer_sequences/E0536/claims/evidence/verify/whole_claim

[[problems/integer_sequences/E0536/claims/evidence/verify/_index|..]]

[[problems/integer_sequences/E0536/claims/evidence/verify/whole_claim/grade|grade]]: Grade for the review of Wang's Theorem 1.1 and its density consequence.

[[problems/integer_sequences/E0536/claims/evidence/verify/whole_claim/report|report]]: Review of Wang's written proof of the density assertion in Problem 536.

***

## Scope and verdict

The independent mathematical [reviewer](report.md) (GPT-6) found
**refutation-failed** on 22 December 2026 at 04:37–04:41 UTC. A distinct
[grader](grade.md) (GPT-6) gave **PASS** at 04:43:27 UTC. They worked
in separate fresh contexts. The grader found no evidence of excluded
exposure. The verdict covers Theorem 1.1 of Wang's manuscript and the
consequence for sets of positive upper natural density. It gives no
rate of decay, estimate on translated intervals or formal verification.

The review proves the finite comparisons directly, including the mark
counts for every length. The companion tests only a finite range of
lengths and samples the band exponents. Neither reader ran the code.
The verdict does not certify the execution claims in Appendix A.

## Inputs

The [frozen extracts](../../assets/whole_claim/subject.md) are the
`subject.md` of 22 December 2026 at 04:33:26 UTC. They give the problem
Statement, the mathematical part of Wang's Claim and the supplied
premise notes. The contract was
[docs/verification.md](../../../../../../../../docs/verification.md).
The remaining short filenames in both records identify reading copies
of the following sources. The separate copies are not attached.

- `wang.pdf` is all 33 pages of the
  [22 July manuscript](https://github.com/ShouqiaoW/erdos/blob/d28713ac8245ca86a686b8c67370a8d19d81b242/536/paper.pdf)
  at the revision of 2 August 2026 identified on the
  [[../library/integer_sequences/wang_2026_proposed_complete_solution_erdos_problem_536/_index|source card]].
  The companion `wang.py.txt` is
  [numerical_verifier.py](https://github.com/ShouqiaoW/erdos/blob/d28713ac8245ca86a686b8c67370a8d19d81b242/536/numerical_verifier.py)
  at that revision, read as text only.
- `pnt.pdf` is [Johnston and Yang, arXiv:2204.01980v2](https://arxiv.org/pdf/2204.01980v2),
  pp. 1–2, Corollary 1.3, (1.6). The statement was checked. The
  reciprocal prime sums in Proposition 2.2 were derived from it.
- `bt.pdf` is [Yamada, arXiv:2312.16090v1](https://arxiv.org/pdf/2312.16090v1),
  p. 1, (1) and the attribution after (2). This is a secondary statement
  check of Montgomery and Vaughan's inequality. The report also derives
  the local estimate directly from Wang's (2.2).
- `cap.pdf` is [Ellenberg and Gijswijt, arXiv:1605.09223v1](https://arxiv.org/pdf/1605.09223v1),
  pp. 1–3, Theorem 4. The argument over $\mathbb F_3$ with all three
  coefficients equal to one was verified, including the degree cutoff.

## Filing

The extraction omits an internal revision and handling instructions
and restates the reading scope. The two records have page metadata,
separators and wrapped prose. The numbered premises use bold labels
with unindented displays. The grade links the report and this input
list in place of local file references and omits a description of
the grade as private. The checks and verdicts are unchanged.
