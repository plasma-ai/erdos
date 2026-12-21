---
name: set_theory/howe_et_al_2026_set_mapping_small_intersections_no_large_free_set/corollary_3_1
title: Corollary 3.1
desc: |
  Under GCH the authors claim a self-avoiding set mapping on
  $\omega_{\omega+1}$ meeting the size and intersection bounds with no free
  set of full size.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** The
[[set_theory/howe_et_al_2026_set_mapping_small_intersections_no_large_free_set/_index|10 November manuscript]]
(p. 3) states that under GCH there is a map $f$ on $\omega_{\omega+1}$
with $\alpha\notin f(\alpha)$, $|f(\alpha)|\le\aleph_\omega$ and
$|f(\alpha)\cap f(\beta)|<\aleph_\omega$ whenever $\alpha\ne\beta$.
Every set of size $\aleph_{\omega+1}$ contains two distinct members
$\alpha,\beta$ with $\beta\in f(\alpha)$.

**Proof pointer.** Apply
[[set_theory/howe_et_al_2026_set_mapping_small_intersections_no_large_free_set/theorem_1_1|Theorem 1.1]]
to $\aleph_\omega$, using countable cofinality and the GCH equality at
that cardinal. The Lean file
[Erdos1173.lean](https://github.com/Ghuffy1/erdos-1173/blob/7c7a362c0f426ddb3e55e9e43a5a51f859a4e0ca/Erdos1173.lean)
transports the sequence construction to the ordinal domain in lines
314–370. The theorem `Erdos1173.erdos_1173_negative` negates the universal
free-set conclusion under GCH.

**Read status.** Claims checked on 20 December 2026 against p. 3 and the
Lean definitions and conclusion. No proof verification or Lean replay.

**Bears on.**

- [[../wiki/problems/set_theory/E1173/_index|Problem 1173]] in full.
