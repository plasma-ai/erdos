---
name: problems/integer_sequences/E0208/claims/2026_12_12_guillabert
title: Guillabert's Lean proof of the first squarefree gap bound
desc: |
  Max Guillabert claims the first part of Problem 208 in Lean using
  OpenAI's joint radical bound. Palomar reports a comparison and two
  kernel checks of the submitted version.
authors:
- Max Guillabert
status: claimed
claim: proved
scope: partial
settles: [i]
published: 2026-12-12
submitted: 2026-12-19
links:
- url: https://github.com/max-otc/crx-erdos-208/tree/e7a67d1071704d0ff47b0311207eccc6aab92b7e
  kind: formalization
  date: 2026-12-12
- url: https://github.com/max-otc/crx-erdos-208/tree/87931bb4580e5e9846def9cd66d1cf8e6760aadc
  kind: formalization
  date: 2026-12-14
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000061&version=1
  kind: record
  date: 2026-12-19
- url: https://data.palomar-registry.org/entries/PALOMAR-2026-12-19-000061-v1.json
  kind: record
  date: 2026-12-19
- url: https://data.palomar-registry.org/evidence/PALOMAR-2026-12-19-000061-v1/589159ba2d87653fbef11c4f7bc33ef867e85cfaa4b86ab1d32f7beb1c5840c7/mechanical-report.json
  kind: record
  date: 2026-12-19
created: 2026-12-20T02:37:39Z
updated: 2026-12-20T02:37:39Z
---

***

**Claim.** Max Guillabert claims that if $s_n$ enumerates the squarefree
numbers, then $s_{n+1}-s_n=O_\varepsilon(s_n^\varepsilon)$ as
$n\to\infty$ for every real $\varepsilon>0$.

**Submission note.** Palomar entry PALOMAR-2026-12-19-000061, version 1,
registered on 19 December 2026, names Max Guillabert. The mechanical report
identifies the submitter as maintainer of `max-otc/crx-erdos-208`.
The entry's abstract reads:

> A Lean 4 proof of part (i) of Erdős Problem 208 in its formal-conjectures
> form: if s_1 < s_2 < … are the squarefree numbers, then for every ε > 0,
> s_{n+1} - s_n = O(s_n^ε). The arithmetic input is the openai/math theorem
> OAI.NumberTheory.Vojta.Unbounded.LinearForms.jointRadicalBound (commit
> 0a7d702). The Lean here follows Granville's argument: the bound limits
> the integers in a short window that have a square factor p^2 with p large,
> a small-prime sieve removes the rest, and every interval (y, y + y^δ]
> contains a squarefree number for all large y.

**Covers.** All of (i) in
[[problems/integer_sequences/E0208/_index|Problem 208]]. The theorem
does not address (ii).

**Depends on.** The theorem
[[../library/integer_sequences/guillabert_2026_crx_erdos_208/erdos_208_parts_i|Erdos208.erdos_208.parts.i]]
adapts Granville's short-interval argument using OpenAI's unrefereed Lean
development. It takes no abc hypothesis. The README credits Codex and
Claude with writing the Lean argument.

**Dating.** The first commit containing the theorem is dated 12 December
2026 at 23:41 UTC. The README gives the same publication day. The exact
posting time is unknown. On 14 December Guillabert
[credited Liu's note as earlier](https://github.com/max-otc/crx-erdos-208/commit/1618fe155736d0dc865a9fc85d1b85d79f2eba84)
and
[reverted that credit](https://github.com/max-otc/crx-erdos-208/commit/87931bb4580e5e9846def9cd66d1cf8e6760aadc).
Palomar identifies the latter version. The submission date above is its
registration date.

**Standing.** Claimed. Palomar's mechanical report of 16 December 2026
at 05:38 UTC records a successful comparison against `Challenge.lean` with
`propext`, `Quot.sound` and `Classical.choice` permitted. It reports that
`con-ron` accepted 101,571 declarations and that `nanoda` accepted.
Palomar registered the result on 19 December at 04:56 UTC. The report
and theorem were read on 2026-12-20. No proof was replayed here.
