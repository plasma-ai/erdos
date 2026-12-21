---
name: integer_sequences/guillabert_2026_crx_erdos_208
desc: |
  Max Guillabert's Lean proof of Problem 208 (i) claims a subpower bound
  on squarefree gaps using a joint radical estimate from OpenAI.
license: Apache-2.0
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# integer_sequences/guillabert_2026_crx_erdos_208

[[integer_sequences/_index|..]]

[[integer_sequences/guillabert_2026_crx_erdos_208/erdos_208_parts_i|erdos_208_parts_i]]: Guillabert claims in Lean that the gaps are bounded by every positive
power of their starting points, up to an exponent-dependent constant.

***

Max Guillabert, *Erdős Problem #208(i): squarefree gaps from the openai/math
joint radical bound*, Lean 4,
[`max-otc/crx-erdos-208`](https://github.com/max-otc/crx-erdos-208).
The
[first version](https://github.com/max-otc/crx-erdos-208/tree/e7a67d1071704d0ff47b0311207eccc6aab92b7e)
is dated 12 December 2026. The
[edition registered with Palomar](https://github.com/max-otc/crx-erdos-208/tree/87931bb4580e5e9846def9cd66d1cf8e6760aadc)
is dated 14 December and uses Lean `v4.35.0-rc2` and the module system.
The README credits Codex and Claude with the Lean argument.

**Result.**
[[integer_sequences/guillabert_2026_crx_erdos_208/erdos_208_parts_i|Erdos208.erdos_208.parts.i]]
uses the short-interval estimate in `Solution.lean`. The README identifies
OpenAI's unrefereed joint radical bound as the arithmetic input and records
four changes for Mathlib renames in the imported code. The
[Palomar record](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000061&version=1)
of 19 December 2026 identifies the same theorem.

**License.** The registered edition's `LICENSE` and `formalization.yaml`
give Apache-2.0, read 2026-12-20. No file of this source is held.

**Read status.** Claims checked on 2026-12-20 in both versions of
`Solution.lean`. The short-interval argument was read for its structure.
No proof was checked or built here.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0208/_index|Problem 208]] (i)
  is the theorem's full scope.
