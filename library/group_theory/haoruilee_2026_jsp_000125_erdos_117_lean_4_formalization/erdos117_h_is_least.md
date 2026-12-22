---
name: group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos117_h_is_least
title: JSP000125.erdos117H_isLeast
desc: |
  The infimum defining $h(n)$ is itself a valid universal bound
  on the number of Abelian subgroups needed for a cover.
created: 2026-12-22T04:33:25Z
updated: 2026-12-22T04:33:25Z
---

***

**Statement.** For each natural number $n$ and each universe $u$,
let $B_u(n)$ consist of the natural numbers $k$ such that every group
in $u$ having no $n+1$ pairwise noncommuting elements is the union
of at most $k$ Abelian subgroups. Then $h_u(n)=\inf B_u(n)$
belongs to $B_u(n)$ and is its least element. The subgroups may overlap
and may depend on the group.

**Source.**
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/_index|JSP-000125]],
`JSP000125/Defs.lean`, lines 44–45, 100–101, 109–111 and 172–174,
and `JSP000125/Main.lean`, lines 1382–1395.

**Proof pointer.** At $n=0$ even a singleton violates the hypothesis,
so $0$ is a valid bound. For $n\ge1$ the proof obtains a finite bound
from `erdos117_universal_upper_bound`. Thus $B_u(n)$ is nonempty, and
its natural infimum is a member. For positive $n$ the trivial group
forces $h_u(n)\ge1$. Some group must require that many subgroups,
since otherwise $h_u(n)-1$ would also belong to $B_u(n)$.

**Read status.** Proof verified for `JSP000125.erdos117H_isLeast`
by the
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/evidence/verify/replay_receipt|kernel replay]]
and the
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026. The review compared this statement
with the problem and claim as part of the four targets. It had no
separate result page for this theorem.

**Bears on.**

- [[../wiki/problems/group_theory/E0117/_index|Problem 117]] asks about
  the least universal bound. The theorem identifies it with the supremum
  in Lecomte's claim for $n\ge1$.
