---
name: additive_bases/jenw1n_2026_erdos_problem_66/target
title: The target of JenW1N's submission on Problem 66
desc: |
  Conjectures.io records the affirmative answer for ordered representations
  including the diagonal, with no exceptional set.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.** The formal statement and verification report on
[[additive_bases/jenw1n_2026_erdos_problem_66/_index|JenW1N's Conjectures.io record]]
of 11 December 2026, theorem `Bounty.target`.

**Statement.** The target is the equivalence of `True` with the existence
of a set $A\subseteq\mathbb N$ and a real $c\ne0$ such that
$(1_A\ast1_A)(n)/\log n\to c$ as $n\to\infty$. The numerator is
`AdditiveCombinatorics.sumRep A n`. The site's review identifies this as the
count of ordered pairs in $A^2$ summing to $n$, counting the diagonal once.

**Proof pointer.** The review dated 15 December describes estimates at
successive scales for sums between nearby and distant blocks and reports
that the proof allows every positive $c$. The displayed target requires
only existence of a nonzero $c$. The proof source was unavailable for
inspection.

**Read status.** Claims checked against the site's statement, verification
report and decision on 2026-12-20. The Lean source was neither read nor
replayed here.

**Bears on.**

- [[../wiki/problems/additive_bases/E0066/_index|Problem 66]], through all
  integers.
