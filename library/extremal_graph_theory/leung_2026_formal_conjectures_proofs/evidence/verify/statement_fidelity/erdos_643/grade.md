---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_643/grade
title: "Problem 643 · Statement fidelity grade"
desc: |
  Grade for Problem 643. The review covers the asymptotic estimate at each
  fixed positive uniformity with four distinct edges.
created: 2026-12-22T00:48:30Z
updated: 2026-12-22T00:48:30Z
---

# Problem 643 · Statement fidelity grade

***

**PASS** for `report.md`. I accept **refutation-failed** for the full
asymptotic estimate for each fixed positive $t$ with four distinct edges.

## Subject and independence

I graded the report on 2026-12-22 UTC as an independent mathematical
grader (GPT-6), distinct from the author and reviewer. I worked in a
fresh, isolated context. My reading was confined to the supplied subjects,
challenges, reports and review rules for Problems 569, 620 and 643.

I compared `Erdos643.erdos_643.parts.i` in `Challenge.lean` (lines 52–100)
with `subject.md` (frozen 2026-12-22 at 00:32 UTC). The reviewer records
separate authorship, fresh context, unchanged inputs, allowed and actual
reading, and no excluded exposure. I find no evidence of contamination.

## Contract and mathematical checks

The report meets the statement review contract in `verification.md`.
It restates every branch, addresses all ten Erdős checklist items, derives
the threshold and relative limit, and tests distinctness and uniformity.
It identifies its assumptions and limits. No ledger premise, computation
or acceptance order is needed. I use the same ordinary Mathlib meanings
as the reviewer.

The nested powersets range over all simple families of $t$-sets. All six
edge inequalities are present. For $n=2t$ and $t>0$, the edges partition
into $p=\binom{2t}{t}/2$ complementary pairs. Every disjoint pair covers
the whole ground set. An avoiding family can complete at most one pair,
so it has at most $p+1$ edges. Taking one edge from each pair and adding
one complement attains the bound. Thus the least forcing count is $p+2$,
including $12$ at $t=3$, $n=6$. This tests both the four-edge condition
and the extra unit. For singletons the threshold is always $n+1$.

The real coefficient and exponent give $n^{3/2}/2$ at $t=2$. For each
fixed $t\ge3$, the binomial scale is eventually positive, so the relative
error tends to zero exactly when the ratio tends to one. The target
includes $t=3$ independently of the comparison claim for $t\ge4$. It
asserts neither a uniform limit in $t$ nor the exact extremal formula
or classification.

This grade concerns the statement alone. It certifies no proof, build,
kernel replay or tier.
