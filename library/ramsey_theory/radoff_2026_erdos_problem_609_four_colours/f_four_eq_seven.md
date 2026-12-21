---
name: ramsey_theory/radoff_2026_erdos_problem_609_four_colours/f_four_eq_seven
title: Erdos609.f_four_eq_seven
desc: |
  Radoff claims that seven is the least length up to which every four-coloring
  of the edges of the complete graph on 17 vertices has a monochromatic odd
  cycle.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[ramsey_theory/radoff_2026_erdos_problem_609_four_colours/_index|Radoff, v1.0.0]],
`proof/Erdos609_f4_eq_seven_seg.lean`, theorem `Erdos609.f_four_eq_seven`
and the definitions `monochromaticGraph`, `MonochromaticHasOddCycleLe`, `f`.

**Statement.** Every four-coloring of the edges of $K_{17}$ has a
monochromatic cycle of length 3, 5 or 7. Some such coloring has neither
a monochromatic triangle nor a monochromatic pentagon. These are the two
directions of the claimed equality $f(4)=7$.

**Proof pointer.** The README outlines an explicit coloring for the lower
bound. For the upper bound a hypothetical counterexample has maximum
monochromatic degree 5 or 6. Analyzing distance layers reduces the remaining
possibilities to six finite assertions, the hypotheses of
`f_four_le_seven_of_certificates`. Radoff reports checking 34 LRAT
certificates in Lean to discharge the finite cases.

**Read status.** Claims checked against the definitions and final theorem.
The outline was read, without building the development or replaying the
certificates.

**Bears on.** [[../wiki/problems/ramsey_theory/E0609/_index|Problem 609]]
asks for growth with the number of colors. This is one exact value.
