---
name: problems/divisors/E0887/claims/2026_12_14_teruhashisama
title: Teruhashisama's sharp bound via four quadrics
desc: |
  Teruhashisama claims that five is an eventual upper bound for each
  fixed coefficient, and cites m-czech's family for sharpness.
authors: []
status: claimed
claim: proved
scope: full
published: 2026-12-14
submitted: null
links:
- url: https://github.com/Teruhashisama/erdos-887-sharp-five/blob/main/PROOF.md
  kind: preprint
  date: 2026-12-14
- url: https://github.com/Teruhashisama/erdos-887-sharp-five
  kind: formalization
  date: 2026-12-15
created: 2026-12-20T02:37:39Z
updated: 2026-12-20T02:37:39Z
---

***

**Claim.** The GitHub account Teruhashisama claims that for each $C>0$
and all sufficiently large $n$ the interval $(\sqrt n,\sqrt n+Cn^{1/4})$
contains at most five divisors of $n$. The author claims this is the least
possible bound in [[problems/divisors/E0887/_index|Problem 887]].

**Depends on.** The
[[../library/divisors/teruhashisama_2026_five_divisors_near_square_root/theorem|upper bound]]
uses OpenAI's unrefereed truncated Vojta inequality on a surface, then
Siegel's theorem and Riemann–Hurwitz. The
[[../library/divisors/teruhashisama_2026_five_divisors_near_square_root/catalog_five_lower_bound|lower bound]]
uses a Pell family credited to m-czech and conflicts with
[[problems/divisors/E0887/claims/2026_06_11_koch|Koch's upper bound]].

**Dating.** The note prints 14 December 2026. The conditional version and
the version invoking the released Vojta result both carry that day's
commit dates. The Lean archive is dated 15 December. Commit times do not
establish when the repository became public.

**Standing.** Unrefereed. The note credits AI assistance. The separate
`Lean/Bookkeeping.lean` covers arithmetic steps only. The archive's
`clean-build.log` reports only `propext`, `Classical.choice` and
`Quot.sound` for both final bounds. The statements were checked here,
with no build or independent proof verification.
