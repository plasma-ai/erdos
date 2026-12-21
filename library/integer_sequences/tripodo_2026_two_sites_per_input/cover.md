---
name: integer_sequences/tripodo_2026_two_sites_per_input/cover
title: Tripodo's covering theorem and least budget
desc: |
  States that 2n positions suffice in every positive interval of the
  required length and that the least such budget is at most 2n.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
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

**Read status.** Claims checked against the Lean statements and definitions.
The certificate and its use were not verified.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0708/_index|#708]] asks for this
  bound with arbitrary integer shifts, also covered by the
  [[integer_sequences/tripodo_2026_two_sites_per_input/signed|signed theorem]].
