---
name: additive_combinatorics/davis_2026_solved_conjectures/erdos_1035
title: Problem 1035, a constant missing fraction for a spanning hypercube
desc: |
  Davis claims that one positive missing fraction suffices to force a
  spanning hypercube in every dimension.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Cinna Davis's
[[additive_combinatorics/davis_2026_solved_conjectures/_index|collection]],
[A constant missing fraction for a spanning hypercube](https://github.com/1337isnot1337/solved-conjectures/blob/c9f447dff4917b018e1f9896022dec2c262e1362/results/erdos-1035-spanning-hypercube/proof.md),
12 December 2026, §1, Theorem. The manuscript has no byline. Its README
credits Davis's project with OpenAI Codex. The repository's LICENSE, read
20 December 2026, gives the MIT license.

**Statement.** There is a real $c>0$ such that for each integer $d\ge0$, any
simple graph on $2^d$ vertices with $\delta(G)>(1-c)2^d$ contains a spanning
copy of $Q_d$. Two binary words in $Q_d$ are adjacent if they differ in
exactly one coordinate. Additional edges between their images are allowed.

**Proof pointer.** Section 1 splits the host at random into equal parts.
For large $d$ the proof seeks a bijection from the odd words to the first
part such that the common neighborhoods available for the even words admit
distinct representatives. It weights random permutations and uses measures
on pairs of representatives to check Hall's condition. If the argument
works from $d_0$ on, the choice $c=\min(10^{-200}/4,2^{-d_0})$ makes the
hypothesis impossible below $d_0$.

**Read status.** Claims checked. The statement in §1 was compared with the
[first posting](https://github.com/1337isnot1337/solved-conjectures/issues/1151#issuecomment-7648425730)
and its manuscript. The reduction and the final matching step were read for
structure. The estimates were not verified.

**Bears on.** The same $c$ in every dimension would answer
[[../wiki/problems/extremal_graph_theory/E1035/_index|Problem 1035]]
affirmatively.
