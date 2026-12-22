---
name: problems/integer_sequences/E0710/claims/2026_11_03_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer on distinct multiples in an interval
desc: |
  Proves the sharp asymptotic $f(n)\sim(\sqrt2/e)n\sqrt{\log n}$
  for the open interval starting at $n$.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: accepted
claim: answered
scope: full
evidence:
- reviewed
published: 2026-11-03
submitted: null
links:
- url: https://github.com/TheJustinSunPrize/awards/pull/5528
  kind: discussion
  date: 2026-11-03
- url: https://github.com/Ghuffy1/erdos710-lean/tree/7844854432654d58bfbf6f39c4fdac3da2d736ed
  kind: formalization
  date: 2026-11-03
- url: https://hexagonmath.org/pdf/2611.00754v1
  kind: preprint
  date: 2026-11-21
created: 2026-12-22T05:17:51Z
updated: 2026-12-22T05:19:28Z
---

***

**Claim.** Theorem 1.1 of Howe, Huffman, Kohlmeyer and Kruer,
*The sharp asymptotic for distinct multiples in an interval: a Lean
formalization*, answers
[[problems/integer_sequences/E0710/_index|Problem 710]].
For the least integer $h$ such that $(n,n+h)$ contains distinct
$a_i$ with $i\mid a_i$ for $1\le i\le n$, the authors prove

$$
\lim_{n\to\infty}\frac{h}{n\sqrt{\log n}}=\frac{\sqrt2}{e}.
$$

**Credit.** The manuscript dated 2 November 2026 credits
[[problems/integer_sequences/E0710/claims/2026_09_23_turturean|David Turturean]]
for announcing the formula and for the two-prime convolution method.
The authors use finite histograms of valuations to implement the
upper bound. They credit OpenAI Codex for help with the mathematics,
Lean development and manuscript.

**Dating.** The paper prints 2 November 2026. The earliest public
record located for this contribution is Justin Sun Prize submission
5528, opened on 3 November 2026 at 03:28 UTC. The
[Erdős Ledger entry](https://erdosledger.com/problems/710) dates
Hexagon v1 to 21 November and lists the four contributors without
a claim of human authorship. The names above follow the PDF byline.

**Depends on.** The written argument uses Hall's theorem for indexed
families and the prime number theorem for the sum of logarithms of
primes. Both statements and their applications were checked. No
result from the separate submission is assumed.

**Standing.** Accepted on 22 December 2026 for the unchanged written
argument through §10 of Hexagon 2611.00754v1, pp. 1–10. An independent
mathematical reviewer (GPT-6) found **refutation-failed** in the
[[problems/integer_sequences/E0710/claims/evidence/verify/whole_claim/report|whole-claim review]].
A distinct grader (GPT-6) gave
[[problems/integer_sequences/E0710/claims/evidence/verify/whole_claim/grade|PASS]].
They worked in separate fresh contexts and reported no excluded exposure.
The
[[problems/integer_sequences/E0710/claims/evidence/verify/whole_claim/_index|reading record]]
distinguishes the frozen statement from the proof examined. On p. 10
the limit applies to the displayed lower bound for the row sum, which
suffices even when prime powers add extra weight.

**Formalization.** Appendix A describes a companion Lean proof of
the asymptotic. The review did not check the formalization or replay
the authors' computations.
