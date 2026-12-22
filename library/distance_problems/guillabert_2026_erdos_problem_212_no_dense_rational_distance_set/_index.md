---
name: distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set
title: "Guillabert: Erdős Problem 212 from the joint radical bound"
desc: |
  Max Guillabert gives a Lean proof of the negative answer to the
  Erdős–Ulam problem. The argument adapts Pasten's reduction using
  a Belyi polynomial and a joint radical estimate.
license: Apache-2.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T02:30:42Z
---

# Guillabert: Erdős Problem 212 from the joint radical bound

[[distance_problems/_index|..]]

[[distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 212.

[[distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/not_erdos_212|not_erdos_212]]: Guillabert's Lean theorem proves that no dense subset of the complex
plane has rational distances between all distinct pairs of points.

***

Max Guillabert, *Erdős Problem #212: no dense rational-distance set, from
the openai/math joint radical bound*, Lean 4 development,
[max-otc/crx-erdos-212](https://github.com/max-otc/crx-erdos-212/tree/730fd86d540a676e68fb07e9af8e95a85a53518d),
registered on 19 December 2026 as
[PALOMAR-2026-12-19-000062 v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000062&version=1).
The [prize submission](https://github.com/TheJustinSunPrize/awards/pull/5824)
reports a public push of the proof on 13 December 2026 UTC and claims
credit for the formalization only. The README credits Codex and Claude
with writing the Lean argument. The project uses Lean 4.35.0-rc2.

**Argument.** The
[[distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/not_erdos_212|main theorem]]
uses five fixed points in a hypothetical dense set. The README credits
Pasten's reduction and names two inputs from the unrefereed
[OpenAI Lean development](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI),
`jointRadicalBound` and `exists_belyi`. It describes four changes to
proofs in the imported files for compatibility with Mathlib.

**Held source.** The
[archive](evidence/assets/erdos_212_formalization.tar.gz) contains the
entire registered tree, including the OpenAI sources and their notices.
The repository's `LICENSE`, `OAI/LICENSE` and README give Apache-2.0
(read 22 December 2026). The [replay script](evidence/util/replay.sh)
fetches the pinned dependencies and checks the proof offline.

**Read status.** Claims checked in `Solution.lean` and `Challenge.lean`.
The README, metadata, parts of `Distances.lean` and the Palomar report
were read. The
[[distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/evidence/verify/replay_receipt|kernel replay]]
and
[[distance_problems/guillabert_2026_erdos_problem_212_no_dense_rational_distance_set/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 establish the negative answer for Euclidean distance.

**Bears on.**

- [[../wiki/problems/distance_problems/E0212/_index|Problem 212]] asks
  for the set whose existence the Lean theorem denies.
