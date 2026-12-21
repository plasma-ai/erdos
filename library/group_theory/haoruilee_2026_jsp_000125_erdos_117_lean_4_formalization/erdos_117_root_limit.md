---
name: group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos_117_root_limit
title: JSP000125.erdos_117_root_limit
desc: |
  The development states that the $n$th root of the universal Abelian
  covering number tends to $\sqrt2$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** For the least universal number $h(n)$ of Abelian subgroups
covering a group with at most $n$ pairwise noncommuting elements, in
each universe,
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/_index|JSP-000125]]
claims $h(n)^{1/n}\to\sqrt2$ as $n\to\infty$.
See `JSP000125/Main.lean`, lines 1472–1474.

**Proof pointer.** The proof applies
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos_117_sharp_asymptotic|the logarithmic estimate]]
to bound the difference between $(\log_2 h(n))/n$ and $1/2$ and uses
positivity of $h(n)$ for $n\ge1$.

**Read status.** Claims checked on 20 December 2026 against the theorem and
its definitions. The first proof steps were read. No build or replay was
made here.

**Bears on.**

- [[../wiki/problems/group_theory/E0117/_index|Problem 117]], the exponential
  rate.
