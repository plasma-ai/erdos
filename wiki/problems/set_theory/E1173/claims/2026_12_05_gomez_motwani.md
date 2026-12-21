---
name: problems/set_theory/E1173/claims/2026_12_05_gomez_motwani
title: Gomez and Motwani's diamond construction
desc: |
  Gomez and Motwani claim a negative answer under GCH. Their map sends each
  ordinal into its predecessors and defeats every set of full size.
authors:
- Alex Gomez
- Divij Motwani
status: claimed
claim: disproved
scope: full
published: 2026-12-05
submitted: 2026-12-05
links:
- url: https://github.com/divij-mot/erdos1173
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
updated: 2026-12-20T02:33:13Z
---

***

**Claim.** Under $2^{\aleph_\omega}=\aleph_{\omega+1}$ Gomez and Motwani
claim a set mapping satisfying the size and intersection bounds of
[[problems/set_theory/E1173/_index|Problem 1173]]
such that every $Y$ of size $\aleph_{\omega+1}$ contains $x<\alpha$ with
$x\in f(\alpha)$. This gives a negative answer under GCH.

**Submission note.** The Palomar registry's entry PALOMAR-2026-12-05-000026,
version 1, published 5 December 2026, names Alex Gomez and Divij Motwani
and the repository `divij-mot/erdos1173`. Its abstract reads:

> Assuming GCH, there is a set mapping f on ω_{ω+1} with |f(α)| ≤ ℵ_ω and
> |f(α) ∩ f(β)| < ℵ_ω for α ≠ β that has no free set of cardinality ℵ_{ω+1}.
> This answers Erdős Problem 1173, a question of Erdős and Hajnal, in the
> negative. The proof uses Jensen's principle ◇ at ℵ_{ω+1}, which follows from
> 2^ℵ_ω = ℵ_{ω+1} by a theorem of Shelah; that case of Shelah's theorem is
> formalized here as well.

**Depends on.**
[[../library/set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/theorem_1|Theorem 1]]
uses Shelah's diamond theorem at the successor of $\aleph_\omega$ and
König's theorem.

**Dating.** The registry entry of 5 December 2026 at 06:16 UTC precedes the
formal-conjectures issue and pull requests that day. The repository commits
date to 1 December UTC. They do not establish public availability then.
[[problems/set_theory/E1173/claims/2026_11_10_howe_huffman_kohlmeyer_kruer|Howe and coauthors]]
posted a different construction on 10 November.

**Formalization.** The registry lists `Erdos1173.under_GCH`. The authors'
`formalization.yaml` credits a custom autoresearch system and reports
checks with Lean, nanoda and con-ron. Erdős Problem a Day reported a replay
on 5 December using Lean 4.33.1 with `dite_eq_left` replaced by `dif_pos`.
The repository pins 4.35.0-rc2. The formal-conjectures change merged on
11 December records the negative answer with `sorry` and a registry link.

**Standing.** Claimed. The paper is unrefereed. The statements were read
here, without proof verification or replay.
