---
name: additive_bases/erdos_1995_independence_solution_sets_minimal_asymptotic_bases/theorem_3
title: "Theorem 3 (p. 10): the Erdős-Tetali random basis of order k contains minimal and aleph-zero-minimal asymptotic bases"
desc: |
  Erdős, Nathanson and Tetali's theorem that the strict asymptotic basis S of
  order k built at random by Erdős and Tetali, with about log n strict
  representations of each n, contains minimal and aleph-zero-minimal
  asymptotic bases of order k, both ordinary and strict.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

**Source.** Theorem 3, p. 10, proof pp. 10--15, of P. Erdős, M. B. Nathanson
and P. Tetali, *Independence of solution sets and minimal asymptotic bases*,
DIMACS Technical Report 94-3 (January 1994), published in Acta Arith. 69
(1995), 243--258; the version read is named on the
[[additive_bases/erdos_1995_independence_solution_sets_minimal_asymptotic_bases/_index|source card]].

## Statement

Setting. $S$ is the strict asymptotic basis of order $k$ that Erdős and Tetali
constructed by a random method (the paper's reference [7], Random Structures
Algorithms 1 (1990), 245--261), whose strict count $r'_S(n)$ of representations
by $k$ distinct elements is of order $\log n$ (p. 1). Minimal and
$\aleph_0$-minimal bases are defined on the
[[additive_bases/erdos_1995_independence_solution_sets_minimal_asymptotic_bases/theorem_1|Theorem 1]]
page.

**Theorem 3** (p. 10). $S$ contains a minimal asymptotic basis of order $k$,
a minimal strict asymptotic basis of order $k$, an $\aleph_0$-minimal
asymptotic basis of order $k$, and an $\aleph_0$-minimal strict asymptotic
basis of order $k$.

## Proof pointer

Pp. 10--15. The paper verifies the hypotheses of
[[additive_bases/erdos_1995_independence_solution_sets_minimal_asymptotic_bases/theorem_1|Theorem 1]]
and of its strict analogue, Theorem 2: the growth condition is Erdős and
Tetali's main result, Lemma 1 reduces to strict representations, Lemma 2
bounds the representations through a fixed element, and Lemma 3 bounds the
common part of two solution sets, by an expectation estimate and the
Borel--Cantelli lemma.

## Read depth

Claims checked: the statement was read clause by clause; the proof
(Lemmas 1 to 5) was read for its structure only, from text taken from the
report's PostScript file. Nothing here is independently reviewed.

## Dependencies

[[additive_bases/erdos_1995_independence_solution_sets_minimal_asymptotic_bases/theorem_1|Theorem 1]]
and the construction of
[[additive_bases/erdos_1990_representations_integers_as_sum_k_terms/_index|Erdős and Tetali]].

## Bears on

- [[../wiki/problems/additive_bases/E0870/_index|Problem 870]]: a basis of
  order $k\ge3$ with representation counts of order $\log n$ that does contain
  a minimal subbasis. It shows that such counts are compatible with a minimal
  subbasis, not that they force one.
