---
name: problems/set_theory/E1173/claims/2026_12_05_gomez_motwani
title: Gomez and Motwani's diamond construction
desc: |
  Gomez and Motwani prove in Lean that under GCH a set mapping with the
  stated bounds can have no free set of size $\aleph_{\omega+1}$.
authors:
- Alex Gomez
- Divij Motwani
status: accepted
claim: disproved
scope: full
evidence:
- formalized
published: 2026-12-05
submitted: 2026-12-05
links:
- url: https://github.com/divij-mot/erdos1173/tree/cb696ea58bb3a850dffa578944b9546c9e820972
  kind: formalization
- url: https://github.com/divij-mot/erdos1173/blob/e473185945ca3fc44a9d1c6a1ac49e0924cec2fd/paper.pdf
  kind: preprint
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-05-000026&version=1
  kind: record
  date: 2026-12-05
- url: https://github.com/google-deepmind/formal-conjectures/issues/9292
  kind: discussion
  date: 2026-12-05
- url: https://github.com/google-deepmind/formal-conjectures/pull/9293
  kind: discussion
  date: 2026-12-05
- url: https://github.com/google-deepmind/formal-conjectures/pull/9295
  kind: discussion
  date: 2026-12-05
- url: https://erdosproblemaday.com/day/1173-set-mapping-no-large-free-set-under-gch-lean-proof-checked
  kind: discussion
  date: 2026-12-05
created: 2026-12-20T02:33:13Z
updated: 2026-12-22T02:30:34Z
---

***

**Claim.** Under the generalized continuum hypothesis (GCH), Gomez and
Motwani prove that some set mapping $f$ on $\omega_{\omega+1}$ avoids
its argument, satisfies $|f(\alpha)|\le\aleph_\omega$ and
$|f(\alpha)\cap f(\beta)|<\aleph_\omega$ for distinct $\alpha,\beta$,
and has no free set of size $\aleph_{\omega+1}$.

**Submission note.** The Palomar registry's entry PALOMAR-2026-12-05-000026,
version 1, published 5 December 2026, names Alex Gomez and Divij Motwani
and the repository `divij-mot/erdos1173`. Its abstract reads:

> Assuming GCH, there is a set mapping f on ω_{ω+1} with |f(α)| ≤ ℵ_ω and
> |f(α) ∩ f(β)| < ℵ_ω for α ≠ β that has no free set of cardinality ℵ_{ω+1}.
> This answers Erdős Problem 1173, a question of Erdős and Hajnal, in the
> negative. The proof uses Jensen's principle ◇ at ℵ_{ω+1}, which follows from
> 2^ℵ_ω = ℵ_{ω+1} by a theorem of Shelah; that case of Shelah's theorem is
> formalized here as well.

**Covers.** This answers
[[problems/set_theory/E1173/_index|Problem 1173]] in full. GCH is a
hypothesis of the question. The manuscript's
[[../library/set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/theorem_1|Theorem 1]]
claims that $2^{\aleph_\omega}=\aleph_{\omega+1}$ alone suffices. That
stronger result remains unverified.

**Depends on.** The registered Lean theorem
[[../library/set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/under_gch|Erdos1173.under_GCH]]
uses a diamond sequence at $\aleph_{\omega+1}$. The construction of the
sequence follows Shelah's argument in Claim 2.5 of
[*Diamonds*](https://doi.org/10.1090/S0002-9939-10-10254-8).

**Dating.** The
[registry record](https://data.palomar-registry.org/entries/PALOMAR-2026-12-05-000026-v1.json)
dates registration to 5 December 2026 at 06:16 UTC, before the
formal-conjectures issue and pull requests that day. The repository commits
and Palomar's mechanical check date to 1 December UTC. They do not
establish public availability then.
[[problems/set_theory/E1173/claims/2026_11_10_howe_huffman_kohlmeyer_kruer|Howe and coauthors]]
posted a different construction on 10 November.

**Formalization.** The registry lists `Erdos1173.under_GCH`. The authors'
`formalization.yaml` credits a custom autoresearch system and reports
checks with Lean, nanoda and con-ron. Erdős Problem a Day reported a replay
on 5 December using Lean 4.33.1 with `dite_eq_left` replaced by `dif_pos`.
The repository pins 4.35.0-rc2. The formal-conjectures change merged on
11 December records the negative answer with `sorry` and a registry link.

**Acceptance.** Formalized. On 2026-12-22 Plasma AI rebuilt the registered
source offline with Lean `v4.35.0-rc2`. Comparator accepted the solution
against `Challenge.lean`. The
[[../library/set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/evidence/verify/replay_receipt|replay receipt]]
records the kernel replay of all 8,677 constants in the proof's dependency
closure into an empty environment. The only axioms were `propext`,
`Classical.choice` and `Quot.sound`. The target type matched the challenge,
and all 774 constants in the statement passed comparison.

A fresh GPT-6 reviewer found
[[../library/set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/evidence/verify/statement_fidelity/report|the statement faithful]]
to the full negative answer under GCH (**refutation-failed**). A distinct
GPT-6 grader in a fresh context
[[../library/set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/evidence/verify/statement_fidelity/grade|passed the review]]
on 2026-12-22. The
[[../library/set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/evidence/verify/statement_fidelity/_index|reviewed extract]]
of the Claim states the manuscript's stronger result. The review found
that every set of full size contains the required $x<\alpha$ with
$x\in f(\alpha)$ under GCH. The Claim here is limited to the negative
answer under full GCH.
