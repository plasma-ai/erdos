---
name: number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_1189_parts_iv
title: Erdos1189.erdos_1189.parts.iv
desc: |
  The Lean theorem deduces infinitely many examples from Sun's family.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Skyler Niedzielski,
[[number_theory/niedzielski_2026_formal_conjectures_proofs/_index|formal-conjectures-proofs]],
[FormalConjecturesProofs/Erdos1189FC.lean](https://github.com/ChironTheCentaur/formal-conjectures-proofs/blob/6ae55c74e39741652d5c8a33a0b3fd84185253c7/FormalConjecturesProofs/Erdos1189FC.lean),
lines 19–24 and 482–493. The file dates to 1 December 2026. The version read
was registered by
[Palomar](https://palomar-registry.org/entry?id=PALOMAR-2026-12-04-000053&version=1)
on 4 December 2026. The repository's `LICENSE` gives Apache-2.0
(read 2026-12-20).

**Statement.** There are infinitely many natural numbers $n$ whose divisors
greater than one form an irreducible covering set. For each such set a
choice of one residue per modulus covers every integer, and no proper
subset permits any such choice.

**Proof.** For any bound $B$, choose a prime $p\ge\max(3,B+1)$.
Apply
[[number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_1189_variants_sun|Sun's theorem]]
to this odd prime. The resulting integer $2^{p-1}p$ exceeds $B$.

**Read status.** Claims checked. The definitions, theorem and
deduction were read. The file was neither built nor replayed here.

**Bears on.**

- [[../wiki/problems/covering_systems/E1189/_index|Problem 1189]] asks exactly
  this in question four.
