---
name: problems/covering_systems/E0279/claims/evidence/verify/whole_claim
desc: |
  Review of Chen's written proof of eventual coverage by one least
  residue per prime.
created: 2026-12-22T05:33:45Z
updated: 2026-12-22T05:33:45Z
---

# problems/covering_systems/E0279/claims/evidence/verify/whole_claim

[[problems/covering_systems/E0279/claims/evidence/verify/_index|..]]

[[problems/covering_systems/E0279/claims/evidence/verify/whole_claim/grade|grade]]: Grade for the review of Wanfang Chen's written proof that one
least residue per prime covers a whole tail for each fixed level.

[[problems/covering_systems/E0279/claims/evidence/verify/whole_claim/report|report]]: Review of Wanfang Chen's written proof that one
least residue per prime covers a whole tail for each fixed level.

***

## Review inputs

The [extracts and source locators](../../assets/whole_claim/subject.md)
reproduce the Statement, Formulation and Claim frozen on 22 December
2026 at 04:56:43 UTC. The review contract was `docs/verification.md`
as read that day. The supplied copy of
[Chen's manuscript](https://github.com/WanfangChen/Erdos/blob/97cf619ff3621df225fce2918ff0adaa0d208275/paper.pdf)
omitted the abstract and declarations. It included the proof through
p. 10, Section 5 and the references.

The review checked the hypotheses and applications of the external
theorems identified in the extracts. The book supplied for Mertens'
product and the prime number theorem in progressions was Dimitris
Koukoulopoulos's [preliminary version](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf),
retrieved on 22 December 2026 UTC, printed pp. 40 and 118. The book
is not held here. The beta-sieve input was Theorem 2.2 of
[Kurlberg, Lester and Rosenzweig v3](https://arxiv.org/pdf/1910.04262v3).
The reviewer and grader did not consult *Opera de Cribro* separately.

## Verdict

The independent [review](report.md) found **refutation-failed**
for the entire least-residue question. The independent
[grade](grade.md) was **PASS**. Both used separate fresh contexts.
The proof gives a single threshold for each fixed $k$. The coverage
includes every integer from that threshold onward. The external
theorem proofs, Section 5 and the Lean development were outside the
check.

The filed extracts omit the private revision identifier and initial
handling instructions. The report and grade retain their full text with page
metadata and a separator added.
