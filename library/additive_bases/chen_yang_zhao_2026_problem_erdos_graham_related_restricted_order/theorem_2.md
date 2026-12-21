---
name: additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order/theorem_2
title: "Theorem 2 on the local criterion for finite restricted order"
desc: |
  The authors claim that a basis has finite restricted order if and only
  if every residue modulo every positive integer is a finite subset sum
  modulo that integer.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.** Chen, Yang and Zhao,
[[additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order/_index|arXiv:2611.33191v2]],
Theorem 2, p. 3, definitions on pp. 1–3 and proof in Section 4, p. 15.

**Statement.** Suppose $A\subseteq\mathbb Z_{\ge0}$ and that for some
$h\ge1$ every sufficiently large integer is a sum of at most $h$ elements
of $A$ with repetitions allowed. The authors claim that the following
conditions are equivalent.

- For some $t\ge1$ every sufficiently large integer is a sum of at most
  $t$ distinct elements of $A$.
- For every integer $q\ge1$ and every residue $r$ modulo $q$, some finite
  subset of $A$ has sum congruent to $r$ modulo $q$.

**Proof.** Necessity follows by taking large representatives. For the
converse,
[[additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order/theorem_3|Theorem 3]]
supplies a common size bound $H$ for the residue representatives. Lemma 2
uses Hegyvári, Hennecart and Plagne's positive density theorem. Lemma 4
uses disjoint representations and Kneser's theorem to find an infinite
progression whose sufficiently large members remain sums of at most $K$
distinct terms after deletion of any $H$ or fewer elements. For each
residue modulo the step, reserve at most $H$ elements to shift the target
into that progression and delete them before representing the remainder.
This gives $K+H$ summands.

**Read status.** Claims checked. Read the theorem, Section 4 and selected
steps of Section 2. The proof has not been verified here.

## Bears on

- [[../wiki/problems/additive_bases/E0338/_index|Problem 338]] asks for
  necessary and sufficient conditions for the restricted order to exist.
