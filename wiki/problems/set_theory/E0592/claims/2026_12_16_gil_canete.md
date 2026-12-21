---
name: problems/set_theory/E0592/claims/2026_12_16_gil_canete
title: Gil Cañete's posting of the three-summand criterion
desc: |
  A draft submitted by Enrique Gil Cañete claims the classification by
  the number and kind of terms in expanded Cantor normal form.
authors:
- Enrique Gil Cañete
status: claimed
claim: answered
scope: full
published: 2026-12-16
submitted: null
links:
- url: https://erdos-592-ordinal-partitions.enriquegil50.chatgpt.site/
  kind: preprint
  date: 2026-12-16
- url: https://erdos-592-ordinal-partitions.enriquegil50.chatgpt.site/r/09eb4d67bb90/Erdos592-EN.pdf
  kind: preprint
  date: 2026-12-16
- url: https://erdos-592-ordinal-partitions.enriquegil50.chatgpt.site/lean/
  kind: formalization
  date: 2026-12-16
- url: https://erdos-592-ordinal-partitions.enriquegil50.chatgpt.site/r/09eb4d67bb90/Erdos592-verified.zip
  kind: code
  date: 2026-12-16
- url: https://github.com/lefttosolve2/open-math-agents/issues/270218
  kind: discussion
  date: 2026-12-16
- url: https://erdosproblemaday.com/submission/cw45q8
  kind: record
  date: 2026-12-18
created: 2026-12-20T02:33:13Z
updated: 2026-12-20T02:33:13Z
---

***

**Claim.** For $\beta<\omega_1$ the draft claims the relation in
[[problems/set_theory/E0592/_index|Problem 592]] exactly when $\beta\le2$
or $\beta=\omega^\gamma$ with one or two Cantor terms in $\gamma$, or
three terms each equal to $1$ or a fixed point of $\xi\mapsto\omega^\xi$.
Coefficients count as repetitions. The answer agrees with
[[problems/set_theory/E0592/claims/2026_12_15_sanchez_foschiatti|the 15 December classification]].

**Claimant.** Enrique Gil Cañete signed the post as enriquegil50. The
project page credits OpenAI Codex with the argument, manuscript, programs
and Lean development.

**Depends on.**
[[../library/set_theory/gil_canete_2026_classification_countable_partition_ordinals/theorem_1|Theorem 1]]
and the displayed Lean statement were read. The proof uses a finite word
lemma for the game argument and interlacing for the negative cases.

**Dating.** The manuscript is dated 16 December 2026. On that day Gil
Cañete posted links to the draft and proof on Left to Solve issue 270218.
Erdős Problem a Day reports receipt at 13:33 UTC.

**Standing.** On 18 December Erdős Problem a Day reported a fresh kernel
replay of the restored 256-module environment and a derivation of the
Formal Conjectures statement with its own definition of the answer.
The draft is unrefereed. No verification or replay was made here.
