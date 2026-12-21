---
name: diophantine_problems/kamegai_2026_pairwise_coprime_nonrepresentable_integers_two_coprime_bases/lemma_3
title: Lemma 3 (Antichains in the low rows)
desc: |
  Kamegai states a uniqueness lemma for a congruence in a rectangle of
  exponents under the size hypothesis $p^r<q^s$.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Statement.** In
[[diophantine_problems/kamegai_2026_pairwise_coprime_nonrepresentable_integers_two_coprime_bases/_index|Kamegai's October 2026 preprint]],
Lemma 3 (p. 2), fix coprime integers $p>q\ge2$ and positive integers
$r,s$ with $p^r<q^s$. If $S$ is an antichain in the coordinatewise
order on $\{0,\ldots,r\}\times\{0,\ldots,s-1\}$ and
$\sum_{(i,j)\in S}p^iq^j\equiv p^r\pmod{q^s}$, then $S=\{(r,0)\}$.

**Proof.** Pages 2–3 locate the unique point with second coordinate
zero. If its first coordinate is less than $r$, a descending induction
on columns puts the positive difference between $p^r$ and the sum
strictly below $q^s$, contradicting the congruence.

**Read status.** Claims checked against p. 2. The argument on pp. 2–3
was read in part, without independent verification.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E1110/_index|Problem 1110]]
  uses the size hypothesis omitted from the initial submission sketch.
