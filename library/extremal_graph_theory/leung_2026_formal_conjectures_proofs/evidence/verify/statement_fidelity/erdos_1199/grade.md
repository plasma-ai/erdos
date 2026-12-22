---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_1199/grade
title: "Problem 1199 — statement fidelity grade"
desc: |
  Grade for Problem 1199. The review covers two colors and includes sums of an
  element with itself.
created: 2026-12-22T00:48:30Z
updated: 2026-12-22T00:48:30Z
---

# Problem 1199 — statement fidelity grade

***

**PASS.** I accept the **refutation-failed** verdict in `report.md`.
`Erdos1199.erdos_1199` matches the library statement and the two-cell
partition claim. It gives the full affirmative answer to Problem 1199,
including the doubles.

## Independence and contract

I am the independent grader (GPT-6), examining the report on 2026-12-22
UTC in a fresh context, separate from the authors and reviewer. I checked
`report.md` against `verification.md`, the extracts identified in
`subject.md` and `Challenge.lean` (registry
`PALOMAR-2026-12-09-000064-v1`), frozen on 2026-12-22 at 00:32 UTC.
My reading was confined to these four files for each assigned problem.

The reviewer (GPT-6) records isolation from authorship, a fresh context,
the unchanged inputs and no excluded exposure. The separate assignment
on Problem 706 supplies no premise or verdict here. I find no breach.
The report supplies the quantified restatement, all ten Erdős checklist
findings, three derivations, a witness testing the diagonal, the assumed
Mathlib conventions and a scoped verdict. No local or external theorem
is needed for the equivalences. The example is exact and deductive, so
there is no computation to reproduce.

## Mathematical check

With `Pointwise` open, the two arguments of set addition independently
range over $A$. To test this, take $A=\{2^j:j\ge0\}$ with integer $j$
and color the powers of two blue and everything else red. Distinct
summands give two ones in binary and a red sum. Equal summands give
a single one and a blue sum. The theorem tests $1+1$ against $1+2$, so
this particular $A$ fails despite passing every distinct-pair test.

For any actual witness, infinitude supplies $a\in A$. Fix one of the
two universally quantified sums at $a+a$. Every sum then has the color
of $2a$. Conversely, membership in a single fiber gives all the
required equalities. The fibers form a two-cell partition, allowing an
empty cell. If both cells must be nonempty, the extra maps are constant
and admit the whole domain as witness.

Deleting zero from an infinite witness preserves infinitude and only
removes sums. Thus extending a positive-integer coloring at zero gives
the positive-integer result. Restriction of a coloring proves the other
direction. The type makes no further claim about arbitrary weights,
three summands or the threshold for more colors.

This grade concerns the supplied statements only. It certifies no proof,
build, replay or claim tier.
