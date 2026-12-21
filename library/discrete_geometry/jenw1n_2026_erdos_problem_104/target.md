---
name: discrete_geometry/jenw1n_2026_erdos_problem_104/target
title: The Conjectures.io target for unit circles
desc: |
  The verified target reported by Conjectures.io asks for a vanishing
  ratio to $n^2$ for the maximum number of unit circles through at least
  three points.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.** JenW1N,
[Conjectures.io result](https://conjectures.io/results/6127868b-5782-4310-894b-6092996f69a2),
12 December 2026, formal statement and review of 15 December,
[[discrete_geometry/jenw1n_2026_erdos_problem_104/_index|source card]].

**Statement.** The target `Bounty.target` states that
`Erdos104.maxUnitCircleCount` is little-o of the square at infinity.
The review describes this function at $n$ as the largest number of distinct
unit circles meeting an $n$-point planar set in at least three points.
This is [[../wiki/problems/discrete_geometry/E0104/_index|Problem 104]].

**Proof pointer.** The verification section reports the statement
unchanged and the kernel check successful with only `propext`,
`Quot.sound` and `Classical.choice` permitted. It gives no mathematical
argument.

**Read status.** Claims checked on 2026-12-20 against the displayed
statement and the review's description of the count. The solution file
and the task's version of the definitions were not read.
