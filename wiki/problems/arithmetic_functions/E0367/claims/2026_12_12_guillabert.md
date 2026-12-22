---
name: problems/arithmetic_functions/E0367/claims/2026_12_12_guillabert
title: "Guillabert: the first bound by a radical estimate"
desc: |
  Max Guillabert proves the $n^{2+o(1)}$ bound in Lean for every
  fixed $k$, applying the constant form of OpenAI's abc theorem.
authors:
- Max Guillabert
status: accepted
claim: proved
scope: partial
settles: [weak_bound]
evidence:
- formalized
published: 2026-12-12
submitted: 2026-12-12
links:
- url: https://github.com/max-otc/crx-erdos-367/tree/dfddf38db48cfe0440fd320adac26e59c1409b98
  kind: formalization
  date: 2026-12-12
- url: https://github.com/max-otc/crx-erdos-367/tree/aac0884771179a23cea6d36ba14e283c34ec3229
  kind: formalization
  date: 2026-12-12
- url: https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/49035992534
  kind: record
  date: 2026-12-12
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-08-000078&version=2
  kind: record
  date: 2026-12-15
- url: https://data.palomar-registry.org/entries/PALOMAR-2026-12-08-000078-v2.json
  kind: record
  date: 2026-12-15
created: 2026-12-20T02:40:53Z
updated: 2026-12-22T03:14:29Z
---

***

**Claim.** Max Guillabert proves that for every fixed integer $k\ge1$,
some real sequence $e(n)\to0$ gives
$\prod_{n\le m<n+k}B_2(m)\le n^{2+e(n)}$ for all large $n$. The Lean
theorem `Erdos367.erdos_367.parts.i` in version 2 takes no hypothesis.

**Submission note.** The [workflow](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/49035992534)
for the second submission `xmr4onc0oxkj` began on 12 December 2026 at 22:43 UTC.
Its start gives an upper bound for `submitted`.
Palomar registered version 2 of
PALOMAR-2026-12-08-000078 on 15 December 2026. The record names the
repository maintainer as submitter and gives no account. Its abstract reads

> A Lean 4 proof of part (i) of Erdős Problem 367 in its formal-conjectures
> form: for every fixed k ≥ 1, the product of the 2-full parts B₂(m) over
> n ≤ m < n+k is at most n^(2+o(1)). The proof bounds the product by
> n^(2+ε) for every ε > 0 with the argument of de Weger and van de
> Woestijne (1999, Prop. 3.3), and turns the bound into the o(1) exponent
> of the formal statement. The abc input is the abc theorem of openai/math
> (commit 0a7d702, 12 December 2026), in its constant form. Version 1 of
> this entry proved the same statement conditional on the abc conjecture.

**Covers.** The first question (`weak_bound`) of
[[problems/arithmetic_functions/E0367/_index|Problem 367]]. Guillabert's
separate proof of the failure of `strong_bound` is recorded with
[[problems/arithmetic_functions/E0367/claims/2025_11_20_van_doorn|van Doorn's claim]].

**Depends on.** Guillabert's
[[../library/arithmetic_functions/guillabert_2026_erdos_problem_367/erdos_367_parts_i|derivation of part (i)]]
uses the
[[../library/diophantine_problems/openai_2026_abc_conjecture_lean/abc|constant form of abc]]
(`abc.variants.lt_constant_mul`). The registered source includes
OpenAI's proof, with changes to four files for the port to Lean
`v4.35.0-rc2`.

**Dating.** The version registered on 8 December took abc as a hypothesis.
The README dates the proof without that hypothesis to 12 December 2026,
the date of the first such commit (21:02 UTC).
[GitHub's public events](https://api.github.com/repos/max-otc/crx-erdos-367/events),
read on 22 December 2026, record the creation of `palomar-v2` at 21:03 UTC
and the push of the registered revision at 22:43 UTC on 12 December, after
[[problems/arithmetic_functions/E0367/claims/2026_12_12_liu|Liu's note]]
and [[problems/arithmetic_functions/E0367/claims/2026_12_12_prizmic|Prizmic's posting]].
Palomar registered version 2 on 15 December at 12:01 UTC.

**Formalization.** Guillabert credits Claude with the proofs and Claude
and Codex with the ports. Palomar reports verification on 12 December
2026 at 22:50 UTC with `con-ron` and `nanoda` on Lean 4.35.0-rc2. Its
automated review on 13 December questioned priority, the scope of review
and the identification of version 1. The
[repository](https://github.com/max-otc/crx-erdos-367)
identifies the prior AI review as covering version 1. The statements and
records were read on 2026-12-20.

**Acceptance.** Formalized. On 22 December 2026 Plasma AI rebuilt
version 2 offline on Lean `v4.35.0-rc2`. Comparator accepted
`Erdos367.erdos_367.parts.i` against `Challenge.lean`. The
[[../library/arithmetic_functions/guillabert_2026_erdos_problem_367/evidence/verify/replay_receipt|replay receipt]]
records the kernel replay of all 100,791 constants in the proof's
dependency closure from an empty environment. The only axioms were
`propext`, `Classical.choice` and `Quot.sound`. The type matched the
challenge and all 2,013 constants in the statement passed comparison.

A fresh GPT-6 reviewer found
[[../library/arithmetic_functions/guillabert_2026_erdos_problem_367/evidence/verify/statement_fidelity/report|the statement faithful]]
to the first question for each fixed $k$ (**refutation-failed**).
A distinct GPT-6 grader working in a fresh context
[[../library/arithmetic_functions/guillabert_2026_erdos_problem_367/evidence/verify/statement_fidelity/grade|passed the review]]
on 22 December 2026. The replay includes the port of OpenAI's proof
used by the target. The statement review gives no separate verdict
on abc or the quadratic bound.
