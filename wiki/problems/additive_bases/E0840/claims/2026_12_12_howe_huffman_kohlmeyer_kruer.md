---
name: problems/additive_bases/E0840/claims/2026_12_12_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer's discrete formula
desc: |
  The authors claim a sharp asymptotic for quasi-Sidon sets in terms of
  finite rational probability vectors, with a family attaining the coefficient
  along all positive integers.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: claimed
claim: answered
scope: full
published: 2026-12-12
submitted: null
links:
- url: https://github.com/Ghuffy1/Erdos840/tree/8814a1ad1731b0eff3a4da746f4aab1c533fe97b
  kind: formalization
  date: 2026-12-12
- url: https://github.com/Ghuffy1/Erdos840/blob/351b9cd5c3274aa1e5760791052657e1440b029c/paper/Erdos840.pdf
  kind: preprint
  date: 2026-12-12
- url: https://github.com/TheJustinSunPrize/awards/pull/5775
  kind: discussion
  date: 2026-12-12
created: 2026-12-20T02:33:13Z
updated: 2026-12-20T02:33:13Z
---

***

**Claim.** For rational probability vectors $w$ of any positive length $B$,
let $L=\inf_{B,w}B\|w*w\|_\infty$ under discrete convolution. The authors
claim $\limsup |A_N|/\sqrt N\le\sqrt{2/L}$ for every quasi-Sidon family
$A_N\subseteq\{1,\ldots,N\}$ of growing size. They also claim that some
such family attains this ratio in the limit. This answers
[[problems/additive_bases/E0840/_index|Problem 840]] by giving a formula
for its leading coefficient.

**Depends on.**
[[../library/additive_bases/howe_et_al_2026_elementary_proof_sharp_bound_quasi_sidon_sets/theorem_1|Theorem 1]]
gives the upper bound and construction. Its authors credit
[[problems/additive_bases/E0840/claims/2026_12_11_davis|Davis's earlier argument]]
for the strategy using sparse differences and induced matchings.

**Dating.** Justin Sun Prize submission 5775, opened 12 December 2026,
links the Lean proof and the manuscript posted in separate revisions that
day.

**Standing.** The authors describe their checks as self-checks. The paper
and Lean statements were read here without proof verification or replay.
