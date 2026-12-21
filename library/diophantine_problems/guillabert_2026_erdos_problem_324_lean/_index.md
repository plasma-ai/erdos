---
name: diophantine_problems/guillabert_2026_erdos_problem_324_lean
title: Guillabert's Lean proof of Erdős Problem 324
desc: |
  Max Guillabert claims that a sufficiently large odd power of $X+1$
  works, using a four-term theorem from OpenAI's Vojta development.
license: Apache-2.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

# Guillabert's Lean proof of Erdős Problem 324

[[diophantine_problems/_index|..]]

[[diophantine_problems/guillabert_2026_erdos_problem_324_lean/erdos_324|erdos_324]]: Guillabert's Lean theorem states the existence of an integer polynomial
with distinct sums on the pairs $0\le a<b$, with no hypothesis.

***

Max Guillabert, *Erdős Problem #324: Lean proof from openai/math*,
[the revision of 14 December 2026](https://github.com/max-otc/crx-erdos-324/tree/a148f3fc5e2266efb9165090f3c212a829d59a43)
registered in
[Palomar version 2](https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000013&version=2).
The README credits OpenAI Codex and Anthropic Claude with writing the
Lean proof.

The
[[diophantine_problems/guillabert_2026_erdos_problem_324_lean/erdos_324|existence theorem]]
excludes collisions by a height bound on four signed powers. Its
[12 December posting](https://github.com/max-otc/crx-erdos-324/blob/bf9a696b866d351b9cdb9da296cb63d89e500ef6/Solution.lean)
already imports the needed theorem. The
[version 1 challenge](https://github.com/max-otc/crx-erdos-324/blob/88467a4c00809a8313823b6492bedf5481a4d640/Challenge.lean)
takes a weak four-term radical bound as a hypothesis.

**License.** The README and Palomar's source record give Apache-2.0,
read on 2026-12-20. No file of this source is held.

**Read status.** Claims checked against the final theorem in both
December 12 and December 14 revisions. The proof outline, the witness
in `FourPowers.lean`, the version 1 challenge and the two registry entries
were read. No build, replay or proof verification here.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0324/_index|#324]] asks for
  the polynomial in the Lean statement.
