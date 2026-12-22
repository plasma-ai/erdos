---
name: arithmetic_functions/guillabert_2026_erdos_problem_367
title: "Guillabert (2026): Erdős Problem 367"
desc: |
  Max Guillabert proves the first bound in Lean from OpenAI's abc theorem.
  A separate development gives the failure of the quadratic bound by cubing
  solutions of a Pell equation.
license: Apache-2.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T03:14:38Z
---

# Guillabert (2026): Erdős Problem 367

[[arithmetic_functions/_index|..]]

[[arithmetic_functions/guillabert_2026_erdos_problem_367/erdos_367_parts_i|erdos_367_parts_i]]: Guillabert proves in Lean that the product of powerful parts of
$k$ consecutive integers starting at $n$ is at most $n^{2+o(1)}$ for
every fixed positive $k$.

[[arithmetic_functions/guillabert_2026_erdos_problem_367/erdos_367_parts_ii|erdos_367_parts_ii]]: Guillabert claims a Lean proof of van Doorn's negative answer to the
quadratic bound by a Pell construction with a large power of three in
the middle term.

[[arithmetic_functions/guillabert_2026_erdos_problem_367/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 367.

***

Max Guillabert,
[*Erdős Problem #367, part (i)*](https://github.com/max-otc/crx-erdos-367/tree/aac0884771179a23cea6d36ba14e283c34ec3229),
Lean 4.35.0-rc2, dated 12 December 2026. The
[Palomar record](https://palomar-registry.org/entry?id=PALOMAR-2026-12-08-000078&version=2)
of 15 December covers this version. Its predecessor, registered on
8 December, took abc as a hypothesis. The file `formalization.yaml` credits
Claude with writing the proofs and Codex and Claude with porting them.
The [archive](evidence/assets/erdos_367_formalization.tar.gz) holds the
entire registered revision, including the port of OpenAI's abc proof
under `OAI/` and its license. The [replay script](evidence/util/replay.sh)
fetches the pinned dependencies and checks the proof offline.

**First bound.** The proof of
[[arithmetic_functions/guillabert_2026_erdos_problem_367/erdos_367_parts_i|part (i)]]
formalizes the argument of de Weger and van de Woestijne, Proposition 3.3,
as presented by Shorey and Tijdeman, §8, according to the README.
`Solution.lean` describes the OpenAI files as copied verbatim, but
`OAI/PATCHES.md` lists changes in four files for the Mathlib version used.
It reports no change of statement.

**Second bound.** Guillabert's
[development of 8 December](https://github.com/max-otc/crx-erdos-367/tree/969a588b802f920e9c7275f4f066ee93e25146ad)
gives a separate
[[arithmetic_functions/guillabert_2026_erdos_problem_367/erdos_367_parts_ii|deduction of part (ii)]]
without abc, crediting van Doorn. In this version the combined theorem
`erdos_367_of_abc` takes abc as a hypothesis. The README lists `sorryAx`
for the alternative `erdos_367` using Alpöge's statement.

**License.** The registered revision's `LICENSE`, `OAI/LICENSE` and
`formalization.yaml` give Apache-2.0 (read 22 December 2026). The README
records the same license for the definitions and statements from Formal
Conjectures. The 8 December README, read on 20 December 2026, separates
the files in `Alpoge/` from that license. The archive omits no files
of the registered revision and holds no earlier revision.

**Read status.** Proof verified for `Erdos367.erdos_367.parts.i` in
version 2. The
[[arithmetic_functions/guillabert_2026_erdos_problem_367/evidence/verify/replay_receipt|kernel replay]]
of 22 December 2026 covers its dependencies, including the port of
OpenAI's proof. The
[[arithmetic_functions/guillabert_2026_erdos_problem_367/evidence/verify/statement_fidelity/grade|graded statement review]]
of that day covers the first question alone. The 8 December
development for part (ii) remains at claims checked. Its definitions
and selected proof steps were read on 20 December 2026 without a build.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0367/_index|Problem 367]] asks
  for the two bounds in order. The registry entry covers the first only.
