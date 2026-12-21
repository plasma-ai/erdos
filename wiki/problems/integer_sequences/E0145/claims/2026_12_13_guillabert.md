---
name: problems/integer_sequences/E0145/claims/2026_12_13_guillabert
title: Guillabert's Lean proof using the joint radical bound
desc: |
  Max Guillabert claims convergence of the moment of every nonnegative
  real order for squarefree gaps. His Lean proof adapts Granville's
  argument using OpenAI's joint radical bound.
authors:
- Max Guillabert
status: claimed
claim: proved
scope: full
published: 2026-12-13
submitted: null
links:
- url: https://github.com/max-otc/crx-erdos-145/tree/061c3fd468071be6b72594bcc363e2224c1557b1
  kind: formalization
  date: 2026-12-13
- url: https://github.com/TheJustinSunPrize/awards/pull/5823
  kind: record
  date: 2026-12-14
created: 2026-12-20T02:37:39Z
updated: 2026-12-20T02:37:39Z
---

***

**Claim.** Guillabert's Lean theorem states that for each real
$\alpha\ge0$, the sum of $(s_{n+1}-s_n)^\alpha$ over squarefree $s_n\le x$,
divided by $x$, tends to a finite real limit as $x\to\infty$. This covers
[[problems/integer_sequences/E0145/_index|Problem 145]] in full.
Guillabert claims credit for the formalization and credits Granville with
the argument and Codex and Claude with writing the Lean proof.

**Depends on.** The theorem
[[../library/integer_sequences/guillabert_2026_crx_erdos_145/erdos_145|Erdos145.erdos_145]]
uses OpenAI's unrefereed `jointRadicalBound` to control large gaps.
A sieve estimate and the densities of each fixed gap supply the remaining
inputs for dominated convergence. The theorem has no abc hypothesis.

**Dating.** The README dates publication to 12 December 2026. The first
commit at 19:55 UTC−5 that day is dated 13 December at 00:55 UTC.
Guillabert's Justin Sun Prize submission of 14 December dates creation of
the repository's default branch to 00:56 UTC on 13 December. The posting
time was not independently established.

**Standing.** Claimed. The README reports no human mathematical review.
The challenge and solution statements were read here. The development
was neither built nor replayed.
