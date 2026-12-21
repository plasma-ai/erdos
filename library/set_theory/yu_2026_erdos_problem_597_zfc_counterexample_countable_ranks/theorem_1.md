---
name: set_theory/yu_2026_erdos_problem_597_zfc_counterexample_countable_ranks/theorem_1
title: Theorem 1 on the cutoff at the first uncountable rank
desc: |
  Yu claims a positive partition relation for the disjoint union of all
  countable ranks and counterexamples of rank omega-one.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.**
[[set_theory/yu_2026_erdos_problem_597_zfc_counterexample_countable_ranks/_index|Yu]],
§3, Theorem 1, and §4, Part 4.

**Statement.** Take distinct points $a_i$ and disjoint sets $B_n$ of
size $\aleph_1$ avoiding these points, for $i,n<\omega$. Form $H$ by
joining $a_i$ to the points of $B_n$ exactly when $i\le n$, with no
other edges. Let $F_0$ be a single root. For $0<\alpha\le\omega_1$ build
$F_\alpha$ from a new root $v$. For each $\beta<\alpha$, take $\aleph_1$
fresh copies of $H$ and join $v$ to every point of every copy. Identify
each such point with the root of a fresh $F_\beta$. All copies are
otherwise disjoint.

Yu claims in ZFC that

$$
\omega_1^2\to\left(\omega_1\omega,\bigsqcup_{\alpha<\omega_1}F_\alpha\right)^2,
\qquad
\omega_1^2\not\to(\omega_1\omega,F_{\omega_1})^2.
$$

The omitted graph has size $\aleph_1$ and contains neither $K_4$ nor
$K_{\aleph_0,\aleph_0}$. The same coloring is claimed to omit the tree
$T_{\omega_1}$ built from one vertex at rank zero by joining a new root
to the roots of $\aleph_1$ disjoint copies of $T_\beta$ for every
$\beta<\alpha$ at rank $\alpha$. Either omission answers the first
question of [[../wiki/problems/set_theory/E0597/_index|Problem 597]].

**Proof pointer.** Section 4 keeps decreasing sets of eligible roots to
embed the countable ranks simultaneously. For the negative relation take
a bijection $e:\omega_1^2\to\omega_1$ increasing within each row. Color
pairs red when their orders agree, blue otherwise. A red set embeds into
$\omega_1$. A point has at most countably many blue neighbors in its own
and later rows, so the row index of an embedded root must be at least its
rank. This rules out rank $\omega_1$.

**Read status.** Claims checked on 2026-12-20 against the TeX statement
and the tree definition. The construction of the simultaneous embedding
and the negative argument were read without verifying the proof.
