---
name: set_systems/mineev_devin_2026_resolving_erdos_problem_725
desc: |
  Mineev and Devin prove a uniform asymptotic for labeled Latin rectangles of
  every shape. The formula at one missing row also counts Latin squares.
license: Apache-2.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T02:47:05Z
---

# set_systems/mineev_devin_2026_resolving_erdos_problem_725

[[set_systems/_index|..]]

[[set_systems/mineev_devin_2026_resolving_erdos_problem_725/corollary_1_2|corollary_1_2]]: The number of labeled Latin squares of order $n$ is asymptotic to
$e^{5/6-n/2}(n!)^{3n}/(n^2)!$.

[[set_systems/mineev_devin_2026_resolving_erdos_problem_725/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 725.

[[set_systems/mineev_devin_2026_resolving_erdos_problem_725/theorem_1_1|theorem_1_1]]: Mineev and Devin give a factorial and exponential approximation with
relative error tending uniformly to zero for $0\le k<n$.

***

Daniel Alex Mineev and Devin, *Resolving Erdős Problem 725*,
[December 2026 edition](https://github.com/MrMineev/erdos725/blob/0f1d00c1d0d34ea2a5dfd5a6c66296522272620c/paper/erdos725.pdf),
and the Lean development
[MrMineev/erdos725](https://github.com/MrMineev/erdos725).
The paper credits Devin, an AI system of Cognition AI, with the argument,
formalization and text, under Mineev's direction and review. The
[Palomar record](https://palomar-registry.org/entry?id=PALOMAR-2026-12-06-000074&version=1)
of 6 December 2026 names Mineev alone as author of the formalization.

**Digest.** The
[[set_systems/mineev_devin_2026_resolving_erdos_problem_725/theorem_1_1|uniform count]]
treats the rows as ordered perfect matchings between columns and symbols.
When few rows are missing, the argument compares the numbers of ways to
fill the used positions for different choices of the unused graph. The
[[set_systems/mineev_devin_2026_resolving_erdos_problem_725/corollary_1_2|square formula]]
uses the unique completion of a rectangle with one missing row.

**Versions.** The
[November paper](https://mrmineev.com/articles/erdos725/erdos725.pdf)
and the December edition give the same Theorem 1.1 and Corollary 1.2 on
p. 2. The November development at
`fa44e05554fb3265ffb2c5d6a93f7c4fc98aa65f` lists formal-conjectures and
Goel and Sah's `sparse-majority-dynamics-lean` as dependencies. Its
`Erdos725Proof/Remaining.lean` invokes `regCountDense`. The registered
version lists only Mathlib v4.36.0 as a dependency. It uses a regular
bipartite graph count in the development itself (`regCountMid` for the
intermediate degrees) and copies the definitions of the rectangle and
its count into `Erdos725Def.lean`.

**Held source.** The
[archive](evidence/assets/erdos_725_formalization.tar.gz) contains the
entire registered tree at `0f1d00c1d0d34ea2a5dfd5a6c66296522272620c`,
including the December `paper/erdos725.pdf` and its TeX source. The
repository's `LICENSE` and `formalization.yaml` give Apache 2.0, read
2026-12-22. The November PDF is not held. Its title page gives no separate
terms. The [replay script](evidence/util/replay.sh) fetches the pinned
dependencies and checks the proof offline.

**Read status.** Claims checked on pp. 1–2 of both editions and in the
Lean statements and definitions. The proof outline, priority discussion
and selected final Lean steps were read. The
[[set_systems/mineev_devin_2026_resolving_erdos_problem_725/evidence/verify/replay_receipt|kernel replay]]
and
[[set_systems/mineev_devin_2026_resolving_erdos_problem_725/evidence/verify/statement_fidelity/grade|graded statement review]]
of 2026-12-22 establish the two asymptotics. The review derives the
completion identity separately. The paper's explicit error estimates
are outside the two targets.

**Bears on.** The two statements together answer the full range asked
about in [[../wiki/problems/set_systems/E0725/_index|Problem 725]].
