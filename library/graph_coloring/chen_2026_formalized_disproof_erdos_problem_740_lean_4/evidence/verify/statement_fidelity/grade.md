---
name: graph_coloring/chen_2026_formalized_disproof_erdos_problem_740_lean_4/evidence/verify/statement_fidelity/grade
title: "Problem 740 statement fidelity grade"
desc: Pass for the Problem 740 statement review. The negative answer stands. Attribution of the specific witness to the type is refuted-as-stated.
created: 2026-12-21T22:16:12Z
updated: 2026-12-21T22:16:12Z
---

# Problem 740 statement fidelity grade

***

**PASS** for independence and the full statement review contract.
**Refutation-failed** for the negative answer to the entire problem and
the first sentence of the result Statement. The registered type suffices
for that answer under the stated mathematical conventions.

## Subject and independence

I graded the report on 2026-12-21 UTC as a fresh, isolated grader (GPT-6)
distinct from the author and the independent reviewer (GPT-6). I had no
role in constructing the subject or writing the report. I read only the
assignment, the verification rules, the external challenge and the report.

The following paths are relative to the result directory
`library/graph_coloring/chen_2026_formalized_disproof_erdos_problem_740_lean_4`.

- Report graded at `evidence/verify/statement_fidelity/report.md`.
- Result Statement in `erdos_740.md`.

I compared the frozen 2026-12-21 UTC type of
`Erdos740Challenge.erdos_740` in the external root module `Challenge.lean`
for PALOMAR-2026-12-07-000014-v1 with that Statement and these extracts.

- Problem Statement in `wiki/problems/graph_coloring/E0740/_index.md`.
- Claim in `wiki/problems/graph_coloring/E0740/claims/2026_09_06_land.md`.

The assignment gives a refutation charge, the required statements and
definitions, the full rules and the filing location. The reviewer records
fresh isolation, unchanged inputs and no outside search or communications.
The embedded comments and references were visible. I find this immaterial.
The assignment itself specifies the comparisons, and the type, definitions
and independent examples account for the reasoning and direction of attack.
Nothing relies on the comments' claims of agreement with other sources.
I found no omitted statement, consumed ledger premise or other exposure.

## Contract and mathematical checks

The independent restatement, three derivations, strongest attack, premises,
checklist and split verdict meet the contract. The grouped checklist covers
the named failure modes, including the reasons statistical, computational
and reproduction checks do not apply. No quoted ruling, batch dependency
or numerical evidence enters this comparison.

Classically, in each universe the negation gives one graph of infinite
chromatic cardinal and one natural cutoff for which every subgraph of
equal chromatic cardinal has a short odd cycle. The cycle may depend on
the subgraph. Conversely such a pair defeats the universal. Substituting
the graph's chromatic cardinal for the problem's infinite cardinal loses
no cases. The full subgraph preserves colorings both ways and works below
three, so the extra zero cutoff cannot produce a false negative answer.

The identity coloring makes the infimum a minimum by well-ordering.
Quotienting vertices by equal color accounts for larger palette universes.
Restriction bounds every subgraph's minimum by the original minimum.
Subgraphs allow edge deletion and use their own vertices. Closed cycle
length counts edges, and equality with the cutoff violates avoidance.
These checks use the usual Mathlib interfaces identified in the report.

## Limit of the verdict

**Refuted-as-stated** applies only to the attribution that the type itself
specifies the second result sentence's witness. Neither the failed cutoff
nor the infinite chromatic cardinal is fixed to the claimed value. A
pentagon separates avoidance at three from avoidance at five. It does not
disprove the stronger graph claim. Likewise strict decrease from aleph-two
permits aleph-one. These tests expose gaps in specialization without claiming
logical independence of the stronger result.

At three the only forbidden odd cycles are triangles. Below aleph-one a
palette embeds in the naturals. Thus the stronger witness would suffice,
but the target alone leaves that witness, the continuum vertex count, the
construction and the ZFC assertion unverified. No correction to the report
is required. Only the first result sentence can be credited to this type
on this evidence.

The imported sources were outside the extraction. The challenge contains
a placeholder. This grade makes no finding on the solution proof, build,
replay, axioms, manuscript, tier or standing.
