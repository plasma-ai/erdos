---
name: factorials_binomials/white_claude_2026_how_small_can_gcd_get/prime_triples
title: White and Claude's formula for close prime triples
desc: |
  The July report claims that the minimum gcd is $pq$ for increasing gaps
  and $p$ otherwise under a size restriction on the spread of three primes.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[factorials_binomials/white_claude_2026_how_small_can_gcd_get/_index|White and Claude]],
24 July 2026, paragraph beginning “The claim” in the archived page.

**Statement.** Let $p<q<r$ be primes with $p>10(r-p)^2$, and write
$f(n)=\min_{1<k\le n/2}\gcd(n,\binom nk)$. The report claims

$$
f(pqr)=
\begin{cases}
pq & \text{if }r-q>q-p,\\
p & \text{if }r-q\le q-p.
\end{cases}
$$

It also claims infinitely many such triples with increasing gaps, hence
infinitely many composite $n$ with $f(n)>\sqrt n$.

**Proof pointer.** The post refers to a Lucas digit test for the formula.
For existence it describes applying Maynard's theorem to an admissible
tuple with rapidly increasing entries so that three prime positions have
increasing gaps.

**Read status.** Claims checked against the July statement and outline
on 2026-12-20. The complete digit proof is absent from that post.

**Bears on.**
[[../wiki/problems/factorials_binomials/E0700/_index|Problem 700]],
the second question and a family of equality cases in the first.
