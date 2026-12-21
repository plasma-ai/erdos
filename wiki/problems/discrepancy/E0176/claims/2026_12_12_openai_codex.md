---
name: problems/discrepancy/E0176/claims/2026_12_12_openai_codex
title: OpenAI Codex's superexponential bound at every fixed interior proportion
desc: |
  OpenAI Codex claims that $N(k,ck)^{1/k}$ tends to infinity
  for every fixed $0<c<1$.
authors:
- OpenAI Codex
status: claimed
claim: disproved
scope: partial
settles: [ell_ck]
published: 2026-12-12
submitted: null
links:
- url: https://itsdavis.com/solved-conjectures/results/erdos-176-proportional/
  kind: preprint
  date: 2026-12-12
- url: https://github.com/1337isnot1337/solved-conjectures/tree/01c5f04e82915f67819b70af9a4b714a5119623b/results/erdos-176-proportional
  kind: preprint
  date: 2026-12-12
- url: https://github.com/1337isnot1337/solved-conjectures/issues/1498
  kind: discussion
created: 2026-12-20T02:33:13Z
updated: 2026-12-20T02:33:13Z
---

***

**Claim.** For each fixed $0<c<1$, OpenAI Codex claims that
there is a $b_c>0$ such that, for all sufficiently large $k$,

$$
N(k,ck)>\left\lfloor\exp\left(b_c k^{3/2}/\sqrt{\log k}\right)\right\rfloor.
$$

The construction signs the integers so that every $k$-term progression
with positive step up to this length has absolute sum below $ck$. This
includes every such progression in the initial interval of that length.
The collection, curated by OpenAI Codex and Cinna Davis, credits the
written proof to OpenAI Codex.

**Covers.** This gives $N(k,ck)^{1/k}\to\infty$ and so answers the
proportional question of [[problems/discrepancy/E0176/_index|Problem 176]]
no even with $c=1$ excluded. Avoiding the absolute threshold also avoids
a strict one-sided excess, as the collection notes for [ErGr79].
[[problems/discrepancy/E0176/claims/2026_10_06_openai|OpenAI's earlier bound]]
addresses $c=1$. The construction gives no upper bound and does not
decide the questions at $2$ or $\sqrt k$.

**Depends on.** The
[[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_176|paired-scales theorem]]
assigns random signs to a bounded collection of labels.

**Dating.** The collection dates the proof 12 December 2026. The version
of `PAIRED-SCALES.md` linked above already states the bound that day.

**Standing.** Claimed. The collection reports author checks only. The
proof was not independently verified here.
