---
name: problems/divisors/E0887/claims/2026_12_12_guillabert
title: Guillabert's reduction to a fixed exponent
desc: |
  Max Guillabert claims one bound works for all fixed $C>0$ by taking
  $\epsilon=1/5$ in his divisor estimate for Problem 886.
authors:
- Max Guillabert
status: claimed
claim: proved
scope: full
published: 2026-12-12
submitted: null
links:
- url: https://github.com/max-otc/crx-erdos-887
  kind: formalization
  date: 2026-12-12
created: 2026-12-20T02:37:39Z
updated: 2026-12-20T02:37:39Z
---

***

**Claim.** Max Guillabert claims that one absolute $K$ bounds the number
of divisors of $n$ in $(\sqrt n,\sqrt n+Cn^{1/4})$ for every $C>0$ and
all sufficiently large $n$ depending on $C$. This is all of
[[problems/divisors/E0887/_index|Problem 887]].

**Depends on.**
[[../library/divisors/guillabert_2026_crx_erdos_887/erdos_887_parts_ii|The Lean theorem for part (ii)]]
uses
[[../library/divisors/guillabert_2026_crx_erdos_886/erdos_886|the estimate for Problem 886]]
at $\epsilon=1/5$, since $Cn^{1/4}\le n^{3/10}$ for $n\ge C^{20}$.
The input is OpenAI's unrefereed joint radical bound. No least $K$ is
claimed.

**Dating.** The README gives 12 December 2026. The first commit and the
build report carry author times of 22:04 and 22:50 UTC on that day.
The date the repository became public is not established separately.

**Standing.** Unrefereed. Guillabert credits Claude models with the proof
and reports a build on 12 December. The statement was checked here, with
no build or independent verification of the proof.
