---
name: integer_sequences/rian_t_2026_erdos_708/erdos708_int
title: Rian-T's signed interval product bound
desc: |
  States that twice the input size suffices for arbitrary integer shifts
  even when one is allowed among the inputs.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

For every integer $X\ge0$, every $A\subseteq\{1,\ldots,X\}$ and every
integer $m$ there exists $B\subseteq[m,m+X)\cap\mathbb Z$ with
$|B|\le2|A|$ and $\prod_{a\in A}a\mid\prod_{b\in B}b$.

**Source.** [[integer_sequences/rian_t_2026_erdos_708/_index|Rian-T]],
[manuscript](https://github.com/Rian-T/erdos-708/blob/d14b226db70f2bdb6c8d6d23ed21eea59cb3c69f/paper/Erdos708.pdf),
Section 1, theorem on p. 1, and
[Erdos708.lean](https://github.com/Rian-T/erdos-708/blob/d14b226db70f2bdb6c8d6d23ed21eea59cb3c69f/formal/Erdos708.lean),
`erdos708_int`.

**Proof pointer.** The proof treats empty inputs and intervals containing
zero directly. Otherwise reflection reduces it to `Interval708.interval`.
There the proof splits the primes, chooses positions, constructs a
fractional cover with required positions and repairs the rounded cover.
Sections 2–4 of the manuscript supply the comparison estimates used in
Sections 5–6.

**Read status.** Claims checked in the manuscript and Lean. The reduction
and outline were read without checking the proof.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0708/_index|#708]] takes
  $X=\max A$ and excludes one.
