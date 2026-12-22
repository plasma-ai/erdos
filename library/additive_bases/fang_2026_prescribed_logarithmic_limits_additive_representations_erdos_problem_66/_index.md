---
name: additive_bases/fang_2026_prescribed_logarithmic_limits_additive_representations_erdos_problem_66
title: Prescribed logarithmic limits for additive representations
desc: |
  Chengyi Fang's Lean development proves an asymptotic
  $c\log n$ for the ordered two-sum count through all integers, for any
  prescribed positive real $c$.
license: CC-BY-4.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T03:05:59Z
---

# Prescribed logarithmic limits for additive representations

[[additive_bases/_index|..]]

[[additive_bases/fang_2026_prescribed_logarithmic_limits_additive_representations_erdos_problem_66/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 66.

[[additive_bases/fang_2026_prescribed_logarithmic_limits_additive_representations_erdos_problem_66/theorem_1|theorem_1]]: Fang proves that for any $c>0$ one infinite set of positive integers
has ordered two-sum count asymptotic to $c\log n$ for all large $n$.

***

Chengyi Fang, *Prescribed logarithmic limits for additive representations in
Erdős problem 66*, [Zenodo 25121854](https://doi.org/10.5281/zenodo.25121854),
12 December 2026, 21 pp., and
[Hexagon 2612.01527v1](https://hexagonmath.org/2612.01527v1), 13 December.
The edition read is
[the Zenodo PDF](https://zenodo.org/api/records/25121854/files/erdos-66-limit.pdf/content).
Page 21 credits Fang with directing MathLab and specifying the verification
criteria, and OpenAI Codex with the mathematics, writing, formalization and
checks. The paper makes no claim of priority and cites JenW1N's earlier
Conjectures.io record.

**Result.**
[[additive_bases/fang_2026_prescribed_logarithmic_limits_additive_representations_erdos_problem_66/theorem_1|Theorem 1]]
states that a single set of positive integers can realize a prescribed
positive limit over all integers. The construction restricts digits by
quadratic curves and colors pairs of possible roots. Many sums can then use
the same estimates for fluctuations about the expected count.

**Lean development.** The paper accompanies the
[MathLab release](https://github.com/F1Justin/MathLab/releases/tag/erdos-66-limit-v1.0.0).
The
[Lean source](https://github.com/F1Justin/MathLab/tree/c10dd69e2898d285a6b277aa6172b3d72cf417b5)
of 12 December 2026 is the version in
[Palomar's entry](https://palomar-registry.org/entry?id=PALOMAR-2026-12-14-000045&version=1)
of 14 December. It implements the finite probability spaces and compactness
argument of Appendix A.

**Held source.** The
[archive](evidence/assets/erdos_66_formalization.tar.gz) holds the full
registered tree of `F1Justin/MathLab` at
`c10dd69e2898d285a6b277aa6172b3d72cf417b5`. The
[replay script](evidence/util/replay.sh) fetches the pinned dependencies
and checks all six targets offline.

**License.** Read on 2026-12-20. Zenodo gives CC BY 4.0 for the paper and
documentation, MIT for the original code and Apache-2.0 for the Formal
Conjectures files. Hexagon gives CC BY 4.0. No PDF is held. The registered
tree's `LICENSE` gives MIT. Its README retains Apache-2.0 for the indicator
and convolution modules, the adapted problem file and code taken from
them (read 22 December 2026). The archive includes `licenses/Apache-2.0.txt`.

**Read status.** Proof verified for the six registered Lean targets. The
[[additive_bases/fang_2026_prescribed_logarithmic_limits_additive_representations_erdos_problem_66/evidence/verify/replay_receipt|kernel replay]]
and
[[additive_bases/fang_2026_prescribed_logarithmic_limits_additive_representations_erdos_problem_66/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 cover the prescribed ordered limits, count identity,
nonzero limit and unordered variants. The paper's statement, outline,
closing argument and parts of Appendix A were read. The main text's
almost sure estimates and sharper intermediate rates remain unchecked.

**Bears on.**

- [[../wiki/problems/additive_bases/E0066/_index|Problem 66]], with a free
  choice of positive limit.
