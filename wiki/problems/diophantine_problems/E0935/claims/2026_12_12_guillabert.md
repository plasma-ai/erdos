---
name: problems/diophantine_problems/E0935/claims/2026_12_12_guillabert
title: Guillabert's Lean proofs of the upper bound and the limit
desc: |
  Max Guillabert claims parts (i) and (iii) of Problem 935 from OpenAI's
  Lean abc theorem, using two products over alternating shifts.
authors:
- Max Guillabert
status: claimed
claim: proved
scope: partial
settles:
- upper_bound
- limit
published: 2026-12-12
submitted: 2026-12-12
links:
- url: https://github.com/max-otc/crx-erdos-935/tree/50ed88de2aa46d211f873b7aed96967ce4861c74
  kind: formalization
  date: 2026-12-12
- url: https://github.com/max-otc/crx-erdos-935/tree/5251d98a4eaae1f00a4104b4314a9358ead19d23
  kind: formalization
  date: 2026-12-12
- url: https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/49036746347
  kind: record
  date: 2026-12-12
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-08-000057&version=2
  kind: record
  date: 2026-12-15
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-08-000057&version=1
  kind: record
  date: 2026-12-08
created: 2026-12-20T02:40:53Z
updated: 2026-12-20T03:21:58Z
---

***

**Claim.** Write $M=n(n+1)\cdots(n+\ell)$. Max Guillabert claims Lean
proofs that $Q_2(M)<n^{2+\varepsilon}$ eventually for every $\varepsilon>0$
and fixed $\ell\ge1$, and that $Q_2(M)/n^{\ell+1}\to0$ for fixed $\ell\ge2$.
Neither theorem in the second registration takes abc as a hypothesis.

**Submission note.** The [workflow](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/49036746347)
for the second submission `cgexolx09lld` began on 12 December 2026 at 22:51 UTC.
Its start gives an upper bound for `submitted`.
Palomar registered PALOMAR-2026-12-08-000057, version 2,
on 15 December 2026. It identifies the submitter as the maintainer of
`max-otc/crx-erdos-935` and gives no account name. Its abstract reads

> A Lean 4 proof of parts (i) and (iii) of Erdős Problem 935 in their
> formal-conjectures form. With Q₂ the powerful part of an integer: for every
> ε > 0 and ℓ ≥ 1, Q₂(n(n+1)⋯(n+ℓ)) < n^(2+ε) for all large n; and for every
> ℓ ≥ 2, Q₂(n(n+1)⋯(n+ℓ)) / n^(ℓ+1) → 0. The proof follows de Weger and van
> de Woestijne (1999, Prop. 3.3): one application of abc gives rad(n(n+1)⋯(n+ℓ))
> ≫ n^(ℓ-ε), and Q₂(N)·rad(N)² ≤ N² gives part (i); part (iii) follows from
> part (i). The abc input is the abc theorem of openai/math (commit 0a7d702,
> 12 December 2026), in its constant form. Version 1 of this entry proved the
> same statements conditional on the abc conjecture.

**Covers.** Parts (i) and (iii) of
[[problems/diophantine_problems/E0935/_index|Problem 935]]. The registered
theorems omit the infinite limsup in (ii). The repository gives
[[problems/diophantine_problems/E0935/claims/2026_11_01_veljjanoski|Veljjanoski]]
credit for its separate port of (ii).

**Depends on.** Guillabert's
[[../library/diophantine_problems/guillabert_2026_crx_erdos_935/erdos_935_parts_i|upper bound]]
uses the
[[../library/diophantine_problems/openai_2026_abc_conjecture_lean/abc|constant form of abc]]
from OpenAI's unrefereed Lean development. His
[[../library/diophantine_problems/guillabert_2026_crx_erdos_935/erdos_935_parts_iii|limit]]
follows by taking $\varepsilon=1/2$.

**Dating.** Palomar registered the implication from abc on 8 December 2026.
The [README](https://github.com/max-otc/crx-erdos-935) dates the proof
using OpenAI's theorem to 12 December and links the first such commit,
dated 21:04 UTC. Palomar records checking the port to Lean 4.35.0-rc2 at
22:59 UTC that day. Neither time establishes the public posting time.

**Standing.** Claimed. The README credits AI systems with writing the proofs.
Palomar reports verification with `con-ron` and `nanoda` on 12 December and a
neutral review on 13 December questioning priority for the earlier implication.
The statements and proof steps were read on 2026-12-20. Nothing was rebuilt
or replayed here.
