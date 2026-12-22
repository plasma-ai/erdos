---
name: discrete_geometry/zhao_2026_jsp_000694_formalization/erdos_838_parts_ii
title: "Erdos838.erdos_838.parts.ii on convergence"
desc: |
  Zhao proves that the logarithm of the minimum number of convex
  subsets, divided by the square of the logarithm of the number of
  points, has a real limit.
created: 2026-12-20T02:34:53Z
updated: 2026-12-22T03:53:47Z
---

***

**Source.**
[[discrete_geometry/zhao_2026_jsp_000694_formalization/_index|Qin Zhao]],
[JSP694/Main.lean](https://github.com/Drag0ndddd1118/jsp-000694-formalization/blob/1c3a5374356c07bbdb8499d75fa7e12dd324e2fb/JSP694/Main.lean#L622-L624),
`Erdos838.erdos_838.parts.ii`, 14 December 2026.

**Statement.** For a finite set $P$ of points of the Euclidean plane, count
all $S\subseteq P$ such that $a\notin\operatorname{conv}(S\setminus\{a\})$
for every $a\in S$. Let $f(n)$ be the infimum of this count over sets $P$
of $n$ points with no three distinct points collinear. The theorem states
that some real $c$ satisfies

$$
\lim_{n\to\infty}\frac{\ln f(n)}{(\ln n)^2}=c.
$$

**Proof.** In `JSP694/Main.lean`, `tendsto_log_f_div_sq` takes convergence
for the normalized logarithm of the minimum cup and cap product, subtracts
a difference tending to zero, then changes from base two to natural logs.

**Read status.** Proof verified for part (ii). The
[[discrete_geometry/zhao_2026_jsp_000694_formalization/evidence/verify/replay_receipt|kernel replay]]
and
[[discrete_geometry/zhao_2026_jsp_000694_formalization/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 cover the limit along all natural numbers. The
review checks that the infimum is attained and equals the greatest
guaranteed count. Positivity follows from the separate
[[discrete_geometry/zhao_2026_jsp_000694_formalization/c_star_pos_and_bounds|lower bound]].
The definitions in `JSP694/Defs.lean`, lines 30–60, and the conclusion
in `JSP694/Main.lean`, lines 622–624, were also compared with the
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/838.lean).

**Bears on.**

- [[../wiki/problems/discrete_geometry/E0838/_index|#838]]
  asks whether this limit exists.
