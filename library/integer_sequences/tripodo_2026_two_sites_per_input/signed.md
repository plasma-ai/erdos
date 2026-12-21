---
name: integer_sequences/tripodo_2026_two_sites_per_input/signed
title: Tripodo's signed interval theorem
desc: |
  States a bound of two selections per input in any interval of W integers
  when every input lies in [1,W].
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

For every $W\in\mathbb N$, every $A\subseteq\{1,\ldots,W\}$ and every
$z\in\mathbb Z$, Tripodo claims there is a set
$B\subseteq[z,z+W)\cap\mathbb Z$ such that
$|B|\le2|A|$ and $\prod_{a\in A}a\mid\prod_{b\in B}b$ in $\mathbb Z$.

**Source.**
[[integer_sequences/tripodo_2026_two_sites_per_input/_index|Tripodo]],
[Unrestricted708.lean](https://github.com/jjtripodo-lgtm/erdos-708-unrestricted/blob/4d3cbb35f8f42a0c0bc2720d5f7fafd251a838aa/Erdos708/Unrestricted708.lean),
`Erdos708.Unrestricted.signed`.

**Proof pointer.** The declaration applies `certificate.signed` with the
same numerical inputs as the
[[integer_sequences/tripodo_2026_two_sites_per_input/cover|positive-interval theorem]].

**Read status.** Claims checked in Lean. The final application was read
without verifying the argument.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0708/_index|#708]] follows with
  $W=\max A$ for nonempty $A$ whose elements are at least two.
