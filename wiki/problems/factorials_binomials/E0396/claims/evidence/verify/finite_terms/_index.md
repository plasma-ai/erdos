---
name: problems/factorials_binomials/E0396/claims/evidence/verify/finite_terms
desc: |
  Review of six contributions to OEIS A375077 for Problem 396.
created: 2026-12-22T06:44:10Z
updated: 2026-12-22T06:44:10Z
---

# problems/factorials_binomials/E0396/claims/evidence/verify/finite_terms

[[problems/factorials_binomials/E0396/claims/evidence/verify/_index|..]]

[[problems/factorials_binomials/E0396/claims/evidence/verify/finite_terms/grade|grade]]: PASS for each of the six verdicts. The final three cover witnesses only.

[[problems/factorials_binomials/E0396/claims/evidence/verify/finite_terms/report|report]]: Independent review of Problem 396 on 22 December 2026. Refutation-failed
for the minima through index 7 and the witnesses at indices 8 through 16.

***

## Subject and scope

The [frozen extracts](../../assets/finite_terms/subject.md) identify the
Statement and the six Claim excerpts supplied on 22 December 2026 at
06:24:25 UTC. Plasma AI supplied the
[derivation](../../assets/finite_terms/derivation.md) and
[Python check](../../assets/finite_terms/check.py). Both are preserved
verbatim. The contract was `docs/verification.md` as read that day.
The candidates and credits come from [OEIS A375077](https://oeis.org/A375077),
revision 70 of 28 July 2026, offset 1. The index is the problem's $k$.

| Section | OEIS contribution | Finding |
|---|---|---|
| I | Stephan | Least $n$ for $k=1,2,3,4$ |
| II | Wu | Least $n$ for $k=5$ |
| III | Alekseyev | Least $n$ for $k=6,7$ |
| IV | Kesarwani | Witnesses for $k=8,9,10,11,15$ |
| V | Dehorty | Witnesses for $k=12,13,16$ |
| VI | Dehorty and Kesarwani | Witness for $k=14$ |

The [review](report.md) found **refutation-failed** separately in
each section. The [grade](grade.md) was **PASS** in each case. The
GPT-6 reviewer and the distinct GPT-6 grader worked in fresh contexts
apart from authorship. Both used the supplied texts and calculations.
The grader found no independence defect. Neither reader relied on a
prior result or inspected external sites. The check of $210$ for $k=1$
is supplementary. It verifies divisibility even though $2$ is smaller.
The records do not assess $k=0$, arbitrary $k$, historical priority,
the external searches or any formal proof.

## Reproduction

For $0\le n\le k$ the product vanishes and cannot divide a positive
integer. For $n>k$ the check sums the required exponents across all
$k+1$ factors and compares them with the factorial valuations of the
central binomial coefficient. The forward search first discards blocks
containing a prime factor too large to supply a carry, then tests
each survivor. The reviewer's C99 program visits all 112,813,745
positive blocks through the seven proposed minima in reverse order.
It computes the valuation of the quotient using digit sums. A second
independent program checks the proposed factors for primality, removes
their full powers from each product and counts carries directly.

The report includes the complete C and Python sources, commands, inputs
and rejection tests. For its reruns set `D` to the absolute path of
`claims/evidence/assets/finite_terms/` under this problem, `R` to
the absolute path of `report.md` here and `W` to an empty scratch
directory. Use Python 3.10 or later and a C99 compiler. The grader
rebuilt the independent program and repeated both searches and all
witness checks. Four positive runs exited zero. Six altered inputs
each produced exit one. The executable is disposable.

Filing added page metadata and a separator below each title. The report
and grade are otherwise unchanged, including both independent programs.
The subject omits the internal revision, file digests and assignment
instructions. The reviewed Statement and Claim excerpts are unchanged.
