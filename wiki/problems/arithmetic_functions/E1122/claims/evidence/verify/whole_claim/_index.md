---
name: problems/arithmetic_functions/E1122/claims/evidence/verify/whole_claim
desc: |
  Written review of Theorem 1.1 on almost everywhere monotone additive
  functions.
created: 2026-12-22T04:36:39Z
updated: 2026-12-22T04:46:47Z
---

# problems/arithmetic_functions/E1122/claims/evidence/verify/whole_claim

[[problems/arithmetic_functions/E1122/claims/evidence/verify/_index|..]]

[[problems/arithmetic_functions/E1122/claims/evidence/verify/whole_claim/grade|grade]]: Grade for Problem 1122. The assessment covers the written claim and the
independent derivations.

[[problems/arithmetic_functions/E1122/claims/evidence/verify/whole_claim/report|report]]: Review for Problem 1122. The assessment covers the written claim and the
independent derivations.

***

## Review inputs

The [subject record](../../assets/whole_claim/subject.md) identifies
the material frozen on 22 December 2026 at 04:22:08 UTC and the
supplement at 04:23:45 UTC. The contract `verification.md` was
[docs/verification.md](../../../../../../../../docs/verification.md).
The two readers used separate fresh contexts and reported no excluded
exposure. The grader also had the [report](report.md).

The [grade](grade.md) of **PASS** upholds **refutation-failed** for
the complete mathematical conclusion of Theorem 1.1 and its application
to Problem 1122. The assessment includes the independent derivations
below. It gives no judgment on the Lean development.

## Independent arguments

Line numbers in the grade refer to the report before filing. The
following ranges include the page header in the filed count.

- **Variance** (original lines 82–96, filed lines 291–325). The
  kernel for $pq>X$ gives a gap on the orthogonal complement of the
  logarithm. This avoids relying on the complex statement of
  Mangerel's Lemma 2.3 with a real slope.
- **Difference law** (116–120, filed 391–410). Exact valuations at
  finitely many primes give the factors by congruences. A common
  center controls both tails. Section 3 of the deduction checks
  also derives the law from Klurman's Theorem 1.3, using (2) and
  (3) in place of the expansion in Corollary 1.4. The local factors
  give rigidity at every prime power. Hildebrand's original
  Theorem 1, (1.4) and corollary were unavailable.
- **Concentration** (132–175, filed 450–575). Theorem V of Erdős
  prints $p^2$ in the forward sum and $p$ in the converse. The
  review proves the equivalence with the single-$p$ criterion. The
  normalization argument also proves that criterion directly under
  the decrease hypothesis.

The remaining external estimates are the first absolute moment
and Turán–Kubilius bounds and Chebyshev's prime count in Mangerel,
Elliott's fourth moment and Villarino's Theorem 3. The reviewers
checked their statements and applications. They did not verify the
external proofs, Tenenbaum's book, the original Ruzsa reference,
the journal lemma numbering or Villarino's Theorem 4 constant.

## Filing

Plasma AI separately matched the archive and its PDF to the Zenodo
v2 file record, the TeX extract to the ranges in the subject record
and the renderings of all 17 supplied pages to their sources.
The record retains the frozen Statement and Claim extracts verbatim.
It omits the local revision and handling instructions, names the
contract, restates the scope and source directions and adds the
version, page and line correspondence. The sources are identified
by these locators in place of the reading copies. The report and
grade have page metadata, a separator below each title, wrapped
prose and dollar signs as inline and display math delimiters. Their
words, formulas, checks and verdicts are unchanged.
