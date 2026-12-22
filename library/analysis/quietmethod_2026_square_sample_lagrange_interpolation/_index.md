---
name: analysis/quietmethod_2026_square_sample_lagrange_interpolation
title: "QuietMethod's square-sample interpolation construction"
desc: |
  One array of interpolation nodes has unbounded Lebesgue functions
  at every point and a point of convergence for each real continuous
  function.
license: unstated
created: 2026-12-22T05:14:56Z
updated: 2026-12-22T05:43:51Z
---

# QuietMethod's square-sample interpolation construction

[[analysis/_index|..]]

[[analysis/quietmethod_2026_square_sample_lagrange_interpolation/theorem|theorem]]: The Lagrange interpolants converge at some point for each continuous
function despite everywhere unbounded Lebesgue functions.

***

**Source.** QuietMethod, [*Erdos 問題 #671: 平方個の標本で足りる完全証明*](https://quietmethod-erdos671.gintsuta-kobo.chatgpt.site/erdos-671-square-samples-proof.pdf),
eight pages, [posted 24 July 2026](https://www.erdosproblems.com/forum/thread/671/proof-claims#proof-claim-127).
The author credits Price for the construction and OpenAI Codex
(GPT-5) for assistance. No license is stated in the manuscript.
No file is held.

**Digest.** The [[analysis/quietmethod_2026_square_sample_lagrange_interpolation/theorem|theorem]]
uses $k^2+1$ samples at each stage. Two nearby function values
make the contributions of two large coefficients nearly cancel,
even though their absolute values add in the Lebesgue function.

**Read status.** Proof verified for both questions and the sample
count in §§1–8, pp. 1–8. The independent
[[../wiki/problems/analysis/E0671/claims/evidence/verify/whole_claim/_index|review and grade]]
cover the interval hypotheses used in the construction and the
approximation step. Price's argument and the Lean files are separate.

**Bears on.** [[../wiki/problems/analysis/E0671/_index|Problem 671]].
