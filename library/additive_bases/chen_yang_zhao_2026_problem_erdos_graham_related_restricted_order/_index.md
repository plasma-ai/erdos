---
name: additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order
title: On a problem of Erdős and Graham related to restricted order
desc: |
  Chen, Yang and Zhao claim that an asymptotic basis has finite restricted
  order precisely when its finite subset sums cover every residue class
  modulo every positive integer. In particular they claim existence when
  every finite deletion leaves a basis.
license: CC-BY-4.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# On a problem of Erdős and Graham related to restricted order

[[additive_bases/_index|..]]

[[additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order/theorem_1|theorem_1]]: Chen, Yang and Zhao claim that finite ordinary order after every finite
deletion implies finite restricted order.

[[additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order/theorem_2|theorem_2]]: The authors claim that a basis has finite restricted order if and only
if every residue modulo every positive integer is a finite subset sum
modulo that integer.

[[additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order/theorem_3|theorem_3]]: The authors claim that local completeness of an asymptotic basis
implies a single bound on the number of distinct summands needed to
represent each residue for every modulus.

***

Shi-Qiang Chen, Quan-Hui Yang and Lilu Zhao, *On a problem of Erdős and
Graham related to restricted order*,
[arXiv:2611.33191v1](https://arxiv.org/abs/2611.33191v1),
15 November 2026. The locators below refer to
[v2](https://arxiv.org/abs/2611.33191v2), 14 December 2026. Both versions
state the three results.

**Provenance.** The [arXiv record](https://arxiv.org/abs/2611.33191) gives
CC BY 4.0. The root license of Daniel Vogel's
[Lean formalization](https://github.com/DanDaDaDanDan/lean/tree/34d1fa992deaf7efe86dd5c69c2b79bf75eb9630/Erdos338)
is Apache 2.0. Both read 20 December 2026. No file is held.

**Digest.** For [[../wiki/problems/additive_bases/E0338/_index|Problem 338]],
[[additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order/theorem_2|Theorem 2]]
gives a proposed criterion for existence of a restricted order. The authors
first make the number of summands
[[additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order/theorem_3|uniform across moduli]],
then use positive density of restricted sums and a progression that survives
bounded deletions. The
[[additive_bases/chen_yang_zhao_2026_problem_erdos_graham_related_restricted_order/theorem_1|finite-deletion result]]
follows by showing that the recurrent residue classes generate each cyclic
group. The bounds may depend on the basis.

**Read status.** Claims checked. Read the three statements, the proofs of
Theorems 1 and 2, parts of the proof of Theorem 3 and selected Lean
definitions and statements. No proof verification or replay here.
