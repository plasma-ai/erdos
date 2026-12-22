---
name: arithmetic_functions/gu_2026_almost_everywhere_monotone_additive_functions
title: Almost everywhere monotone additive functions
desc: |
  For a real additive function, natural density zero of strict
  decreases forces exact equality with a nonnegative multiple of
  the logarithm. The proof uses clipped values and short averages.
license: CC-BY-4.0
created: 2026-12-22T04:37:48Z
updated: 2026-12-22T04:48:32Z
---

# Almost everywhere monotone additive functions

[[arithmetic_functions/_index|..]]

[[arithmetic_functions/gu_2026_almost_everywhere_monotone_additive_functions/theorem_1_1|theorem_1_1]]: If a real additive function decreases at only $o(X)$ positive
integers up to $X$, then $f(n)=c\log n$ everywhere with $c\ge0$.

***

Anonymous, *Almost everywhere monotone additive functions*,
[Zenodo v2](https://doi.org/10.5281/zenodo.22652136), nine pages.
The record gives 7 September 2026 as its publication date. It was
created on 8 September and revised on 23 September. The
[proof claim](https://www.erdosproblems.com/forum/thread/1122/proof-claims#proof-claim-282)
by Qiyuan Gu on 8 September links the
[concept DOI](https://doi.org/10.5281/zenodo.22651918).
The manuscript has no byline.

**Edition and terms.** The written source is `erdos-1122/paper/PROOF.tex`
in the [archive](https://zenodo.org/records/22652136/files/erdos-1122-lean.zip)
of 23 September. Its companion `PROOF.pdf` matches the
[standalone PDF](https://zenodo.org/records/22652136/files/erdos-1122-monotone-additive-functions.pdf)
listed on the record. The v2 record specifies
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for the
deposit, read 22 December 2026. No file is held here.

**Attribution.** Gu credits GPT-6 Astra with generating the proofs
and drafting the paper. Page 8 credits Astra with proposing the proofs
and generating the formalization, and GPT-5.6 Sol and Claude Opus 5
with editorial review. The archive README credits OpenAI Codex (GPT-6)
for the Lean code.

**Digest.** A normalization subtracts a multiple of the logarithm.
Clipping the resulting values controls their variation, since each
decrease has bounded cost. Clipping the individual prime contributions
instead gives a strongly additive function whose variance can be
estimated in two ways. The incompatible estimates force convergence
of a truncated prime sum. A symmetric limiting distribution then
determines every prime-power value.
[[arithmetic_functions/gu_2026_almost_everywhere_monotone_additive_functions/theorem_1_1|Theorem 1.1]]
answers [[../wiki/problems/arithmetic_functions/E1122/_index|Problem 1122]].

**Read status.** Proof verified for Theorem 1.1 with the independent
arguments in the
[[../wiki/problems/arithmetic_functions/E1122/claims/evidence/verify/whole_claim/_index|graded written review]].
The review supplies the concentration equivalence, variance estimate
and distribution argument. The remaining external estimates were
checked at statement level. The proof of the conditional Lean theorem
and its hypotheses are outside the review.
