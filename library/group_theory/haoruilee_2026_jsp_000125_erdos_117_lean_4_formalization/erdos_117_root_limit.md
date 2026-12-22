---
name: group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos_117_root_limit
title: JSP000125.erdos_117_root_limit
desc: |
  The Lean proof shows that the $n$th root of the universal Abelian
  covering number tends to $\sqrt2$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T04:33:25Z
---

***

**Statement.** For the least universal number $h(n)$ of Abelian subgroups
covering a group with at most $n$ pairwise noncommuting elements, in
each universe,
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/_index|JSP-000125]]
proves $h(n)^{1/n}\to\sqrt2$ as $n\to\infty$.
See `JSP000125/Main.lean`, lines 1472–1474.

**Proof pointer.** The proof applies
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos_117_sharp_asymptotic|the logarithmic estimate]]
to bound the absolute difference between $(\log_2 h(n))/n$ and $1/2$
by $C(\log_2(n+2))^3/\sqrt n$, which tends to zero. Since $h(n)>0$
for $n\ge1$, raising $2$ to the power $(\log_2 h(n))/n$ gives
$h(n)^{1/n}$. Continuity gives the limit $2^{1/2}$.

**Read status.** Proof verified for `JSP000125.erdos_117_root_limit`
by the
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/evidence/verify/replay_receipt|kernel replay]]
and the
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026.

**Bears on.**

- [[../wiki/problems/group_theory/E0117/_index|Problem 117]], the exponential
  rate.
