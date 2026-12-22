---
name: problems/diophantine_problems/E0364/claims/evidence/verify/consecutive
desc: |
  Review of the whole deduction for Problem 364 and a check of the
  premises of An's length-three case.
created: 2026-12-22T08:23:28Z
updated: 2026-12-22T08:23:28Z
---

# problems/diophantine_problems/E0364/claims/evidence/verify/consecutive

[[problems/diophantine_problems/E0364/claims/evidence/verify/_index|..]]

[[problems/diophantine_problems/E0364/claims/evidence/verify/consecutive/grade|grade]]: PASS for the verdict refutation-failed on the deduction. The grade
requires a separate check of the standing and independence of
An's theorem.

[[problems/diophantine_problems/E0364/claims/evidence/verify/consecutive/report|report]]: Independent review of the full deduction on 22 December 2026.
The verdict is refutation-failed with An's Theorem 1 taken at
statement depth.

***

## Subject and verdict

The [subject](../../assets/consecutive/subject.md) preserves the
Statement of [[problems/diophantine_problems/E0364/_index|Problem 364]]
and the exact assertion and proof frozen at 08:14:37 UTC on 22 December
2026. The independent mathematical reviewer (GPT-6) read the subject,
the [verification contract](../../../../../../../../docs/verification.md)
and p. 1 of Xiru An's
[*Powerful products of consecutive integers*](https://github.com/dawncx0825/jsp-000141-erdos-137/blob/fa8a96390240e6954f7cbcb3d6704800e3310b6e/Erdos-137.pdf),
15 December 2026. The reading copy `An-p1.pdf` is that page. The
distinct mathematical grader (GPT-6) read the same materials and the
[report](report.md). Each worked in a fresh context. Neither reader
reported exposure to excluded material. The grader found no breach
of independence or defect in the assignment.

The report of 08:16:59 UTC gives **refutation-failed** for the full
deduction with Theorem 1 taken at statement depth. The
[grade](grade.md) of 08:17:49 UTC is **PASS**. Both examinations
took place on 22 December 2026. The grade requires a separate check
that the theorem is established independently of the target.

## Check of the premise

Plasma AI checked the
[[problems/diophantine_problems/E0137/claims/2026_12_15_an|accepted written proof of Problem 137]]
on 22 December 2026 UTC. Its
[[problems/diophantine_problems/E0137/claims/evidence/verify/whole_claim/grade|whole review grade]]
covers Theorems 1 and 2 and the independent searches. The
[[problems/diophantine_problems/E0137/claims/evidence/verify/spectral_estimates/grade|spectral grade]]
covers the written applications of the two OpenAI preprints.

For odd starts the three terms are pairwise coprime, so the product
is powerful exactly when each term is powerful. A proof that assumed
the answer for these starts would be circular. An mentions OpenAI's
claim about triples on p. 1. That page lists the inputs to the paper
as a whole. Sections 2–3 show which ones the triple argument uses.

On p. 10 An deduces the case $k=3$ of Theorem 1 from
[[../library/diophantine_problems/an_2026_powerful_products_consecutive_integers/theorem_2|Theorem 2]].
For $N=a+1$, a powerful product would give $P(N^3-N)=1$, where $P$
is the product of the primes of multiplicity one. In particular
$P(N^3-N)\mid6$. The classification in §§2–3 leaves $N=2,3,49$.
In each of the three products the prime $3$ occurs exactly once.

The classification uses Theorem 10.2 of OpenAI's *Absolute spectral
height inequalities on the projective line* with orders supported on
automorphisms fixing $\mathbb Q(\sqrt3)$. It also uses local calculations
and geometry at denominator one from the
[[../library/diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/_index|paper on powerful progressions]].
The [[problems/diophantine_problems/E0137/claims/evidence/verify/spectral_estimates/report|spectral review]],
Part I, gives the versions, clauses used and limits of verification.
The global inequality remains an external preprint result. An adapts
the cone search of §16 of the progressions paper to Gaussian integers.
The [[problems/diophantine_problems/E0137/claims/evidence/verify/whole_claim/report|whole review]],
part (e), distinguishes this method from the paper's pair tables.
Neither the tables nor the claimed exclusion of steps one and two
is a premise. This discharges the grade's dependency check.

## Filing

The subject recasts the reading instructions and scope in declarative
form and omits the proposed filing paths. Its Statement and “Exact
subject” are unchanged. Lines 25–26 refer to the Statement at the
freeze. The report and grade gained page metadata
and a separator below each title. Their text is otherwise unchanged.
The [[problems/diophantine_problems/E0364/claims/2026_12_15_an|claim page]]
reproduces the reviewed assertion and proof and adds the scope, source,
attribution and acceptance record. The review gives no warrant for
step two, OpenAI's separate proof or a Lean development.
