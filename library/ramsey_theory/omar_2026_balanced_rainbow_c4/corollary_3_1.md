---
name: ramsey_theory/omar_2026_balanced_rainbow_c4/corollary_3_1
title: "Corollary 3.1. Graphs with one to four edges"
desc: |
  Omar states thresholds in terms of the vertex count for every graph
  with at most four edges and at least one.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** [[ramsey_theory/omar_2026_balanced_rainbow_c4/_index|Omar]],
Corollary 3.1 (p. 10), takes a finite simple graph on $v$ vertices with
$1\le m\le4$ edges. For $n=md+1$ with $nd$ even, every balanced
$m$-coloring of $K_n$ is claimed to contain a rainbow copy if $d\ge v-1$
for empty or triangle core, and if $d\ge\max(v-1,4)$ for four-cycle core.

**Proof pointer.** The degree sum leaves only these three possible
2-cores. Omar cites Erdős and Tuza and the
[[ramsey_theory/white_2026_erdos_problem_811_wave_6m_report/theorem_c|Erdős Problem a Day report]]
for the first two cases and uses
[[ramsey_theory/omar_2026_balanced_rainbow_c4/theorem_3|Theorem 3]]
for the third.

**Read status.** Claims checked against p. 10 on 2026-12-20, including
the proof outline. No independent verification.

## Bears on

- [[../wiki/problems/ramsey_theory/E0811/_index|Problem 811]]. These thresholds
  allow any number of isolated vertices.
