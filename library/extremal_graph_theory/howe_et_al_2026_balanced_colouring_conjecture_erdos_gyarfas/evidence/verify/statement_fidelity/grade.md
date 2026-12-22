---
name: extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/evidence/verify/statement_fidelity/grade
title: "Problem 617 statement fidelity grade"
desc: |
  Grade for Problem 617. The standalone challenge states the full question for
  every integer r at least three.
created: 2026-12-22T05:39:21Z
updated: 2026-12-22T05:39:21Z
---

# Problem 617 statement fidelity grade

***

**PASS** for the focused review in [report.md](report.md), examined by the
reviewer on 2026-12-22 at 03:04:58 UTC. I agree that the challenge states
the full problem.

## Subject and independence

I graded the report at 2026-12-22 03:06:19 UTC as an independent grader
(GPT-6) in a fresh, isolated context. I had no role in authoring the
challenge, claim, proof or review. I read only the supplied report, the
verification guide, the mathematical extraction frozen at 2026-12-22
03:01:18 UTC, and the two comparison files. The reviewer records a separate
fresh context, no authorship, the same restricted inputs apart from the
report itself, and no excluded exposure. I found no evidence of a breach.

Under
`library/extremal_graph_theory/howe_et_al_2026_balanced_colouring_conjecture_erdos_gyarfas/`,
the reviewed type is `Erdos617.erdos_617` in
`evidence/assets/comparator/Challenge.lean`, lines 25–29.
`evidence/assets/comparator/comparator.json` selects exactly that theorem
in solution module `Erdos617`. I checked the type against Theorem 1 in
`theorem_1.md` and the two excerpts under
`wiki/problems/extremal_graph_theory/E0617/`, the Statement in
`_index.md` and the Claim in
`claims/2026_12_17_howe_huffman_kohlmeyer_kruer.md`.

## Findings

The report handles the main possible discrepancy in both directions.
An ordinary edge coloring extends to `Sym2 V` because the palette is
nonempty. Restriction loses no constraint on a witness because the guard
excludes loops and swapping endpoints preserves the unordered pair.
The four-vertex example at $r=3$ correctly shows how counting loops
could invalidate a witness. The triangle example separately tests that
one color must be absent throughout the induced graph.

The lower bound on $r$, both exact cardinalities, palette relabeling,
and the order of the quantifiers all agree. A bijection with a finite
ordinal transports any vertex set and witness, so the type and instance
arguments impose no extra graph restriction. An unused color already
works on any $r+1$ vertices. Neither the passage to arbitrary maps nor
the use of zero-based labels leaves a gap.

## Limits and permitted use

I found no unresolved hole in this statement comparison. Under the
standard Mathlib meanings and the supplied excerpts, the report satisfies
the statement review requirement of `docs/verification.md`, “A separate
Lean formalization,” items 5 and 7. It can support the full statement
component of external formalization acceptance for this exact target.
The challenge has a proof placeholder. This grade does not establish
agreement with the external declaration or its definitions, a successful
build, Comparator acceptance, the axiom audit or kernel replay. Those
require separate evidence. I did no proof review. This grade alone grants
no acceptance or tier.
