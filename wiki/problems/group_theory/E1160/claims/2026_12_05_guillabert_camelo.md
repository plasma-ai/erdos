---
name: problems/group_theory/E1160/claims/2026_12_05_guillabert_camelo
title: Guillabert and Camelo's proof claim for the group count comparison
desc: |
  Guillabert and Camelo claim the pointwise comparison for every
  exponent, strictly below the endpoint from exponent two.
authors:
- Max Guillabert
- C. Camelo
status: claimed
claim: proved
scope: full
published: 2026-12-05
submitted: null
links:
- url: https://github.com/max-otc/crx-erdos-1160/blob/55adde401cba48c5834bb3d6121f05151de1561f/paper/erdos-1160.pdf
  kind: preprint
  date: 2026-12-05
created: 2026-12-18T01:36:03Z
updated: 2026-12-18T02:01:55Z
---

***

**Claim.** In Theorem 1.1, Max Guillabert and C. Camelo claim that the
number $g(n)$ of isomorphism classes of groups of order $n$ satisfies
$g(n)\le g(2^m)$ for $m\ge0$ and $1\le n\le2^m$, with strict inequality
if $m\ge2$ and $n<2^m$.

**Covers.** This gives the whole comparison in
[[problems/group_theory/E1160/_index|Problem 1160]]. There are no groups of order zero.

**Dating.** The paper is dated 4 December 2026. The earliest public copy
located is the [first posting of the PDF](https://github.com/max-otc/crx-erdos-1160/commit/8e2fe5f93b951f44fd92ed388484aca047097502) on 5 December.

**Depends on.** The argument uses consequences of the classification
of finite simple groups and scripts that check finite inequalities.

**Standing.** Claimed. The authors describe AI assistance and a
conditional Lean derivation. The proof and computations have not been
independently checked here. Section 3.1 of the paper by
[[problems/group_theory/E1160/claims/2026_12_16_meng|Meng]] corrects the
converse in Lemma 3.3. A linear change of coordinates alone need not
preserve multiplication. Meng supplies a quadratic term to account for
the discrepancy.
