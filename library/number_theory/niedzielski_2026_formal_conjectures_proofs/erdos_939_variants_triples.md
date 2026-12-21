---
name: number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_939_variants_triples
title: Erdos939.erdos_939.variants.triples
desc: |
  Niedzielski's Lean theorem states that there are infinitely many
  coprime triples of positive 3-powerful integers satisfying $a+b=c$.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Skyler Niedzielski,
[[number_theory/niedzielski_2026_formal_conjectures_proofs/_index|formal-conjectures-proofs]],
[FormalConjecturesProofs/Erdos939PowerfulSumsFC.lean](https://github.com/ChironTheCentaur/formal-conjectures-proofs/blob/1b6a767a78688d7b6eec732ea62e65cc127d3fb7/FormalConjecturesProofs/Erdos939PowerfulSumsFC.lean),
lines 49–54 and 715–734, in the version registered by
[Palomar](https://palomar-registry.org/entry?id=PALOMAR-2026-12-12-000038&version=1)
on 12 December 2026. The file header gives Apache 2.0 (read 20 December
2026).

**Statement.** Infinitely many ordered triples of positive integers
$(a,b,c)$ have $a+b=c$, $\gcd(a,b,c)=1$, and every prime dividing a
term divides it to order at least three.

**Proof.** The file uses Nitaj's recurrence from
$2^3\cdot3^5\cdot73^3+271^3=919^3$. In `nitajSeq` the third coordinate
increases strictly, giving an injection from the natural numbers.

**Read status.** Claims checked in the definitions and theorem. The
construction outline and infinitude step were read. No build or proof
audit was made here.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0939/_index|Problem 939]]
  asks for precisely this infinitude in its last question.
