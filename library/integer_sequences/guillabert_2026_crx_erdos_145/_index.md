---
name: integer_sequences/guillabert_2026_crx_erdos_145
desc: |
  Max Guillabert's Lean formalization claims existence of the limit in
  Problem 145 for every nonnegative real exponent, using OpenAI's joint
  radical bound in Granville's argument.
license: Apache-2.0
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# integer_sequences/guillabert_2026_crx_erdos_145

[[integer_sequences/_index|..]]

[[integer_sequences/guillabert_2026_crx_erdos_145/erdos_145|erdos_145]]: Guillabert's Lean theorem states convergence for the gaps with left
endpoint at most $x$, normalized by $x$.

***

Max Guillabert, *Erdős Problem #145: squarefree gap moments from the
openai/math joint radical bound*, Lean 4,
[`max-otc/crx-erdos-145`](https://github.com/max-otc/crx-erdos-145/tree/061c3fd468071be6b72594bcc363e2224c1557b1).
The first commit is dated 13 December 2026 UTC. The README gives
12 December in local time and credits Codex and Claude with writing
the Lean argument under Guillabert's direction.

**Result.**
[[integer_sequences/guillabert_2026_crx_erdos_145/erdos_145|Erdos145.erdos_145]]
has no abc hypothesis. The README traces the short-interval estimate to
OpenAI's unrefereed `jointRadicalBound`. It describes four changes for
Mathlib renames to the imported files and reports only `propext`,
`Classical.choice` and `Quot.sound` for the theorem on Lean `v4.35.0-rc2`.

**License.** The repository's `LICENSE` and `formalization.yaml` give
Apache-2.0, read 2026-12-20. No file of this source is held.

**Read status.** Claims checked on 2026-12-20 in `Challenge.lean` and
`Solution.lean`. The README and final reduction were read for the proof
structure. No proof was verified or built here.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0145/_index|Problem 145]] asks
  for the limit in this formalization.
