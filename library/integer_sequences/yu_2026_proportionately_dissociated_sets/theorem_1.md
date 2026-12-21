---
name: integer_sequences/yu_2026_proportionately_dissociated_sets/theorem_1
title: Theorem 1 on dissociation in abelian groups
desc: |
  Claims a finite partition into dissociated sets with a bound depending
  only on the extraction fraction in an arbitrary abelian group.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Statement.**
[[integer_sequences/yu_2026_proportionately_dissociated_sets/_index|Yu, Theorem 1]],
p. 1. Let $A$ be any subset of an abelian group. For some $0<\delta\le1$
suppose every finite $W\subseteq A$ contains a dissociated subset of size
at least $\delta|W|$, where distinct finite subsets, including the empty
set, must have different sums. Put $m=\lceil32/\delta\rceil$. The claimed
partition of $A$ has at most $4m\,2^{5m}$ dissociated classes.

**Proof pointer.** Sections 2–3 assign tentative labels to points in
layers. A signed relation in one color is tested at a layer maximizing
the number of its terms there times $2^{-i}$ for layer $i$. The argument
counts records of changes of layer to bound the number of colors needed.
Section 4 passes to arbitrary sets by compactness of the product of the
finite color spaces.

**Read status.** Claims checked against p. 1 on 2026-12-20, with the
overview and the extension to infinite sets read for the argument. No
proof verification.
