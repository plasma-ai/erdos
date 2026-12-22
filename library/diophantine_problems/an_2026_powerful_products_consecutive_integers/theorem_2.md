---
name: diophantine_problems/an_2026_powerful_products_consecutive_integers/theorem_2
title: Theorem 2 on restricted triples
desc: |
  An claims that the only centers of triples of consecutive positive
  integers whose product has no prime greater than three occurring
  exactly once are $2,3,49$.
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T15:17:49Z
---

***

**Theorem 2.** Let $P(m)$ be the product of the primes dividing $m$ exactly
once. For every integer $N\ge2$,
[[diophantine_problems/an_2026_powerful_products_consecutive_integers/_index|An's first manuscript]],
p. 1, states

$$
P(N^3-N)\mid6\quad\Longleftrightarrow\quad N\in\{2,3,49\}.
$$

It also claims to exclude powerful products of any $3$ to $12$ consecutive
positive integers.

**Proof pointer.** Sections 2–3 combine a height comparison with finite
searches for the center $N$. In a powerful product any prime occurring just
once in one term must occur in another. Marking repeated residue classes
for primes at least five leaves an unmarked triple for these lengths. The
classification then restricts its center to the three indicated values.

**External results.** Theorem 10.2 of OpenAI's *Absolute spectral
height inequalities on the projective line* is used with orders
supported on the automorphisms fixing $\mathbb Q(\sqrt3)$. Lemma
10.3 reduces the coefficient field. The
[[../wiki/problems/diophantine_problems/E0137/claims/evidence/verify/spectral_estimates/report|focused review]],
Part I, checks the application and the denominator-one local and
geometric inputs from *The Erdős–Mollin–Walsh conjecture and gaps
in powerful progressions*. The review verifies only parts of the
proof of the global inequality in Theorem 10.2.

**Read status.** Proof verified on the specified external premises.
The [[../wiki/problems/diophantine_problems/E0137/claims/evidence/verify/whole_claim/report|review]]
and [[../wiki/problems/diophantine_problems/E0137/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026 UTC cover the local estimates, the three center
searches, the converse and the covering argument. The estimates
for $N\ge2^{44}$ retain the smaller centers in the searches. The
square branch coprime to six leaves $N=7^2$, and the other branches
leave only $2$ and $3$. On those premises this excludes the short blocks in
[[../wiki/problems/diophantine_problems/E0137/_index|Problem 137]].
