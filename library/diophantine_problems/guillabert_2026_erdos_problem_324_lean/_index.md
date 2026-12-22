---
name: diophantine_problems/guillabert_2026_erdos_problem_324_lean
title: Guillabert's Lean proof of Erdős Problem 324
desc: |
  Max Guillabert proves the existence of an integer polynomial with
  distinct pair sums using a four-term theorem from OpenAI's Vojta
  development.
license: Apache-2.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T02:30:42Z
---

# Guillabert's Lean proof of Erdős Problem 324

[[diophantine_problems/_index|..]]

[[diophantine_problems/guillabert_2026_erdos_problem_324_lean/erdos_324|erdos_324]]: Guillabert proves that some integer polynomial has distinct sums
on the pairs $0\le a<b$, with no hypothesis.

[[diophantine_problems/guillabert_2026_erdos_problem_324_lean/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 324.

***

Max Guillabert, *Erdős Problem #324: Lean proof from openai/math*,
[max-otc/crx-erdos-324](https://github.com/max-otc/crx-erdos-324/tree/a148f3fc5e2266efb9165090f3c212a829d59a43)
at `a148f3fc5e2266efb9165090f3c212a829d59a43`, dated 14 December 2026
and registered on 18 December 2026 as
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

**Held source.** The
[archive](evidence/assets/erdos_324_formalization.tar.gz) contains the
entire registered tree, including OpenAI's Lean sources under `OAI/`.
`OAI/PATCHES.md` records the changes for Mathlib. Both `LICENSE` and
`OAI/LICENSE` give Apache-2.0, read on 2026-12-22. The
[replay script](evidence/util/replay.sh) fetches the pinned dependencies
and checks the proof offline.

**Read status.** Claims checked against the final theorem in the
12 and 14 December revisions. The proof outline, the witness in
`FourPowers.lean`, the version 1 challenge and both registry entries
were read. The
[[diophantine_problems/guillabert_2026_erdos_problem_324_lean/evidence/verify/replay_receipt|kernel replay]]
and
[[diophantine_problems/guillabert_2026_erdos_problem_324_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
of 2026-12-22 establish the existence theorem for version 2. The
statement does not specify an odd power of $X+1$.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0324/_index|#324]] asks for
  the polynomial in the Lean statement.
