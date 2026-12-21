---
name: analysis/plby_2026_lean_proofs/erdos_117
title: Erdos117.erdos_117 on Abelian covers
desc: |
  Alexeev's Lean development states the logarithmic estimate and root
  limit from Lecomte's August paper, for arbitrary groups.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Boris Alexeev's
[[analysis/plby_2026_lean_proofs/_index|lean-proofs]],
[`src/latest/ErdosProblems/Erdos117.lean`](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/ErdosProblems/Erdos117.lean),
lines 240–247, Lean 4.33.0. The file names no formal author. It credits
Guillaume Lecomte's
[sixth Zenodo version](https://doi.org/10.5281/zenodo.22033543).
Alexeev's commit dates to 26 August 2026. The development was public by
the
[16 November report](https://erdosproblemaday.com/day/117-abelian-covers-h-n-exact-refereed).
Neither this file nor `Erdos117/Basic.lean` states a license and the
repository root has no license file at the revision read.

**Statement.** Write $h(n)$ for the least universal number of Abelian
subgroups covering a group whose finite pairwise noncommuting sets all have
size at most $n$. The definition ranges over all groups in a given universe,
including infinite groups, and allows infinity as the infimum of an empty
set of bounds. The theorem states finiteness for every $n\in\mathbb N$,
$h(n)\ge2^{\lfloor(n-1)/2\rfloor}$ for $n\ge1$, and, as $n\to\infty$,

$$
\log_2 h(n)=n/2+O(\sqrt n\,(\log(n+2))^3),
\qquad h(n)^{1/n}\to\sqrt2.
$$

**Proof pointer.** The final conjunction uses `h_lt_top`, `lower_bound_h`,
`h_log_asymptotic` and `h_root_limit`. The file describes a reduction to
class two via centralizers for the upper estimate.

**Read status.** Claims checked on 20 December 2026 against the theorem
and the definitions in this file and `Erdos117/Basic.lean`. The top-level
deduction was read. No Lean code was built or replayed here.

**Bears on.**

- [[../wiki/problems/group_theory/E0117/_index|Problem 117]], the exponential
  rate.
