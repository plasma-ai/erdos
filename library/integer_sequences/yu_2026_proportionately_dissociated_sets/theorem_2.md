---
name: integer_sequences/yu_2026_proportionately_dissociated_sets/theorem_2
title: Theorem 2 on dissociation in the integers
desc: |
  Claims that a subset of the integers with extraction fraction $\delta$
  has a partition into at most $2^{336}/\delta$ dissociated sets.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Statement.**
[[integer_sequences/yu_2026_proportionately_dissociated_sets/_index|Yu, Theorem 2]],
p. 2. Let $A\subseteq\mathbb Z$ and $0<\delta\le1$. Suppose every finite
$W\subseteq A$ contains a dissociated subset of size at least $\delta|W|$.
Then $A$ is claimed to have a partition into at most $2^{336}/\delta$
dissociated sets, giving an affirmative answer to
[[../wiki/problems/integer_sequences/E0774/_index|Problem 774]].

**Proof pointer.** Section 5.4 applies the coloring criterion of Lemma 10
with the completion estimate (5.5). The resulting at most $256/\delta$
classes have extraction fraction $1/2$ by Lemma 11. On each, the bound in
[[integer_sequences/yu_2026_proportionately_dissociated_sets/theorem_1|Theorem 1]]
with $m=64$ is $2^{328}$. Disjoint palettes and the compactness argument
of Section 4 give the stated count.

**Read status.** Claims checked against p. 2 and the count in Section 5.4
on 2026-12-20. The input lemmas were not verified.
