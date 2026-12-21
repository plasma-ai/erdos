---
name: distance_problems/desai_2026_rational_distance_sets_euclidean_space/theorem_2_1
title: "Theorem 2.1 on strong Bombieri–Lang"
desc: |
  Desai cites OpenAI for finiteness of rational points off the geometric
  exceptional set over each finitely generated extension of the base field.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Source.** Aryan Desai,
[[distance_problems/desai_2026_rational_distance_sets_euclidean_space/_index|arXiv:2612.20755v1]],
§2, pp. 2–3, Theorem 2.1, attributed to OpenAI [5], Theorem C(i).

## Statement

Let $K$ be a finitely generated field of characteristic zero and let
$X/K$ be geometrically integral, projective and of general type. Over
$\overline K$, let $E(X)$ be the union of all positive-dimensional
integral subvarieties of $X_{\overline K}$ that are not of general type.
Write $U=X\setminus E(X)$ using the descent of this locus to $K$.
The statement is that for each finitely generated extension $K'/K$,
$U(K')$ is finite.

## Proof pointer

Desai uses the empty-boundary case of OpenAI's unrefereed
[*Vojta's conjecture and strong Bombieri–Lang*, Theorem C(i)](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L436-L452),
11 December 2026 edition. For properness and closedness of $E(X)$
he cites [5], Theorem 14.1. Section 2 defines general type by bigness
of the canonical divisor on a projective resolution.

**Read status.** Claims checked against pp. 2–3 and the cited manuscript's
TeX statement and exceptional locus definition on 2026-12-20. No proof
was verified here.

**Bears on.**

- [[../wiki/problems/distance_problems/E0212/_index|Problem 212]] and
  [[../wiki/problems/distance_problems/E0213/_index|Problem 213]] use the
  [[distance_problems/desai_2026_rational_distance_sets_euclidean_space/corollary_2_2|nondensity consequence]]
  with $K'=K$.
