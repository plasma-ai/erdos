---
name: number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_939_variants_infinite_of_six_le
title: Erdos939.erdos_939.variants.infinite_of_six_le
desc: |
  Niedzielski's Lean theorem states infinitude of jointly coprime sets
  of $r-2$ positive $r$-powerful numbers with $r$-powerful sum for $r\ge6$.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Skyler Niedzielski,
[[number_theory/niedzielski_2026_formal_conjectures_proofs/_index|formal-conjectures-proofs]],
[FormalConjecturesProofs/Erdos939PowerfulSumsFC.lean](https://github.com/ChironTheCentaur/formal-conjectures-proofs/blob/1b6a767a78688d7b6eec732ea62e65cc127d3fb7/FormalConjecturesProofs/Erdos939PowerfulSumsFC.lean),
lines 49–62 and 505–521, in the version registered by
[Palomar](https://palomar-registry.org/entry?id=PALOMAR-2026-12-12-000038&version=1)
on 12 December 2026. The file header gives Apache 2.0 (read 20 December
2026).

**Statement.** For each integer $r\ge6$ there are infinitely many sets
of $r-2$ distinct positive integers of joint gcd one such that each
member and their sum are divisible by the $r$th power of every prime
dividing the respective number.

**Proof.** The file uses the binomial construction with
$B=(2^{r+1})!$. Given a finite list, it chooses a prime $q>3B$ above
every sum on the list and constructs a set with sum $(q^r+B^r)^r$.
The file derives the negation of universal finiteness at $r=6$ and the
existence statements for $r=7,8$ directly from this result.

**Read status.** Claims checked in the definitions and theorem. The
last proof step and three corollaries were read. No build or proof audit
was made here.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0939/_index|Problem 939]]
  asks for existence and finiteness for each $r\ge4$. This covers $r\ge6$.
