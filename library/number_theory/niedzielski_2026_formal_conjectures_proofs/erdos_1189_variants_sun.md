---
name: number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_1189_variants_sun
title: Erdos1189.erdos_1189.variants.sun
desc: |
  Niedzielski formalizes Sun's family of irreducible covering sets formed by
  divisors.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Skyler Niedzielski,
[[number_theory/niedzielski_2026_formal_conjectures_proofs/_index|formal-conjectures-proofs]],
[FormalConjecturesProofs/Erdos1189FC.lean](https://github.com/ChironTheCentaur/formal-conjectures-proofs/blob/6ae55c74e39741652d5c8a33a0b3fd84185253c7/FormalConjecturesProofs/Erdos1189FC.lean),
lines 19–24 and 467–469. The file dates to 1 December 2026. The version read
was registered by
[Palomar](https://palomar-registry.org/entry?id=PALOMAR-2026-12-04-000053&version=1)
on 4 December 2026. The repository's `LICENSE` gives Apache-2.0
(read 2026-12-20).

**Statement.** For every odd prime $p$, let $M$ consist of all divisors
greater than one of $2^{p-1}p$. Sun's theorem says that one can assign one
residue class to each modulus in $M$ so as to cover $\mathbb Z$, whereas
no choice of residues for a proper subset of $M$ can do so.

**Proof.** In `isCoveringSet_sun` the powers $2^j$ use residue
$2^{j-1}$. Multiples of $2^{p-1}$ are covered by the classes modulo
$2^rp$ with residue $0$ modulo $2^r$ and $r$ modulo $p$, $0\le r<p$.
For irreducibility see `not_isCoveringSet_ssubset_sun`, which counts the
classes available to cover lifts of residues modulo $2^{p-1}$. The file
imports Mathlib.

**Read status.** Claims checked. The definitions, statement and
portions of both arguments were read without a build or replay.

**Bears on.**

- [[../wiki/problems/covering_systems/E1189/_index|Problem 1189]] asks for an
  infinite family in the
  fourth question.
