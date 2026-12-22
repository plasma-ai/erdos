---
name: problems/divisors/E0886/claims/2026_12_12_guillabert
title: Guillabert's divisor ratios in Lean
desc: |
  Max Guillabert proves a bound for every $\epsilon>0$ using OpenAI's
  joint radical bound and interpolation on a set of divisor ratios.
authors:
- Max Guillabert
status: accepted
claim: proved
scope: full
evidence:
- formalized
published: 2026-12-12
submitted: null
links:
- url: https://github.com/max-otc/crx-erdos-886
  kind: formalization
  date: 2026-12-12
- url: https://github.com/max-otc/crx-erdos-886/tree/31d5dd97c997752523aa71c154dc4436db5a9fa8
  kind: formalization
  date: 2026-12-13
created: 2026-12-20T02:37:39Z
updated: 2026-12-22T03:14:29Z
---

***

**Claim.** Max Guillabert proves in Lean that for every $\epsilon>0$ some
$K=K(\epsilon)$ bounds the number of divisors of $n$ strictly between
$\sqrt n$ and $\sqrt n+n^{1/2-\epsilon}$ for all large $n$. This covers
[[problems/divisors/E0886/_index|Problem 886]].

**Depends on.**
[[../library/divisors/guillabert_2026_crx_erdos_886/erdos_886|Erdos886.erdos_886]]
uses OpenAI's joint radical bound. The development includes the proof
of that bound and leaves no open hypothesis.

**Attribution.** `formalization.yaml` names Max Guillabert as author
and credits Claude models with writing the proof and Lean development
for CRX.

**Dating.** GitHub's
[public events](https://api.github.com/repos/max-otc/crx-erdos-886/events),
read on 22 December 2026, record the repository becoming public on
12 December at 22:04 UTC and the push with the build report at 22:50 UTC.
[[problems/divisors/E0886/claims/2026_12_12_liu|Peilin Liu's claim]]
appeared earlier that day at 19:57 UTC. The revision checked here was
pushed on 13 December at 00:57 UTC. It differs from the build report
revision only in `README.md` and `formalization.yaml`.

**Acceptance.** Formalized. On 22 December 2026 Plasma AI rebuilt the
development offline on Lean `v4.35.0-rc2`. Comparator accepted the
solution against `Challenge.lean`. The
[[../library/divisors/guillabert_2026_crx_erdos_886/evidence/verify/replay_receipt|replay receipt]]
records the kernel replay of all 103,616 constants in the proof's
dependency closure from an empty environment. The only axioms were
`propext`, `Classical.choice` and `Quot.sound`. The target type matched
the challenge and all 1,873 constants in the statement passed comparison.

A fresh GPT-6 reviewer found
[[../library/divisors/guillabert_2026_crx_erdos_886/evidence/verify/statement_fidelity/report|the statement faithful]]
to the full affirmative answer (**refutation-failed**). A distinct
GPT-6 grader in a fresh context
[[../library/divisors/guillabert_2026_crx_erdos_886/evidence/verify/statement_fidelity/grade|passed the review]]
on 22 December 2026. The theorem fixes the multiplier at one and
excludes both endpoints. For each fixed $\epsilon>0$, one bound $K$
works for every $n$ from some cutoff onward.
