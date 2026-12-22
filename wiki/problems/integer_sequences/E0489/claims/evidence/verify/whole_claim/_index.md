---
name: problems/integer_sequences/E0489/claims/evidence/verify/whole_claim
desc: |
  Independent assessment of the written reconstruction of Snyder's argument.
created: 2026-12-22T05:33:53Z
updated: 2026-12-22T06:05:09Z
---

# problems/integer_sequences/E0489/claims/evidence/verify/whole_claim

[[problems/integer_sequences/E0489/claims/evidence/verify/_index|..]]

[[problems/integer_sequences/E0489/claims/evidence/verify/whole_claim/grade|grade]]: Grade for Problem 489. The proof covers every admissible sieve and the
strict real cutoff.

[[problems/integer_sequences/E0489/claims/evidence/verify/whole_claim/report|report]]: Review for Problem 489. The proof covers every admissible sieve and the
strict real cutoff.

***

## Reviewed text

The [subject record](../../assets/whole_claim/subject.md) contains the
Statement, Claim and premise supplied with the
[verification contract](../../../../../../../../docs/verification.md).
The [derivation](../../assets/whole_claim/derivation.md) is the complete
213-line text examined by both readers, frozen at 05:25:22 UTC on
22 December 2026. The Statement and Claim extracts match the problem
and claim pages. The derivation gives the proof supporting acceptance.

An independent GPT-6 mathematical reviewer in a fresh context tried to
refute the full argument. The [report](report.md) gives the verdict
**refutation-failed**. A separate GPT-6 grader in a fresh context
checked the proof and gave the report a [grade](grade.md) of **PASS**.
Both examinations took place on 22 December 2026 UTC.

## Mathematical scope

- Lines 18–99 treat finite sieves, prove both summability estimates and
  the finite sieve inequality, and supply a survivor in $(X,2X]$ for
  every sufficiently large integer $X$. The only stated outside input
  is the Chinese remainder theorem for pairwise coprime moduli.
- Lines 101–142 choose distinct divisor ranks for interior points and
  discard noncoprime pairs. The common-prime loss uses spacing $Qp$
  in the progression $1\bmod Q$, where $Q=Y!$.
- Lines 144–181 count each ordered rank pair across all gaps at once.
  The report also checks the bound by summing determinants and gives
  an example showing why coprimality matters.
- Lines 183–213 approximate the bounded costs by periodic averages,
  apply the uniform tail estimate and round real cutoffs up. A gap
  starting below the cutoff always counts in full.

## Provenance and limits

Colin Snyder submitted the
[Star Fleet Math result](https://www.starfleetmath.com/solutions/e5d1c3ca-0e42-4e89-84cc-31a603f56468)
and [archive](https://www.starfleetmath.com/downloads/verify/erdos-489/erdos-489-solution.zip)
on 15 July 2026, crediting GPT 5.6 (custom harness). The report on that
site outlines the method. Plasma AI wrote the reconstruction, including
the triangle count in the original coordinates and the real-cutoff
argument. The derivation identifies the source files for the method.

Plasma AI separately checked the submission, the unversioned outline
and the source locators on 22 December 2026 UTC. The 49 source texts
available for the reconstruction match `Erdos489.lean` and its imports in
`verified_math/F-061_erdos-489-positive-answer/F061/` under the archive's
`erdos-489/` directory, dated 12 July 2026. The mathematical review
uses no result from those files. It gives no judgment on the outline,
the formal statement, the build or the site's referee report.

## Filing

The derivation is unchanged. The subject record omits the private
revision and handling instructions, identifies the contract and
recasts the examination directions as a scope statement. The two
extracts and the premise paragraph are unchanged. The report and grade
have page metadata and a separator below each title. The report has
wrapped prose and blank lines around displays. Their wording, formulas
and verdicts are unchanged.
