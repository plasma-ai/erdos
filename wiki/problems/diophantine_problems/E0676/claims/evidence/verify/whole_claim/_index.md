---
name: problems/diophantine_problems/E0676/claims/evidence/verify/whole_claim
desc: |
  Review of the GRH argument in Zeraoulia's Theorems 9.14 and 12.2, with a
  correction to the source inventory.
created: 2026-12-22T05:37:09Z
updated: 2026-12-22T06:56:31Z
---

# problems/diophantine_problems/E0676/claims/evidence/verify/whole_claim

[[problems/diophantine_problems/E0676/claims/evidence/verify/_index|..]]

[[problems/diophantine_problems/E0676/claims/evidence/verify/whole_claim/grade|grade]]: Grade for Problem 676. The GRH argument fails at the residue energy estimate
and the inference of finiteness.

[[problems/diophantine_problems/E0676/claims/evidence/verify/whole_claim/report|report]]: Review for Problem 676. The GRH argument fails at the residue energy
estimate and the inference of finiteness.

***

## Review inputs

The [subject record](../../assets/whole_claim/subject.md) gives the
Statement, Claim, Dirichlet premise and source locators frozen at
05:03:01 UTC on 22 December 2026. The readers used the
[verification contract](../../../../../../../../docs/verification.md)
as read that day.

The 28 selected pages of `zeraoulia.pdf` contain extracts from
[Rafik Zeraoulia, Preprints.org v1](https://doi.org/10.20944/preprints202509.1804.v1),
22 September 2025, PDF pp. 2–3, 6, 12–32, 35–36 and 39–40. Printed
numbers are one lower. The subject record gives the sections and
omissions. The review covers the generalized Riemann hypothesis
(GRH) argument on printed pp. 29 and 35. It excludes the
Elliott–Halberstam alternative, experiments, unrelated unconditional
estimates and the separate 2026 submission.

## Finding

The independent GPT-6 [review](report.md) of 22 December 2026 UTC
returned **proof defective; statement unresolved** for the GRH route
in each theorem. A second GPT-6 reader in a fresh context gave the
review a [grade](grade.md) of **PASS**. Both checked the exact integer
residue counts and the inference from dyadic proportions to finiteness.
Neither conclusion of the review requires a theorem about primes in
progressions. Both readers granted the proposed prime estimates for
the deduction. They checked the supplied GRH statement and definition
without examining or replaying the proof.

## Correction to the source inventory

Both readers report that `dgm.pdf` ended with Table 1. The filing check
found **Theorem 1.2 present but unread by both readers**. It appears
below a large gap on the second supplied page. Its text matches p. 2 of
[Dudek, Grenié and Molteni, arXiv:1606.08616v1](https://arxiv.org/abs/1606.08616v1).
The readers checked only Theorem 1.1 and Table 1 as results of [16].

The following statement check is separate from their assessments.
Under GRH for $q\ge3$ and $(a,q)=1$, Theorem 1.2 gives a prime
$p\equiv a\bmod q$ with $|p-x|<h$ when

$$
h\ge\varphi(q)(\tfrac12\log(q^2x)+100)\sqrt x,\qquad
x\ge(15\varphi(q)\log q\log\log q)^2.
$$

Replacing $q^2x$ by $q^2x^3$ in the logarithm and $15$ by $19$ in the
threshold gives at least $\sqrt x$ such primes. This concerns primes
in reduced classes. It cannot alter the residue counts of all integers
or turn a summable sequence of proportions into a finite set. Its proof
was outside the check.

## Filing

The subject record omits the private revision and handling instructions,
describes the scope as that of the review and appends the supplied
mathematical statement and theorem header in place of the full Lean
definition. The source links and page ranges identify the reading copies
in place of holding the PDFs here.

Filing added page metadata, a separator and a separate note linking the
source correction to each report. It set the three numbered points in the
variance audit as paragraphs, adjusted display spacing and rewrapped the
two paths in the GRH discussion. The review and grade retain their wording,
including the mistaken description of [16], calculations and verdicts.
