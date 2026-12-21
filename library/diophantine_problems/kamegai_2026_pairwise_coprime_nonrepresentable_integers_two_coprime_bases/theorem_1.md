---
name: diophantine_problems/kamegai_2026_pairwise_coprime_nonrepresentable_integers_two_coprime_bases/theorem_1
title: Theorem 1 (The three remaining pairs)
desc: |
  Kamegai claims an infinite pairwise coprime family of exceptions prime to
  $pq$ for each of $(p,q)=(5,2),(9,2),(5,3)$.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Statement.** In
[[diophantine_problems/kamegai_2026_pairwise_coprime_nonrepresentable_integers_two_coprime_bases/_index|Kamegai's October 2026 preprint]],
Theorem 1 (p. 1), take $(p,q)$ equal to $(5,2)$, $(9,2)$ or $(5,3)$.
There is an infinite sequence of pairwise coprime positive integers,
each coprime to $pq$, none expressible as a sum of distinct terms $p^iq^j$
with $i,j\ge0$ and no term dividing another.

**Proof.** On pp. 3–4 take $c=3,5,2$ respectively and form
$p^r+cq^s$ with $p^r<q^s<(p-1)p^r/c$. The
[[diophantine_problems/kamegai_2026_pairwise_coprime_nonrepresentable_integers_two_coprime_bases/lemma_3|low-row lemma]]
forces a representation to contain $p^r$, leaving a representation of
$c$ after division by $q^s$. This is impossible. Taking $r,s$ multiples
of common periods modulo the product of earlier choices makes each
new integer congruent to $1+c$ modulo that product. Every prime of
$1+c$ divides $pq$.

**Read status.** Claims checked against p. 1 and the proof on p. 4.
The construction was read without independent verification.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E1110/_index|Problem 1110]]
  asks for coprime exceptions, and the sequence meets both readings.
