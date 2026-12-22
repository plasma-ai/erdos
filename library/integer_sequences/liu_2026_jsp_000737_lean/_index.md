---
name: integer_sequences/liu_2026_jsp_000737_lean
title: "Liu, Short intervals between divisors (2026)"
desc: |
  Peilin Liu proves the uniform counting bound of Problem 873 in
  Lean by bounding how many divisors of a block's least common
  multiple can lie in a short interval.
license: Apache-2.0
created: 2026-12-22T03:53:47Z
updated: 2026-12-22T03:53:47Z
---

# Liu, Short intervals between divisors (2026)

[[integer_sequences/_index|..]]

[[integer_sequences/liu_2026_jsp_000737_lean/erdos_873|erdos_873]]: For each strictly increasing sequence $A$ of positive integers and
each $\varepsilon>0$, some $k\ge1$ gives $F(A,X,k)<X^\varepsilon$
for every real $X>0$.

[[integer_sequences/liu_2026_jsp_000737_lean/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 873.

[[integer_sequences/liu_2026_jsp_000737_lean/uniform|uniform]]: Liu proves that for each positive exponent one block length suffices
for all strictly increasing sequences of positive integers and all
positive real thresholds.

***

Peilin Liu, *Short intervals between divisors*,
[peilinliu66-dev/jsp-000737-lean](https://github.com/peilinliu66-dev/jsp-000737-lean/tree/103c3009c4563e483cc3c9ae883917f01f048851),
the revision of 12 December 2026 UTC linked in the
[JSP-000724 submission](https://github.com/TheJustinSunPrize/awards/pull/5779).
The README dates the work 13 December. Liu credits OpenAI Codex with
assistance and adapts the definition and statement in `JSP724.lean`
from Formal Conjectures.

**Digest.** For fixed $\delta>0$, Liu bounds the number of divisors
of $n$ in $[u,u(1+n^{-\delta})]$ uniformly in $n\ge1$ and $u>0$.
He applies OpenAI's joint radical bound to ratios of divisors.
Taking $n$ to be the least common multiple of a long block forces
a gap between terms of the block. Summing the resulting increases
in a truncated logarithm gives the
[[integer_sequences/liu_2026_jsp_000737_lean/uniform|uniform counting bound]]
and hence the
[[integer_sequences/liu_2026_jsp_000737_lean/erdos_873|fixed-sequence theorem]].
This proves the conclusion of
[[number_theory/liu_2026_number_theory_notes/erdos_873|Corollary 2 in Liu's note]]
without its reciprocal moment estimate.

**Held source.** The
[archive](evidence/assets/erdos_873_formalization.tar.gz) contains
the complete tree at `103c3009c4563e483cc3c9ae883917f01f048851`,
including 646 files from
[OpenAI's Lean development](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI).
The project's `LICENSE`, the header of `JSP724.lean` and the upstream
[OpenAI license](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/LICENSE)
give Apache-2.0 (read 22 December 2026). The written note is a
separate source. The
[[integer_sequences/liu_2026_jsp_000737_lean/evidence/_index|reproduction instructions]]
describe the comparison statements and the offline checks.

**Read status.** Proof verified for `Erdos873.uniform` and
`Erdos873.erdos_873` by the
[[integer_sequences/liu_2026_jsp_000737_lean/evidence/verify/replay_receipt|kernel replay]]
on Lean `v4.34.1` and the
[[integer_sequences/liu_2026_jsp_000737_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026. The replay includes the dependencies from OpenAI's
proof. The statement review covers only the two counting theorems.
The targets for Problems 886 and 887 are outside these checks.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0873/_index|Problem 873]].
  The uniform theorem chooses the block length before the sequence
  and the threshold.
