---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_876_parts_i
title: Erdos876.erdos_876.parts.i
desc: |
  Leung's Lean statement excludes an infinite sum-free sequence of positive
  integers whose $n$th gap is less than $n$ for all sufficiently large $n$.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Mira Leung,
[Erdős Problem 876, Part (i) (Disproof)](https://github.com/miraleung/formal-conjectures-proofs/tree/7cf6c8a74b007417e4252bd9a7b4db1e8b0da5ee/erdos-876-parts-i)
in
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/_index|Formal Conjectures Proofs]].
The
[formal-conjectures submission](https://github.com/google-deepmind/formal-conjectures/pull/8873)
opened on 1 December 2026. The
[Palomar registration](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000003&version=1)
of 8 December identifies the version read. Its `formalization.yaml`
credits Gemini with assistance and gives Apache 2.0, as do the source
headers (read 20 December 2026).

**Statement.** Let $A=\{a_1<a_2<\cdots\}$ be an infinite set of positive
integers with no term equal to a sum of distinct smaller members. Leung
claims that $a_{n+1}-a_n\ge n$ infinitely often. In `Challenge.lean` and
`Solution.lean` the theorem excludes an eventual strict upper bound of
$n$ on `gap A n`. The enumeration starts at zero, so subtracting the
entry at $n-1$ from the entry at $n$ gives exactly the displayed gap.

**Proof pointer.** In `Erdos876PartsI/Proof.lean`,
`erdos_876_parts_i_proof` uses `exists_good_partition` and
`contradiction_of_good_partition`. The partition separates modular
coverage and irrational frequencies. The argument combines tools of Fan
and Griesmer with results of Eggleston and Burr and Erdős to represent a
member of a reserved infinite subset as a sum from the other classes.
Leung describes this argument as independent of Korsky's integral test.

**Read status.** Claims checked on 20 December 2026 against `Challenge.lean`,
`Solution.lean` and the final theorem in `Proof.lean`. The project metadata
and final assembly were read. No build or proof check was made here.

**Bears on.** This gives the claimed negative answer to the second question
of [[../wiki/problems/additive_combinatorics/E0876/_index|Problem 876]].
It does not assert that the gap divided by $n$ has infinite limsup.
