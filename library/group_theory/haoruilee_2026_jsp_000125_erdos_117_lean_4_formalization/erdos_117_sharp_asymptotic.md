---
name: group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos_117_sharp_asymptotic
title: JSP000125.erdos_117_sharp_asymptotic
desc: |
  The Lean development states an error bound for $\log_2 h(n)-n/2$
  uniform in positive integers $n$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** In
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/_index|JSP-000125]],
`JSP000125/Defs.lean` defines $h(n)$ as the least natural number of
Abelian subgroups sufficient to cover every group in a given universe
in which every set of more than $n$ elements has two distinct commuting
members. Infinite groups are included. In `JSP000125/Main.lean`, lines
1428–1432, the theorem states that there is a real $C>0$ such that for
every integer $n\ge1$,

$$
|\log_2 h(n)-n/2|\le C\sqrt n\,(\log_2(n+2))^3.
$$

**Proof pointer.** The proof uses `erdos117_universal_upper_bound`,
the equality across universes and a lower estimate from extraspecial
$2$-groups. The least-bound assertion is explicit in `erdos117H_isLeast`.

**Read status.** Claims checked on 20 December 2026 against the definitions
and theorem. The opening deduction was read. No build or replay was made.

**Bears on.**

- [[../wiki/problems/group_theory/E0117/_index|Problem 117]], the August
  estimate.
