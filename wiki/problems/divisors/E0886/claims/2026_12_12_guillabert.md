---
name: problems/divisors/E0886/claims/2026_12_12_guillabert
title: Guillabert's divisor ratios in Lean
desc: |
  Max Guillabert claims a bound for every $\epsilon>0$ using OpenAI's
  joint radical bound and interpolation on a set of divisor ratios.
authors:
- Max Guillabert
status: claimed
claim: proved
scope: full
published: 2026-12-12
submitted: null
links:
- url: https://github.com/max-otc/crx-erdos-886
  kind: formalization
  date: 2026-12-12
created: 2026-12-20T02:37:39Z
updated: 2026-12-20T02:37:39Z
---

***

**Claim.** Max Guillabert claims that for every $\epsilon>0$ some
$K=K(\epsilon)$ bounds the number of divisors of $n$ strictly between
$\sqrt n$ and $\sqrt n+n^{1/2-\epsilon}$ for all large $n$. This covers
[[problems/divisors/E0886/_index|Problem 886]].

**Depends on.**
[[../library/divisors/guillabert_2026_crx_erdos_886/erdos_886|Erdos886.erdos_886]]
uses OpenAI's unrefereed joint radical bound. The theorem has no open
hypothesis.

**Dating.** The README gives 12 December 2026. The first commit and
repository creation are dated 22:04 UTC, and the build report commit
22:50 UTC. These dates do not establish when the repository became public.

**Standing.** Unrefereed. Guillabert credits Claude models with the proof
and reports a build on 12 December. The statement was checked here, with
no build or independent verification of the proof.
