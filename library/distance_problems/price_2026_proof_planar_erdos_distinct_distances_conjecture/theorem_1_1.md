---
name: distance_problems/price_2026_proof_planar_erdos_distinct_distances_conjecture/theorem_1_1
title: "Theorem 1.1 on planar distinct distances"
desc: |
  Price claims that every planar set of $n\ge2$ points determines at least
  $c n/\sqrt{\log n}$ distinct positive distances for an absolute $c>0$.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.**
[[distance_problems/price_2026_proof_planar_erdos_distinct_distances_conjecture/_index|Price]],
[Hexagon 2612.03581v1](https://hexagonmath.org/pdf/2612.03581v1), p. 2,
Theorem 1.1.

**Statement.** There is an absolute $c>0$ such that for every integer $n\ge2$
and every set $P$ of $n$ distinct points in the Euclidean plane,

$$
D(P)=|\{|x-y|:x,y\in P,\ x\ne y\}|\ge c\,n/\sqrt{\log n}.
$$

**Proof.** Section 1.2, pp. 2–3, supposes that $D(P)\sqrt{\log(2n)}/n$
tends to zero along a sequence. Assertions A and B put a positive fraction
of the points, after a similarity, in a number field with bounds on the
degree, denominators and coordinates under its embeddings. Assertion C
repeatedly replaces the parameter $T$ controlling these bounds by $\sqrt T$
while retaining a positive fraction of the original set. Assertion D counts
segments by sieving with conjugate prime ideals. The stopping point is
chosen so that the loss in that count is small enough to contradict the
assumed decay.

**Read status.** Claims checked against the statement and notation on the
printed page. The deduction from Assertions A–D was read, together with the
outline of the sieve. The assertions themselves were not verified.

**Bears on.**

- [[../wiki/problems/distance_problems/E0089/_index|#89]]
  asks whether this bound holds for all
  planar point sets.
