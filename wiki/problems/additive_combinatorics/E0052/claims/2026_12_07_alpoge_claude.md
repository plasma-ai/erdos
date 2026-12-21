---
name: problems/additive_combinatorics/E0052/claims/2026_12_07_alpoge_claude
title: "The Alpöge–Anonymous–Claude sum-product claim over number fields"
desc: |
  The announced sum-product theorem for bounded-degree number fields
  would give the full integer estimate by specialization to the rationals.
authors:
- Levent Alpöge
- Claude
status: claimed
claim: proved
scope: full
published: 2026-12-07
submitted: null
links:
- url: https://alpo.ge/statements_only.tar.gz
  kind: record
  date: 2026-12-07
- url: https://math.mit.edu/~drew/alpoge-anon-claude/release/index.html
  kind: record
  date: 2026-12-14
- url: https://github.com/AndrewVSutherland/alpoge-anon-claude
  kind: formalization
  date: 2026-12-16
- url: https://math.mit.edu/~drew/alpoge-anon-claude/
  kind: record
  date: 2026-12-16
- url: https://doi.org/10.5281/zenodo.25337659
  kind: preprint
  date: 2026-12-17
- url: https://github.com/8crsk/alpoge-fc-bridges/releases/tag/v1.0
  kind: formalization
  date: 2026-12-17
- url: https://isitsolved.com/journal/16e5f30def84
  kind: preprint
created: 2026-12-20T02:33:13Z
updated: 2026-12-20T02:33:13Z
---

***

**Claim.** Alpöge, an anonymous collaborator and Claude claim a bound
for $h$-fold sums and products over number fields of bounded degree.
Taking $h=2$ over $\mathbb Q$ would give, for each $\epsilon>0$, a
constant $C_\epsilon>0$ such that every finite nonempty set $A$ of
integers satisfies

$$
\max(|A+A|,|AA|)\ge C_\epsilon |A|^{2-\epsilon}.
$$

This would answer [[problems/additive_combinatorics/E0052/_index|Problem 52]]
in its asymptotic sense. The embedding preserves both images, and a
loss $1/(n+1)<\epsilon$ suffices since $|A|\ge1$.

**Depends on.** The
[[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_52|ManyTerms clause of statement 19]],
with the degree bound set to one. The Lean theorem in project 03 takes
no unproved hypothesis.

**Credit.** The statement file has no byline. The names follow
Sutherland's attribution and Sanjay Keerthan's credit to Levent Alpöge,
an anonymous collaborator and Claude. Andrew V. Sutherland edited and
checked the proofs.

**Formalization.** Sanjay Keerthan's
[Lean file](https://github.com/8crsk/alpoge-fc-bridges/blob/v1.0/EndToEnd/Erdos52EndToEnd.lean)
composes this proof with the specialization, giving
`erdos_52_end_to_end` for all finite integer sets when $0<\epsilon<1$.
A second derivation uses the three-set clause. The 17 December log
reports only `propext`, `Classical.choice` and `Quot.sound` for both.
Keerthan credits the underlying mathematics to the original team.

**Dating.** Sutherland dates the public statements and Alpöge's
announcement to 7 December 2026. The statement archive has a proof
placeholder. Sutherland reports receiving the proof archives on
12 December. His first verification page, dated 14 December, records
a pass for statement 19 with one checker reaching a limit. The readable
edition is dated 16 December. Keerthan's Zenodo record dates his
specialization to 17 December.

**Standing.** Claimed. On 16 December Sutherland reported that all
checks of the readable edition passed, including the comparisons with
the published statements. He distinguishes those checks from deciding
whether the statements express the intended mathematics. No proof
replay or independent verification was made here.
