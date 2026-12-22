---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_911/grade
title: "Problem 911 statement fidelity grade"
desc: Pass for the Problem 911 statement review. The affirmative answer requires positive order.
created: 2026-12-21T22:16:12Z
updated: 2026-12-21T22:16:12Z
---

# Problem 911 statement fidelity grade

***

**PASS** for independence and the full statement review contract.
The verdict **refutation-failed** is warranted. No correction is required.

## Subject and independence

Graded 2026-12-21 at 22:09 UTC by an independent grader (GPT-6) in a fresh
context, distinct from the authors and the independent reviewer (GPT-6).
I read only the assignment, the verification contract, the supplied challenge
and the report. Under
`library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/`
the graded report is
`evidence/verify/statement_fidelity/erdos_911/report.md`.
The subject frozen 2026-12-21 UTC is `Erdos911.erdos_911` with
`SimpleGraph.sizeRamsey` in
`evidence/assets/erdos_60_formalization.tar.gz member erdos-911/Challenge.lean`,
compared with the Statement in `erdos_911.md`. Under
`wiki/problems/ramsey_theory/E0911/` the comparisons cover the Claim in
`claims/2026_11_06_howe_et_al.md` and the Statement and Formulation in
`_index.md`.

The assignment supplied the refutation charge, exact comparison texts, target,
contract and filing location. It excluded prior judgments and author advocacy.
The reviewer records a fresh context, no construction role, unchanged inputs
and no excluded exposure. The reasoning is accounted for by the permitted
material. I find no evidence of contamination or missing mathematical inputs.

## Contract and mathematical checks

The report restates all quantifiers, addresses the checklist and named failure
modes, derives three vulnerable steps and tests the strongest objection. It
records the assumptions and limits of its verdict. No ledger premise, external
proof step, computation, batch ordering or repeated cycle is needed. There is
no verifier quotation in the comparison texts to reconcile.

- A fixed host precedes every red subgraph choice. Its relative difference
  supplies precisely the blue edges. Both choices of constant coloring are
  included. Injective adjacency preservation allows chords and requires room
  for isolates. Relabeling preserves those tests in both directions.
- For the clique recurrence, if both neighbor counts missed their thresholds,
  their sum would be at most the host order minus two. It must equal the order
  minus one. Induction therefore supplies a feasible host, and well-ordering
  makes the natural infimum a minimum of unordered edge counts.
- The real limit and the common threshold are uniform over graphs. The density
  test includes equality and the conclusion is strict. For the reverse density
  translation, the tail infimum is finite on a sufficiently late positive
  tail and bounded below by every fixed positive multiple of its argument
  eventually. Earlier tails need no bound. The average-degree converse also
  works since the eligible slope indices are eventually nonempty and bounded
  by twice the density parameter, and their maximum tends to infinity.

## Sufficiency and limits

If proved, the target gives both supplied mathematical statements exactly and
answers the full problem affirmatively for finite simple graphs of positive
order. The density quotient in the Formulation supports this convention.
Including order zero would give a genuine counterexample since the empty host
forces the empty graph and the inequality would require zero to exceed zero.
The theorem supplies no specified growth rate beyond superlinear growth.

This grade uses the standard Mathlib meanings identified in the report and
the supplied provenance. Imported sources and pins were outside the review.
The challenge contains a placeholder. This grade certifies no solution proof,
build, replay, axiom audit, agreement between modules or separate manuscript.
It makes no standing or tier decision.
