---
name: problems/diophantine_problems/E0936/claims/2026_12_12_guillabert
title: Guillabert's Lean proof from the constant form of abc
desc: |
  Max Guillabert claims finiteness for all four sequences in Problem 936
  using OpenAI's Lean development of abc.
authors:
- Max Guillabert
status: claimed
claim: proved
scope: full
published: 2026-12-12
submitted: 2026-12-12
links:
- url: https://github.com/max-otc/crx-erdos-936/tree/bc8f84e5f5aa38826af2c1759cad6a37704e4c2f
  kind: formalization
  date: 2026-12-12
- url: https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/49039270681
  kind: record
  date: 2026-12-12
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-15-000038&version=1
  kind: record
  date: 2026-12-15
- url: https://data.palomar-registry.org/entries/PALOMAR-2026-12-15-000038-v1.json
  kind: record
  date: 2026-12-15
created: 2026-12-20T02:40:53Z
updated: 2026-12-20T03:21:58Z
---

***

**Claim.** Max Guillabert claims an affirmative answer to
[[problems/diophantine_problems/E0936/_index|Problem 936]].
Each of $2^n+1$, $2^n-1$, $n!+1$ and $n!-1$ is claimed to have a prime
divisor of multiplicity one for all sufficiently large $n$.

**Submission note.** The [workflow](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/49039270681)
for submission `4c9fcnntya98` began on 12 December 2026 at 23:17 UTC.
Its start gives an upper bound for `submitted`.
Palomar registry entry PALOMAR-2026-12-15-000038,
version 1, registered on 15 December 2026, identifies the submitter as
the maintainer and gives no account. Its abstract reads

> A Lean 4 proof of the four variants of Erdős Problem 936 in their
> formal-conjectures form: each of 2^n + 1, 2^n - 1, n! + 1 and n! - 1 is
> powerful for only finitely many n. The proof applies abc to the triples (1,
> 2^n, 2^n + 1), (2^n - 1, 1, 2^n), (1, n!, n! + 1) and (n! - 1, 1, n!): a
> powerful m has rad(m) ≤ m^(1/2), while rad(2^n) ≤ 2 and rad(n!) ≤ 4^n. The abc
> input is the abc theorem of openai/math (commit 0a7d702, 12 December 2026), in
> its constant form.

**Depends on.** Guillabert's
[[../library/diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/erdos_936|four Lean theorems]]
apply
[[../library/diophantine_problems/openai_2026_abc_conjecture_lean/abc|the constant form of abc]]
from OpenAI's unrefereed development. Version 2 leaves no abc hypothesis.
The file `formalization.yaml` credits Claude with the proofs and Lean
development and Codex and Claude with the ports.

**Dating.** The author dates the version with no abc premise to 12
December 2026 in the README. The commits and Palomar's check are dated
that day, but do not establish the time of publication.

**Standing.** Claimed. Palomar reports verification by `con-ron` and
`nanoda` on 12 December 2026. Its review of 13 December notes changes
for toolchain compatibility in the copy of OpenAI's code. The development
was not built or replayed here.
