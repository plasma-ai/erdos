---
name: problems/ramsey_theory/E1182/claims/2007_03_21_nikiforov_rousseau
title: Nikiforov and Rousseau's regular graph obstruction
desc: |
  Almost all connected 100-regular graphs of large order fail to be
  3-good. This gives $F(n)<50n$ and a negative answer to the question
  about divergence of $F(n)/n$.
authors:
- V. Nikiforov
- C. C. Rousseau
status: claimed
claim: disproved
scope: partial
published: 2007-03-21
submitted: null
links:
- url: https://arxiv.org/abs/math/0703653v1
  kind: preprint
  date: 2007-03-21
- url: https://arxiv.org/abs/math/0703653v2
  kind: preprint
  date: 2007-06-25
- url: https://doi.org/10.1007/s00493-009-2409-2
  kind: paper
  date: 2009-06-24
created: 2026-12-20T02:39:15Z
updated: 2026-12-20T02:39:15Z
---

***

**Claim.** Nikiforov and Rousseau show that almost all connected
100-regular graphs $G$ on $n$ vertices have $R(K_3,G)>2n-1$.
For every sufficiently large $n$ there is therefore a counterexample with
$100n/2=50n$ edges to the universal property in
[[problems/ramsey_theory/E1182/_index|Problem 1182]].

**Covers.** The consequence $F(n)\le50n-1$ rules out $F(n)/n\to\infty$.
It does not address the maximum $f(n)$ attained by some good graph.

**Depends on.**
[[../library/ramsey_theory/nikiforov_rousseau_2009_ramsey_goodness_beyond/theorem_5_1|Theorem 5.1]]
uses a balanced blow-up of a five-cycle and expansion of regular graphs.

**Dating.** Theorem 59 of arXiv v1 gives the result on 21 March 2007.
Crossref dates online publication in Combinatorica to 24 June 2009.

**Standing.** Claimed. The statement was checked against both arXiv
versions. The journal text was not inspected and the proof was not
independently verified here.
