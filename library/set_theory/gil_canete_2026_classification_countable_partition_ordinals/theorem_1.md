---
name: set_theory/gil_canete_2026_classification_countable_partition_ordinals/theorem_1
title: Theorem 1 on the triangle relation for countable powers of omega
desc: |
  Gil Cañete's draft claims a Cantor normal form criterion for the
  countable exponents satisfying the partition relation.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T06:38:41Z
---

***

**Source.**
[[set_theory/gil_canete_2026_classification_countable_partition_ordinals/_index|Gil Cañete's draft]],
Theorem 1, p. 1. The Lean page displays `src/outer/Classification.lean.in`,
lines 12069–12078 and 12151–12162.

**Statement.** For $\beta<\omega_1$, the draft claims that every red-blue
coloring of pairs of $\omega^\beta$ gives a red copy of that order type
or a blue triangle if and only if $\beta\le 2$ or $\beta=\omega^\gamma$
with the following property. Write $\gamma$ as a sum of nonincreasing
powers of $\omega$ with coefficients expanded into repetitions. The sum
must have either one or two terms, or exactly three terms all in
$\{1\}\cup\{\varepsilon:\omega^\varepsilon=\varepsilon\}$. This is the
classification asked for by
[[../wiki/problems/set_theory/E0592/_index|Problem 592]].

**Proof pointer.** Parts I and II use games for lists and for fixed
points, with a word lemma certified in Part IV using at most 35 pieces.
Part III uses interlacing patterns and strict comparisons to exclude
triangles while meeting every full copy. Part V treats the classical
cases. The displayed `Erdos592.erdos_592` supplies the word lemma and
the two negative constructions to the assembly theorem, leaving only
countability as a hypothesis.

**Read status.** Proof partially verified for Theorem 1. The
[[../wiki/problems/set_theory/E0592/claims/evidence/verify/whole_claim/report|review]]
and [[../wiki/problems/set_theory/E0592/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026 cover both implications, including the passage
from the finite schedules to full order copies and from the negative
patterns to an edge in every full copy. The independent check of
Lemma 16 needs no outside input. The positive three-term cases use
Lemma 6, whose check on the data of §20.1 is
[[../wiki/problems/set_theory/E0592/claims/evidence/verify/whole_claim/_index|historical]].
Its certificate is absent from the tree. Theorem 21 treats one and
two terms without Lemma 6. Claims checked for the Lean excerpts on
2026-12-20. The review does not cover the formalization.
