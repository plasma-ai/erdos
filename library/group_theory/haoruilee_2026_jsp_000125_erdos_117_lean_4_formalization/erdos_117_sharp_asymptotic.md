---
name: group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos_117_sharp_asymptotic
title: JSP000125.erdos_117_sharp_asymptotic
desc: |
  The Lean proof bounds $|\log_2 h(n)-n/2|$ by a constant times
  $\sqrt n\,(\log_2(n+2))^3$ for every integer $n\ge1$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T04:33:25Z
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

**Proof pointer.** The
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos117_h_univ_eq|equality across universes]]
lets one work in universe zero. In `erdos117_universal_upper_bound`
the proof reduces to a finite group $H$ and chooses a nilpotent normal
subgroup $F$ of quasipolynomial index. A cover of $F$ by $k$ Abelian
subgroups gives a cover of $H$ by at most $[H:F]nk$. The logarithms
of the index and $n$ fit within the error term in the bound for
$\log_2 k$. The
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos117_h_is_least|least-bound theorem]]
transfers the upper estimate to $h(n)$. Extraspecial $2$-groups for
$n\ge3$ and the cases $n=1,2$ give
$h(n)\ge2^{\lfloor(n-1)/2\rfloor}$.

**Read status.** Proof verified for `JSP000125.erdos_117_sharp_asymptotic`
by the
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/evidence/verify/replay_receipt|kernel replay]]
and the
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026. The estimate determines the
[[group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/erdos_117_root_limit|exponential base]].
The verification does not establish optimality of the error.

**Bears on.**

- [[../wiki/problems/group_theory/E0117/_index|Problem 117]], the August
  estimate.
