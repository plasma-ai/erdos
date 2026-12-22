---
name: integer_sequences/tripodo_2026_two_sites_per_input/signed
title: Tripodo's signed interval theorem
desc: |
  The bound of two selections per input extends to any interval of $W$
  consecutive integers when every input lies in $[1,W]$.
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T02:47:05Z
---

***

## Statement

For every $W\in\mathbb N$, every $A\subseteq\{1,\ldots,W\}$ and every
$z\in\mathbb Z$, Tripodo states that there is a set
$B\subseteq[z,z+W)\cap\mathbb Z$ such that
$|B|\le2|A|$ and $\prod_{a\in A}a\mid\prod_{b\in B}b$ in $\mathbb Z$.

**Source.**
[[integer_sequences/tripodo_2026_two_sites_per_input/_index|Tripodo]],
[Unrestricted708.lean](https://github.com/jjtripodo-lgtm/erdos-708-unrestricted/blob/4d3cbb35f8f42a0c0bc2720d5f7fafd251a838aa/Erdos708/Unrestricted708.lean),
`Erdos708.Unrestricted.signed`.

**Proof pointer.** The declaration applies `certificate.signed` with the
same numerical inputs as the
[[integer_sequences/tripodo_2026_two_sites_per_input/cover|positive-interval theorem]].

**Read status.** Claims checked in Lean. The declaration `signed` was
outside the replay. Its conclusion follows from `cover` by the
[[integer_sequences/tripodo_2026_two_sites_per_input/evidence/verify/statement_fidelity/report|reviewed reduction]].
Remove $1$ from the input if present and use the empty selection if
nothing remains. Select zero if available. Otherwise reflect a negative
interval to a positive one and use a subinterval of length equal to the
largest remaining input. Reflecting the selection back preserves
divisibility.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0708/_index|#708]] follows with
  $W=\max A$ for nonempty $A$ whose elements are at least two.
