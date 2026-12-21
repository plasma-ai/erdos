---
name: set_theory/gil_canete_2026_classification_countable_partition_ordinals/theorem_1
title: Theorem 1 on the triangle relation for countable powers of omega
desc: |
  Gil Cañete's draft claims a Cantor normal form criterion for the
  countable exponents satisfying the partition relation.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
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

**Read status.** Claims checked on 2026-12-20 against p. 1 and the Lean
excerpts. The organization of the proof and passages in Sections 17 and 20
were read. Neither the proof nor its computations were verified here.
