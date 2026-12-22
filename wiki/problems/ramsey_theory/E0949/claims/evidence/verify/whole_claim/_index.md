---
name: problems/ramsey_theory/E0949/claims/evidence/verify/whole_claim
desc: |
  Review of Neroli's two relative consistency results for Problem 949.
created: 2026-12-22T04:51:46Z
updated: 2026-12-22T05:01:40Z
---

# problems/ramsey_theory/E0949/claims/evidence/verify/whole_claim

[[problems/ramsey_theory/E0949/claims/evidence/verify/_index|..]]

[[problems/ramsey_theory/E0949/claims/evidence/verify/whole_claim/grade|grade]]: Grade for Problem 949. Assuming the consistency of ZFC, the avoidance
statement is independent of ZFC. Both sums allow equal summands.

[[problems/ramsey_theory/E0949/claims/evidence/verify/whole_claim/report|report]]: Review for Problem 949. Assuming the consistency of ZFC, the avoidance
statement is independent of ZFC. Both sums allow equal summands.

***

## Review inputs

The [frozen subject](../../assets/whole_claim/subject.md) preserves
the Statement and Claim as read on 22 December 2026 at 04:36:31 UTC.
The review contract `verification.md` was `docs/verification.md` as read
that day. The two PDF names in the assessments identify these extracts.

- `neroli.pdf` comprised pp. 1–21 of Ziyu Neroli's
  [December 2026 deposit](https://doi.org/10.5281/zenodo.25158089).
  Page 3 was an image beginning at §2, omitting the preceding
  formalization paragraph. The coordinate requirements and Theorem 2.2
  were included. The reading covers §§1–8 through Corollary 8.1 and
  the references.
- `neeman.pdf` comprised printed pp. 4 and 9–18 of Itay Neeman's
  [Forcing, Math 223S, Spring 2011](https://www.math.ucla.edu/~ineeman/223s.1.11s/223s-spring11-lecture-notes-6-5.pdf).
  These pages supply the set theory premises below.

The [review](report.md) returned **refutation-failed** for both
consistency directions. The separate [grade](grade.md) was **PASS**.
The review checks the regular case as given by Neroli, who credits
Dominik-O22, and the entire negative construction including its
preparatory forcing. The sum-free condition and the required avoidance
both include repeated summands. Neither the consistency of ZFC itself
nor any formalization is certified.

## Set theory premises

The review uses Neeman's Theorem 1.16 (p. 4) and Corollary 1.29
(p. 9) at statement depth for forcing and the generic extension.
It also relies on the implication after Lemma 2.29 (p. 16) from
consistency of ZFC to consistency of ZFC with the generalized
continuum hypothesis. The review checks the finite-fragment method
of §2.1 (pp. 9–11) for this construction, taking reflection and
collapse as standard facts. Compactness gives the relative consistency
conclusion without assuming an external countable transitive model
of all of ZFC.

The review checks the needed preservation bounds in Lemma 2.13
and Remark 2.33 (pp. 12–13, 17), the generalized $\Delta$-system
lemma (Lemma 2.19, pp. 13–14), the closure argument (Lemma 2.25
and Corollary 2.27, p. 15) and the product argument (Lemma 3.3,
p. 18). In Lemma 2.25 the successor condition $p_{\xi+1}$ decides
entry $\xi$. In Lemma 3.3 the second generic must meet dense sets
in $M[G]$, the extension by the first generic. The report gives
the deductions with these corrections and checks why the product
argument applies to the dense order used by Neroli.

## Filing

The subject omits the local revision identifier and handling
instructions and restates the reading scope. The PDF extracts are
identified by source and page in place of local copies. Both
assessments have page metadata and a separator below the title.
The report uses wiki display math delimiters and omits one adjective
about circulation of the reading copies. No mathematical check, date,
scope or verdict changed.
