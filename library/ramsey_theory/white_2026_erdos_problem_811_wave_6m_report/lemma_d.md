---
name: ramsey_theory/white_2026_erdos_problem_811_wave_6m_report/lemma_d
title: "Lemma D. A rainbow six-cycle in the lexicographic square"
desc: |
  The report claims that the lexicographic square of any balanced coloring
  with at least six colors contains a rainbow hexagon.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.**
[[ramsey_theory/white_2026_erdos_problem_811_wave_6m_report/_index|The report]],
Section 5, Lemma D, states that for every balanced coloring $c$ with at
least six colors, the lexicographic product $c\times c$ contains a
rainbow $C_6$. Edges use the outer coloring between blocks and the same
coloring inside each block.

**Proof pointer.** Choose three blocks forming the rainbow triangle of
[[ramsey_theory/white_2026_erdos_problem_811_wave_6m_report/theorem_a|Theorem A]].
Use three other colors, one on an internal edge of each block, and join
the endpoints cyclically.

**Read status.** Claims checked on 2026-12-20 against Lemma D and the
construction. The proof has not been independently verified.

## Bears on

- [[../wiki/problems/ramsey_theory/E0811/_index|#811]]. This concerns only
  products and leaves arbitrary balanced six-colorings untreated.
