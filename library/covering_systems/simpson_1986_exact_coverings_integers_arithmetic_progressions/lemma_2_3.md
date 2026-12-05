---
name: covering_systems/simpson_1986_exact_coverings_integers_arithmetic_progressions/lemma_2_3
title: "Lemma 2.3: equal residues minimize the covered density"
desc: |
  The density covered by one class per modulus is at least the alternating sum
  of reciprocal least common multiples of the moduli, with equality when all
  the residues are equal.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

## Statement

For moduli $n_1,\ldots,n_r$ and any residues $a_1,\ldots,a_r$, the density of
the integers lying in at least one class $a_i\pmod{n_i}$ is at least

$$
\sum_i\frac1{n_i}-\sum_{i<j}\frac1{[n_i,n_j]}
+\sum_{i<j<k}\frac1{[n_i,n_j,n_k]}-\cdots,
$$

where $[\cdots]$ is the least common multiple, and the bound is attained when
all the $a_i$ are equal.

This is the statement as the erdosproblems.com commentary on Problem 278 gives
it. Cambie (arXiv:2508.18270v2, p. 1) cites Lemma 2.3 for the equivalent form
that the uncovered density is largest when all residues are equal, and Tao
(comment of 5 March 2026 on "Rogers' theorem on sieving") calls it an
independent proof of Rogers' theorem, the equivalence needing
inclusion-exclusion. The paper's own hypotheses, notation and wording are not
known here.

**Source.** R. J. Simpson, Exact coverings of the integers by arithmetic
progressions, Discrete Math. 59 (1986), 181--190, Lemma 2.3; the page within
the paper is not known here.

**Read status.** Unread: the statement above comes from the secondary sources
named, not from the paper.

## Proof outline

When all residues are equal, every subfamily of the classes meets in one
class modulo the least common multiple of its moduli, so inclusion-exclusion
evaluates the covered density as the displayed sum exactly. That no other
choice covers less is Rogers' theorem; a short proof is outlined on
[[covering_systems/tao_2026_rogers_theorem_sieving/theorem_1|Tao's statement of it]].
Simpson's own proof has not been read.

## Bears on

- [[../wiki/problems/covering_systems/E0278/_index|Problem 278]]: the second
  question is answered yes.
