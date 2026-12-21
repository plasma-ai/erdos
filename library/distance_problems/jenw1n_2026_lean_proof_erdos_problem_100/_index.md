---
name: distance_problems/jenw1n_2026_lean_proof_erdos_problem_100
title: "JenW1N on the diameter of sets with separated distances"
desc: |
  A Lean submission to Conjectures.io claims a linear lower bound on the
  diameter of a planar set whose distinct distances, including zero, differ
  by at least one.
license: reserved
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# JenW1N on the diameter of sets with separated distances

[[distance_problems/_index|..]]

[[distance_problems/jenw1n_2026_lean_proof_erdos_problem_100/target|target]]: JenW1N claims a constant C > 0 such that for all large n every admissible
n-point set in the plane has diameter greater than Cn.

***

JenW1N, *Erdős problem 100*, Lean proof submitted to Conjectures.io.
[Conjectures.io](https://conjectures.io/results/17d91a27-7493-4ca3-841b-c1763651f34a)
records verification on 10 December 2026, approval on 15 December and
certification on 16 December. It credits the handle alone.

[The source preview](https://conjectures.io/results/17d91a27-7493-4ca3-841b-c1763651f34a/solution)
shows lines 1–500 of `Main.lean`. Its header credits the Apache 2.0
[open-math-agents](https://github.com/lefttosolve2/open-math-agents)
formalizations for the Guth–Katz and additive combinatorics arguments.
It gives no license for the file as a whole. The
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/_index|Conjectures.io holding terms]]
record the site's terms of service as read on 14 October 2026. The
submitter retains ownership. No file of this source is held.

The [[distance_problems/jenw1n_2026_lean_proof_erdos_problem_100/target|target]]
would answer [[../wiki/problems/distance_problems/E0100/_index|Problem 100]]
affirmatively. The visible argument reduces it to bounding the ratio of
cardinality to diameter, with the denominator truncated below at one.

**Read status.** Claims checked against the result page and the
formal-conjectures statement on 20 December 2026. Only the opening
reductions were read in the Lean source. No proof was verified here.
