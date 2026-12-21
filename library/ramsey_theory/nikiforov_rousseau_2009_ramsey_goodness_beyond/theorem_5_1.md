---
name: ramsey_theory/nikiforov_rousseau_2009_ramsey_goodness_beyond/theorem_5_1
title: Theorem 5.1 on 100-regular graphs
desc: |
  The fraction of connected 100-regular graphs on $n$ vertices that have
  Ramsey number $2n-1$ against the triangle tends to zero.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[ramsey_theory/nikiforov_rousseau_2009_ramsey_goodness_beyond/_index|Nikiforov and Rousseau]],
arXiv v2, Theorem 5.1, p. 31 (Theorem 59, p. 31 in v1).

**Statement.** For a uniformly chosen connected 100-regular graph $G$ on
$n$ labeled vertices, the probability that $R(K_3,G)>2n-1$ tends to one
as $n\to\infty$.

**Proof pointer.** Pages 31–33 of v2 use a balanced blow-up of $C_5$ on
$2n-1$ vertices for the triangle-free color. Any $n$ vertices in the
complement contain two disjoint sets with no edges between them whose
sizes have product at least $n^2/25-O(n)$. The mixing bound and Friedman's
eigenvalue estimate exclude this in almost all 100-regular graphs.

**Read status.** Claims checked against p. 31 of both PDFs. The proof
in v2 was read for structure only.

**Bears on.** Such a witness has $50n$ edges. Thus in
[[../wiki/problems/ramsey_theory/E1182/_index|Problem 1182]] one has
$F(n)\le50n-1$ for all sufficiently large $n$.
