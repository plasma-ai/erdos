---
name: additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order/theorem_1
title: "Theorem 1 on bases surviving finite deletions"
desc: |
  Chen, Yang and Zhao claim that finite ordinary order after every finite
  deletion implies finite restricted order.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.** Chen, Yang and Zhao,
[[additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order/_index|arXiv:2611.33191v2]],
Theorem 1, p. 2, proof in Section 5, pp. 16–17.

**Statement.** Let $A$ be a set of nonnegative integers. Suppose that for
each finite $F\subseteq A$ there is $h_F$ such that every sufficiently
large integer is a sum of at most $h_F$ elements of $A\setminus F$ with
repetition allowed. The authors claim that for some $t$ every sufficiently
large integer is a sum of at most $t$ distinct elements of $A$.

**Proof.** Each tail must have greatest common divisor one. For a fixed
modulus $q$, the classes containing infinitely many elements of $A$ must
therefore generate $\mathbb Z/q\mathbb Z$, since all other classes together
contain only finitely many elements. Choose nonnegative coefficients for
each desired residue and realize repeated classes using distinct elements.
Apply
[[additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order/theorem_2|Theorem 2]].

**Read status.** Claims checked. Read the hypothesis and conclusion and
the argument in Section 5 without verifying the proof.

## Bears on

- [[../wiki/problems/additive_bases/E0338/_index|Problem 338]] asks for an
  existence criterion. This gives a sufficient condition.
