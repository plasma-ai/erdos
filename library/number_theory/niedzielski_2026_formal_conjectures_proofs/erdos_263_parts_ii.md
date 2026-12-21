---
name: number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_263_parts_ii
title: Erdos263.erdos_263.parts.ii
desc: |
  The Lean theorem denies that all strictly increasing irrationality sequences
  have $n$th roots tending to infinity.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Skyler Niedzielski,
[[number_theory/niedzielski_2026_formal_conjectures_proofs/_index|formal-conjectures-proofs]],
[FormalConjecturesProofs/Erdos263IrrationalitySeqFC.lean](https://github.com/ChironTheCentaur/formal-conjectures-proofs/blob/7d4eaab86231d7713825c2097e1280beb2075930/FormalConjecturesProofs/Erdos263IrrationalitySeqFC.lean),
lines 18–23 and 542–580, in the version registered by
[Palomar](https://palomar-registry.org/entry?id=PALOMAR-2026-12-15-000015&version=1)
on 15 December 2026. The registry identifies `LICENSE` as Apache-2.0
(record read 2026-12-20).

**Statement.** There exists a strictly increasing sequence of positive
integers $a_n$ such that for every positive integer sequence $b_n$ with
$a_n/b_n\to1$ the sum $\sum_{n\ge0}1/b_n$ is irrational, but
$a_n^{1/n}$ does not tend to infinity. The file states this as the negation
of the universal implication.

**Proof.** The file imports Mathlib. The sequence `seqA` starts block $k$
at index $N_k$ with $2^{E_k}$ and takes $E_k+2$ consecutive values.
Here $N_0=0$, $E_0=2$ and

$$
N_{k+1}=N_k+E_k+2,\qquad
E_{k+1}=2((E_k+2)N_{k+1}+k+10).
$$

The argument in `not_rat_of_bounds` compares the positive tail beyond a
block with a lower bound from clearing denominators if the sum were
rational. The comparison uses eventual bounds $a_n/2\le b_n\le 2a_n$.
The last index $m=N_{k+1}-1$ satisfies $a_m\le2^m$, contradicting eventual
growth of the roots beyond $2$.

**Read status.** Claims checked. The definition, construction, summability
step and final contradiction were read. No build or proof audit was made.

**Bears on.**

- [[../wiki/problems/irrationality/E0263/_index|Problem 263]] asks for this
  growth condition in its
  second question.
