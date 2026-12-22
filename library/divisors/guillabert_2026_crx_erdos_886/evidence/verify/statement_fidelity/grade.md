---
name: divisors/guillabert_2026_crx_erdos_886/evidence/verify/statement_fidelity/grade
title: "Problem 886 — Grade of the divisor bound review"
desc: |
  Grade for Problem 886. The target gives the full divisor bound with the
  stated interval convention.
created: 2026-12-22T03:07:51Z
updated: 2026-12-22T03:07:51Z
---

# Problem 886 — Grade of the divisor bound review

***

**PASS** for [the statement review](report.md). I accept the
**refutation-failed** verdict. `Erdos886.erdos_886` gives the full
affirmative answer, with the interval and quantifiers of both the claim
and the result page.

## Subject and independence

I graded the report on 2026-12-22 UTC as an independent mathematical grader
(GPT-6). My context was fresh and separate from authorship and the
independent statement reviewer (GPT-6). I had no part in construction or
review. The reviewer records isolated work on the frozen material and no
excluded exposure. The report identifies its inputs, tests both endpoints
and the order of quantifiers, and states its limits. I found no breach of
independence.

For this problem I read only the permitted `verification.md`, `subject.md`
frozen at 2026-12-22 02:58:24 UTC, the supplied
[Challenge.lean](https://github.com/max-otc/crx-erdos-886/blob/31d5dd97c997752523aa71c154dc4436db5a9fa8/Challenge.lean)
and `report.md` beside this grade. I compared lines 22–24 and 32–33
with the following excerpts.

- `wiki/problems/divisors/E0886/_index.md`, lines 24–25 and 44–45.
- `wiki/problems/divisors/E0886/claims/2026_12_12_guillabert.md`,
  lines 24–27.
- `library/divisors/guillabert_2026_crx_erdos_886/erdos_886.md`,
  lines 17–20.

## Checks and scope

The argument positions in `Erdos886Divisors` fix $\epsilon$ as real and
$n$ as natural. For $n>0$, filtering `Nat.divisors` counts each positive
divisor once. Both comparisons are strict real inequalities. The real
half powers give $\sqrt n$, and the multiplier is fixed at one. The width
is $n^{1/2-\epsilon}$ even when the exponent is zero or negative.
The report's endpoint test works. With $n=36$ and $36^\epsilon=2$ the
interval is $(6,9)$ and contains no divisor. With $36^\epsilon=3/2$
it becomes $(6,10)$ and contains exactly the divisor $9$.

For each $\epsilon>0$ one natural $K$ precedes the eventual quantifier.
This means some cutoff $N$ works for every $n\ge N$, including any sparse
subsequence. Both constants may depend on $\epsilon$. Raising $N$ to at
least one removes the index zero. The count is nonnegative, so taking the
ceiling of a real bound or coercing a natural bound to the reals proves
equivalence with $O_\epsilon(1)$. No other hypothesis occurs.

I read the report's limit on freely varying parameters as a statement
about the quantifiers in the declaration. There is a useful distinction.
For any **fixed** positive multiplier $C$, eventually $C\le n^{\epsilon/2}$.
The bound at $\epsilon/2$ then covers that wider interval, with a cutoff
that may depend on $C$. No uniform cutoff over all $C$ appears in the
target. Likewise a varying exponent bounded below by a positive constant
is covered by containment.

Arbitrary positive $\epsilon(n)$ would genuinely change the problem.
For $n=(m!)^2$ choose $\epsilon(n)=\log 2/\log n$. Each
$d=m!(j+1)/j$ for $3\le j\le m-1$ lies strictly between $m!$ and
$3m!/2$. Both $d$ and $n/d=m!j/(j+1)$ are integers. These $m-3$
distinct divisors preclude a uniform bound in that interpretation.
The review's verdict needs only the stated fixed parameter.

I assumed standard meanings of the imported divisors, powers, finite sets
and filters. I did not check imported implementations, proof terms,
compilation, replay or the source's attribution. This grade establishes
statement fidelity only and confers no tier.
