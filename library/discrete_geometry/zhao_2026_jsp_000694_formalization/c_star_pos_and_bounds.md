---
name: discrete_geometry/zhao_2026_jsp_000694_formalization/c_star_pos_and_bounds
title: "Erdos838.c_star_pos_and_bounds on the limit"
desc: |
  Zhao states that the leading constant for natural logarithms is between
  $1/(8\ln 2)$ and $1/\ln 2$.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.**
[[discrete_geometry/zhao_2026_jsp_000694_formalization/_index|Qin Zhao]],
[JSP694/Main.lean](https://github.com/Drag0ndddd1118/jsp-000694-formalization/blob/1c3a5374356c07bbdb8499d75fa7e12dd324e2fb/JSP694/Main.lean#L626-L636),
`Erdos838.c_star_pos_and_bounds`, 14 December 2026.

**Statement.** Let $c$ be the witness chosen for the
[[discrete_geometry/zhao_2026_jsp_000694_formalization/erdos_838_parts_ii|limit of $\ln f(n)/(\ln n)^2$]].
The development states that $1/(8\ln 2)\le c\le 1/\ln 2$.

**Proof.** Uniqueness of limits identifies the witness with the base-two
constant divided by $\ln 2$. The proof applies `one_eighth_le_cBin` and
`cBin_le_one`. The lower estimate uses double counting.

**Read status.** Claims checked against the declaration and its final
deduction. Neither underlying bound was verified here.

**Bears on.**

- [[../wiki/problems/discrete_geometry/E0838/_index|#838]]
  would have a positive limit.
