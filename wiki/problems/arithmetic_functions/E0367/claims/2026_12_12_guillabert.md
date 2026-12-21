---
name: problems/arithmetic_functions/E0367/claims/2026_12_12_guillabert
title: "Guillabert: the first bound by a radical estimate"
desc: |
  Max Guillabert claims a Lean proof of the $n^{2+o(1)}$ bound for every
  fixed $k$, applying the constant form of OpenAI's abc theorem.
authors:
- Max Guillabert
status: claimed
claim: proved
scope: partial
settles: [weak_bound]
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
updated: 2026-12-20T03:21:58Z
---

***

**Claim.** Max Guillabert claims that for every fixed integer $k\ge1$,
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
uses
[[../library/diophantine_problems/openai_2026_abc_conjecture_lean/abc|OpenAI's lt_constant_mul]].
The repository lists porting changes in four imported files.

**Dating.** The version registered on 8 December took abc as a hypothesis.
The README dates the proof without that hypothesis to 12 December 2026,
the date of the first such commit (21:02 UTC). Palomar registered
version 2 on 15 December at 12:01 UTC.

**Standing.** Claimed. Guillabert credits Claude with the proofs and Claude
and Codex with the ports. Palomar reports verification on 12 December
2026 at 22:50 UTC with `con-ron` and `nanoda` on Lean 4.35.0-rc2. Its
automated review on 13 December questioned priority, the scope of review
and the identification of version 1. The
[repository](https://github.com/max-otc/crx-erdos-367)
identifies the prior AI review as covering version 1. The statements and
records were read on 2026-12-20. No proof was rebuilt or replayed here.
