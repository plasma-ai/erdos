---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_569/grade
title: "Problem 569 · Statement fidelity grade"
desc: |
  Grade for Problem 569. The statement gives the best constant for finite
  simple graphs.
created: 2026-12-22T00:48:30Z
updated: 2026-12-22T00:48:30Z
---

# Problem 569 · Statement fidelity grade

***

**PASS** for `report.md`. I accept **refutation-failed** for the full
best-constant question under the finite simple graph convention.

## Subject and independence

I graded the report on 2026-12-22 UTC as an independent mathematical
grader (GPT-6), distinct from the author and reviewer. I worked in a
fresh, isolated context. My reading was confined to the supplied subjects,
challenges, reports and review rules for Problems 569, 620 and 643.

I compared `Erdos569.erdos_569` in `Challenge.lean` (lines 50–74) with
`subject.md` (frozen 2026-12-22 at 00:32 UTC). The reviewer records
separate authorship, fresh context, unchanged inputs, allowed and actual
reading, and no excluded exposure. I find no evidence of contamination.

## Contract and mathematical checks

The report meets the statement review contract in `verification.md`.
It restates both infima, addresses all ten Erdős checklist items, derives
the vulnerable steps and tests endpoint attainment. It states its premises
and limits. No ledger dependency, computational check or acceptance order
is needed. I use the same ordinary Mathlib meanings as the reviewer.

For $L=2k+1$, the first graph and its complement partition the unordered
pairs. Non-induced copies permit chords. The finite clique recursion in
the report works because a vertex has $N(a-1,b)+N(a,b-1)-1$ neighbours
in total. Both colour classes cannot fall short of their respective
bounds. This ensures a genuine natural minimum for nonempty $H$. With
zero edges, positive degrees force the empty graph, which embeds at zero.

For $H=K_2$ the all-red colouring fails below $L$, while at $L$ either
a blue edge or a red cycle occurs. Thus every admissible $c$ is at least
$L$. Conversely, the asserted positive real infimum rules out an empty
admissible set. Each ratio $R(C_L,H)/m$ for $m>0$ bounds that set from
below, so each is at most $L$. This proves attainment from the equality.
It does not recover the comparison claim's stronger additive bound or
its even-cycle cases.

This grade concerns the statement alone. It certifies no proof, build,
kernel replay or tier.
