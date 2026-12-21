---
name: analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/variants_hayman
title: Erdos514.erdos_514.variants.hayman
desc: |
  States that a transcendental entire function can have infinite order
  globally and finite order along every escaping path on which its
  modulus tends to infinity.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Statement.** In
[[analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/_index|Benson's development]],
`Erdos514.erdos_514.variants.hayman` asserts that some transcendental
entire $f$ has $M_f(r)=\max_{|z|=r}|f(z)|\to\infty$ and, for every real
$C$, arbitrarily large $r$ with $M_f(r)>\exp(r^C)$. Yet for every
continuous $\gamma:\mathbb R\to\mathbb C$ with $|\gamma(t)|\to\infty$
and $|f(\gamma(t))|\to\infty$ as $t\to+\infty$, some real $D$ satisfies
$|f(\gamma(t))|\le\exp(|\gamma(t)|^D)$ for all sufficiently large $t$.
This concerns the power example of
[[../wiki/problems/analysis/E0514/_index|Problem 514]].

**Proof pointer.** In `UpstreamSolution.lean`, Benson applies
`SectorSpikes.haymanEnvelope` to the sequence
$\lceil\exp(n^n)\rceil+1$ and chooses an integer $n$ beyond both $C$
and a prescribed radius.

**Read status.** Claims checked in `UpstreamChallenge.lean` and
`UpstreamSolution.lean`. The construction was not checked or replayed.
