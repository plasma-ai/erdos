---
name: discrete_geometry/zhao_2026_jsp_000694_formalization/erdos_838_parts_i
title: "Erdos838.erdos_838.parts.i on the leading asymptotic"
desc: |
  Zhao deduces the asymptotic $\ln f(n)\sim c(\ln n)^2$ from the
  existence and positivity of the limit $c$.
created: 2026-12-22T03:53:47Z
updated: 2026-12-22T03:53:47Z
---

***

**Source.**
[[discrete_geometry/zhao_2026_jsp_000694_formalization/_index|Qin Zhao]],
[JSP694/Main.lean](https://github.com/Drag0ndddd1118/jsp-000694-formalization/blob/1c3a5374356c07bbdb8499d75fa7e12dd324e2fb/JSP694/Main.lean#L638-L656),
`Erdos838.erdos_838.parts.i`, 14 December 2026.

**Statement.** Let $f(n)$ be the minimum number of subsets in convex
position among $n$ points in the plane with no three collinear. Count
the empty set, singletons and pairs, and allow other points in a
subset's convex hull. For the limit $c$ in
[[discrete_geometry/zhao_2026_jsp_000694_formalization/erdos_838_parts_ii|part (ii)]],

$$
\ln f(n)\sim c(\ln n)^2\qquad(n\to\infty).
$$

**Proof.** The definition `erdos_838.parts.i.answer` uses the same
witness $c$ as part (ii). The
[[discrete_geometry/zhao_2026_jsp_000694_formalization/c_star_pos_and_bounds|lower bound]]
gives $c>0$. Dividing the limit in part (ii) by $c$ gives
$\ln f(n)/(c(\ln n)^2)\to1$, with the denominator positive for $n\ge2$.

**Read status.** Proof verified for part (i). The
[[discrete_geometry/zhao_2026_jsp_000694_formalization/evidence/verify/replay_receipt|kernel replay]]
of 22 December 2026 covers the theorem. The
[[discrete_geometry/zhao_2026_jsp_000694_formalization/evidence/verify/statement_fidelity/grade|graded statement review]]
compared its statement with the claim and manuscript extracts. It had
no separate result page for part (i). The asymptotic does not imply
the one-sided error bound claimed in
[[discrete_geometry/howe_et_al_2026_minimum_number_convex_subsets_planar_point_set/theorem_1|Theorem 1]].

**Bears on.**

- [[../wiki/problems/discrete_geometry/E0838/_index|#838]]
  asks for an estimate of $f(n)$, given here to leading order in its
  logarithm.
