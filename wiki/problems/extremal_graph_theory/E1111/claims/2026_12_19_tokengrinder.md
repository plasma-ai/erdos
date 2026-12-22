---
name: problems/extremal_graph_theory/E1111/claims/2026_12_19_tokengrinder
title: Tokengrinder's Lean disproof by Liu and Meng's method
desc: |
  Tokengrinder adapts Liu and Meng's construction to disprove the
  El-Zahar–Erdős conjecture. The theorem leaves the two parameters
  unspecified and imposes no condition on girth.
authors: []
status: accepted
claim: disproved
scope: full
evidence:
- formalized
published: 2026-12-19
submitted: 2026-12-19
links:
- url: https://github.com/tokengr1nder/Erdos1111/tree/326ab9ea0594146bf470437eff01ef0959742175
  kind: formalization
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000086&version=1
  kind: record
  date: 2026-12-19
- url: https://data.palomar-registry.org/entries/PALOMAR-2026-12-19-000086-v1.json
  kind: record
  date: 2026-12-19
created: 2026-12-22T00:58:58Z
updated: 2026-12-22T00:58:58Z
---

***

**Claim.** Tokengrinder proves in Lean that there are fixed positive
integers $t,c$ such that for every integer $d\ge1$ there is a finite
simple graph $G$ with $\chi(G)\ge d$ and $\omega(G)<t$ in which every
anticomplete pair $A,B$ satisfies $\min(\chi(A),\chi(B))<c$.

**Submission note.** Palomar registered Tokengrinder's formalization
(GitHub account `tokengr1nder`) on 19 December 2026 as
PALOMAR-2026-12-19-000086, version 1. The entry records a maintainer
submission. Its abstract reads

> Chenghua Liu and Boning Meng disproved the El-Zahar–Erdős conjecture
> using triangle-free graphs of arbitrarily large girth. This development
> formalizes the weaker case of clique number below four and c = 7. The
> result already gives the negative answer to the original question. No
> new mathematical result is claimed.

**Covers.** This disproves
[[problems/extremal_graph_theory/E1111/_index|Problem 1111]] in full.
The sets are disjoint and have no edge between them. If both induced
graphs require at least $c$ colors, swapping the sets if necessary gives
the ordered inequalities in the question. The theorem specifies neither
the pair $t,c$ nor a girth bound.

**Depends on.** The
[[../library/extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111/erdos_1111|registered theorem]]
uses `Erdos1111.not_conjecture` in the same development over Mathlib.
Its proof takes $t=4$ and $c=7$ and bounds the probability of a
four-clique directly.

**Attribution.** Tokengrinder credits
[[problems/extremal_graph_theory/E1111/claims/2026_11_18_liu_meng|Chenghua Liu and Boning Meng]]
with the disproof. The adaptation uses their ordered blocks and omits
the deletion of vertices on short cycles. The project's
`formalization.yaml` credits OpenAI Codex agents with the adaptation
and Lean proofs and mentions Gemini for earlier exploratory work.

**Dating.** The source commit dates to 16 December 2026. Palomar reports
a pass with `con-ron` and `nanoda` on Lean `v4.35.0-rc2` that day at
07:53 UTC. The date the repository became public is unknown. The first
public record located for this formalization is the registration on
19 December, also used for submission since the entry gives no separate
submission time.

**Acceptance.** Formalized. On 2026-12-22 Plasma AI rebuilt the registered
source offline on Lean `v4.35.0-rc2`. Comparator accepted
`Erdos1111.erdos_1111` against `Challenge.lean`. The
[[../library/extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111/evidence/verify/replay_receipt|replay receipt]]
records the kernel replay of all 18,751 constants in the proof's dependency
closure into an empty environment. The only axioms were `propext`,
`Classical.choice` and `Quot.sound`. The target type matched the challenge
and all 1,060 constants in the statement passed comparison.

A fresh GPT-6 reviewer found
[[../library/extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111/evidence/verify/statement_fidelity/report|the statement faithful]]
to the full negative answer (**refutation-failed**). A distinct GPT-6
grader in a fresh context
[[../library/extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111/evidence/verify/statement_fidelity/grade|passed the review]]
on 2026-12-22. The review covers the negation alone. It establishes
neither the particular witness $t=4$, $c=7$ nor Liu and Meng's stronger
claim of arbitrarily large girth with the smaller chromatic number at
most six.
