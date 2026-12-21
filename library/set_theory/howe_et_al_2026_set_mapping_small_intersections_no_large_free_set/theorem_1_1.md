---
name: set_theory/howe_et_al_2026_set_mapping_small_intersections_no_large_free_set/theorem_1_1
title: Theorem 1.1
desc: |
  A claimed counterexample at $\mu^+$ when $\mu$ is uncountable of countable
  cofinality and $2^\mu=\mu^+$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** In the
[[set_theory/howe_et_al_2026_set_mapping_small_intersections_no_large_free_set/_index|10 November manuscript]]
(p. 1), assume $\mu>\aleph_0$, $\operatorname{cf}(\mu)=\aleph_0$ and
$2^\mu=\mu^+$. Write $\kappa=\mu^+$. The authors claim a map
$f:\kappa\to[\kappa]^{\le\mu}$ with $\alpha\notin f(\alpha)$ for each
$\alpha$, and $|f(\alpha)\cap f(\beta)|<\mu$ for each $\alpha\ne\beta$,
such that every $H\in[\kappa]^\kappa$ contains some $\alpha,\beta$ with
$\beta\in f(\alpha)$.

**Proof pointer.** Section 2, pp. 1–3, enumerates both $\mu^\omega$ and
its $\mu$-element subsets in length $\kappa$. At a sequence $x$, choose
a point other than $x$ from each earlier set accumulating at $x$. Assign
prefix lengths so fewer than $\mu$ choices fall outside each fixed basic
neighborhood of $x$. Disjoint neighborhoods separate two sequences, so
their images intersect in fewer than $\mu$ points. Every set of size
$\kappa$ contains a dense subset of size $\mu$ relative to that set. A
point outside the subset listed after it must choose a neighbor in it.

**Read status.** Claims checked against p. 1 on 20 December 2026. The
construction was read for its steps, without proof verification.

**Bears on.**

- [[../wiki/problems/set_theory/E1173/_index|Problem 1173]] through
  [[set_theory/howe_et_al_2026_set_mapping_small_intersections_no_large_free_set/corollary_3_1|Corollary 3.1]].
