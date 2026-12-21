---
name: distance_problems/desai_2026_rational_distance_sets_euclidean_space/corollary_8_3
title: "Corollary 8.3 on rational distances in general position"
desc: |
  Desai states an absolute upper bound on the size of a planar set
  with rational distances, no three points on a line and no four on a
  circle, with a consequence for the clique number in Problem 130.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Source.** Aryan Desai,
[[distance_problems/desai_2026_rational_distance_sets_euclidean_space/_index|arXiv:2612.20755v1]],
§8.2, pp. 9–10, Corollary 8.3 on p. 10.

## Statement

Desai claims that some absolute $N_0$ bounds the number of points in a
planar set with no three points collinear, no four concyclic and all
pairwise distances rational. In particular the bound applies to integral
distances. The corollary also bounds the clique number in Problem 130
by $\max(N_0,6)$. It makes no claim about the chromatic number.

## Proof pointer

On p. 9 Desai invokes
[[distance_problems/desai_2026_rational_distance_sets_euclidean_space/corollary_2_2|Corollary 2.2]]
over number fields to supply the hypothesis of
[[distance_problems/ascher_2019_erdos_ulam_problem_lang_s_conjecture/theorem_1_1|Ascher, Braune and Turchet's Theorem 1.1]].
For $n\ge7$, no three on a line and no four on a circle exclude $n-4$ on
a line and $n-3$ on a circle, as required there.

**Read status.** Claims checked against §8.2 and the statement in §2 on
2026-12-20. The proof was read for the reduction. Neither the proof nor
the unrefereed input to Corollary 2.2 was verified here.

**Bears on.**

- [[../wiki/problems/distance_problems/E0213/_index|Problem 213]] would
  have a negative answer for every $n>N_0$. No value of $N_0$ is given.
