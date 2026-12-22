---
name: problems/diophantine_problems/E0936/claims/2026_12_12_guillabert
title: Guillabert's Lean proof from the constant form of abc
desc: |
  Max Guillabert proves finiteness for all four sequences in Problem 936
  using OpenAI's Lean development of abc.
authors:
- Max Guillabert
status: accepted
claim: proved
scope: full
evidence:
- formalized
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
updated: 2026-12-22T02:46:57Z
---

***

**Claim.** Max Guillabert proves an affirmative answer to
[[problems/diophantine_problems/E0936/_index|Problem 936]].
Each of $2^n+1$, $2^n-1$, $n!+1$ and $n!-1$ has a prime divisor of
multiplicity one for all sufficiently large $n$.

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

**Covers.** Each theorem gives a threshold for one sequence. The
maximum of the four thresholds works for every sequence. The prime
may vary with the sequence and the index. The theorems give no numerical
cutoff or list of exceptions.

**Depends on.** Guillabert's
[[../library/diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/erdos_936|four Lean theorems]]
apply the implications in `Derivations.lean` to
`OAI.NumberTheory.ABC.abc.variants.lt_constant_mul`, the
[[../library/diophantine_problems/openai_2026_abc_conjecture_lean/abc|constant form of abc]].
The registered tree includes a port of OpenAI's proof, so the four
final statements have no abc hypothesis.

**Attribution.** The registered `formalization.yaml` names Max Guillabert
as author and maintainer. It credits Claude models with the proofs and
Lean development in a research process run by CRX, Codex with the port
to Lean `v4.34.1` and Claude with the port to Lean `v4.35.0-rc2`.

**Dating.** The README dates the implication from abc to 8 December
2026 and the unconditional result to 12 December. GitHub's
[activity log](https://api.github.com/repos/max-otc/crx-erdos-936/activity)
and [public events](https://api.github.com/repos/max-otc/crx-erdos-936/events),
read on 22 December 2026, record a public push of the registered
revision to `palomar-v2` at 22:48 UTC on 12 December.

**Formalization.** Palomar reports verification by `con-ron` and
`nanoda` on 12 December 2026 with Lean `v4.35.0-rc2`. Its automated
review of 13 December was neutral and noted toolchain compatibility
edits in the copy of OpenAI's code.

**Acceptance.** Formalized. On 2026-12-22 Plasma AI rebuilt the registered
source offline on Lean `v4.35.0-rc2`. Comparator accepted all four
theorems against `Challenge.lean`. The
[[../library/diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/evidence/verify/replay_receipt|replay receipt]]
records the kernel replay of each proof's entire dependency closure
from an empty environment. The only axioms were `propext`,
`Classical.choice` and `Quot.sound`. Each type matched the challenge.
All 492 constants in each power statement and all 495 in each factorial
statement passed comparison.

A fresh GPT-6 reviewer found
[[../library/diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/evidence/verify/statement_fidelity/report|all four statements faithful]]
to the full question (**refutation-failed** for each). A distinct GPT-6
grader working in a fresh context
[[../library/diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/evidence/verify/statement_fidelity/grade|passed the review]]
on 2026-12-22. The replay includes the dependencies from the port of
OpenAI's proof. The statement review covers the four finiteness results
and gives no separate verdict on abc.
