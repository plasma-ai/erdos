---
name: integer_sequences/tripodo_2026_two_sites_per_input/cover
title: Tripodo's covering theorem and least budget
desc: |
  Tripodo proves that $2n$ positions suffice in every positive interval
  of the required length and that the least such budget is at most $2n$.
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T02:47:05Z
---

***

## Statement

Given $n,k\in\mathbb N$, call $k$ sufficient if for every $n$-element
set $A$ of integers at least two and every integer $s\ge0$ there exists
$B\subseteq\{s+1,\ldots,s+\max A\}$ with $|B|\le k$ and
$\prod_{a\in A}a\mid\prod_{b\in B}b$. Take the maximum of the empty set
to be zero. Tripodo states that $2n$ is sufficient for every $n$ and
that the infimum $g(n)$ of the sufficient budgets satisfies $g(n)\le2n$.

**Source.**
[[integer_sequences/tripodo_2026_two_sites_per_input/_index|Tripodo]],
[Unrestricted708.lean](https://github.com/jjtripodo-lgtm/erdos-708-unrestricted/blob/4d3cbb35f8f42a0c0bc2720d5f7fafd251a838aa/Erdos708/Unrestricted708.lean),
`Erdos708.Unrestricted.cover` and `two_n`, with the definitions in
`Erdos708/DeepMind708Spec.lean`.

**Proof pointer.** The file supplies `certificate` from `Stamps.actual`
and `ramp`. It applies `formalConjectures_cover_of_sieve` to the sieve
estimate and gives the least-size bound as `certificate.two_n`. The
direct statement ensures that the set of budgets is nonempty.

**Read status.** Proof verified for both registered declarations.
On 2026-12-22 Plasma AI rebuilt the source on Lean `v4.35.0-rc2`.
Comparator accepted the solution against `Challenge.lean` and the
[[integer_sequences/tripodo_2026_two_sites_per_input/evidence/verify/replay_receipt|kernel replay]]
checked both full dependency closures. The
[[integer_sequences/tripodo_2026_two_sites_per_input/evidence/verify/statement_fidelity/grade|graded statement review]]
confirms that the direct theorem supplies the nonemptiness needed to
interpret the infimum as a sufficient size.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0708/_index|#708]]. Reflection
  for negative intervals and the choice of zero when available extend
  the bound to arbitrary integer shifts. This answers both questions
  of the modified Statement.
