---
name: additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order/theorem_3
title: "Theorem 3 on a common summand bound for all moduli"
desc: |
  The authors claim that local completeness of an asymptotic basis
  implies a single bound on the number of distinct summands needed to
  represent each residue for every modulus.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.** Chen, Yang and Zhao,
[[additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order/_index|arXiv:2611.33191v2]],
Theorem 3, p. 3, proof in Section 3, pp. 10–14.

**Statement.** Suppose $A\subseteq\mathbb Z_{\ge0}$ is an asymptotic basis
of finite ordinary order. Assume that for every integer $q\ge1$, finite
subset sums of $A$ meet every residue class modulo $q$. The authors claim
that there exists $H\ge1$, depending on $A$ alone, such that for every
$q\ge1$ all classes modulo $q$ are attained by sums of at most $H$
distinct members of $A$.

**Proof.** Section 3 compares classes containing infinitely many elements
along the chain of factorial moduli. Equation (8) supplies a translate of
a full residue class using bounded sums of recurrent classes and zero.
The final construction chooses distinct elements from these classes outside
a reserved finite set of representatives.

**Read status.** Claims checked. Read the statement and the setup and
conclusion of Section 3. No proof verification here.

## Bears on

- [[../wiki/problems/additive_bases/E0338/_index|Problem 338]] via the
  proof of
  [[additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order/theorem_2|Theorem 2]].
