---
name: analysis/wentainx_2026_jsp_000971_erdos_1166
title: The wentAInx formalization of Erdős Problem 1166
desc: |
  A Lean formalization of the almost-sure $O((\log n)^2)$ upper bound on
  the number of sites ever favorite by time $n$ for planar simple random
  walk.
license: Apache-2.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# The wentAInx formalization of Erdős Problem 1166

[[analysis/_index|..]]

[[analysis/wentainx_2026_jsp_000971_erdos_1166/erdos_1166|erdos_1166]]: The formalization states an eventual log-squared upper bound for the
number of distinct favorites, with a path-dependent constant.

***

The account wentAInx,
[*JSP-000971 / Erdős 1166*, v0.2.0](https://github.com/wentAInx/jsp-000971-erdos-1166/tree/v0.2.0),
submitted on 17 September 2026 in
[Justin Sun Prize pull request 621](https://github.com/TheJustinSunPrize/awards/pull/621).
The author credits Codex with assistance and identifies the earlier
formalization in Boris Alexeev's repository in `PRIOR_ART.md`.

**Terms.** Apache-2.0 in the repository's `LICENSE`, read 2026-12-20.
No file is held.

**Digest.** The
[[analysis/wentainx_2026_jsp_000971_erdos_1166/erdos_1166|main theorem]]
formalizes the bound claimed by Bloom for
[[../wiki/problems/analysis/E1166/_index|Problem 1166]]. The argument
reuses the eventual bound of three favorites from the `plby/lean-proofs`
development. It bounds the maximum local time using a sum over possible
first visits to a site.

**Read status.** Claims checked on 2026-12-20. The final assembly,
definitions and selected steps of the maximum bound were read. The
imported development was not checked and no file was built here.
