---
name: additive_combinatorics/davis_2026_solved_conjectures/erdos_811
title: Two disjoint triangles using six different colors
desc: |
  OpenAI Codex and Cinna Davis claim that color degree at least 104 forces
  two disjoint triangles using six colors in a balanced six-coloring.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** OpenAI Codex and Cinna Davis,
[*Erdős–Tuza’s rainbow disjoint-triangles problem*](https://itsdavis.com/solved-conjectures/results/erdos-tuza-rainbow-triangles/),
12 December 2026, in the
[[additive_combinatorics/davis_2026_solved_conjectures/_index|collection]].
The
[first posting](https://github.com/1337isnot1337/solved-conjectures/tree/c9f447dff4917b018e1f9896022dec2c262e1362/results/erdos-tuza-rainbow-triangles)
credits Cinna Davis and GPT-6.3 Astra. The web edition gives the byline
above. The collection's card records the MIT license on 20 December 2026.

**Statement.** Suppose each vertex of $K_{6d+1}$ meets exactly $d$ edges
of each of six colors, with $d\ge104$. The authors claim there are two
vertex-disjoint triangles whose six edges all have distinct colors.
The least order covered is 625. No optimality is claimed.

**Proof pointer.** The
[palette reduction](https://itsdavis.com/solved-conjectures/results/erdos-tuza-rainbow-triangles/palette-reduction/)
restricts the color triples on rainbow triangles of a counterexample to
a family of ten triples. The
[proof](https://itsdavis.com/solved-conjectures/results/erdos-tuza-rainbow-triangles/proof/)
colors pairs of infinite words at their first differing position. It uses
an integer certificate on six words to obtain a nonnegative score of
expectation zero that is positive on a monochromatic configuration.

**Read status.** Claims checked on 2026-12-20 against the original README
and the online result and proof, with the proof steps above. The palette
reduction and the integer certificate were not independently verified.

## Bears on

- [[../wiki/problems/ramsey_theory/E0811/_index|Problem 811]]. The assertion
  puts
  $2K_3$ in the answer set for large orders.
