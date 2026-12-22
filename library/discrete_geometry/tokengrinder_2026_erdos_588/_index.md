---
name: discrete_geometry/tokengrinder_2026_erdos_588
title: Erdős problem 588 in Lean
desc: |
  For each fixed $k\ge4$, Tokengrinder proves that $n$ points in the real
  plane with no $k+1$ collinear determine $o(n^2)$ lines with exactly $k$
  points, extending Epoch AI's Lean proof for $k=4$.
license: Apache-2.0
created: 2026-12-20T02:30:32Z
updated: 2026-12-21T22:39:23Z
---

# Erdős problem 588 in Lean

[[discrete_geometry/_index|..]]

[[discrete_geometry/tokengrinder_2026_erdos_588/erdos_588|erdos_588]]: Tokengrinder proves that the maximum count of lines with exactly $k$
points is $o(n^2)$ if $k\ge4$ is fixed and no $k+1$ points are collinear.

[[discrete_geometry/tokengrinder_2026_erdos_588/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 588.

***

Tokengrinder (GitHub handle `tokengr1nder`), *Erdős problem 588 in Lean*,
[revision of 15 December 2026](https://github.com/tokengr1nder/Erdos588/tree/aebd8ab627eee5789942ed4939baf9f8d441126b).
[Palomar's version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-18-000143&version=1)
was published on 18 December 2026. The README credits OpenAI Codex with
the adaptation and Gemini with earlier exploratory work.

**License.** The `LICENSE` and README, read on 20 December 2026, give
Apache-2.0 for original contributions. The README credits Epoch AI's
GPT-6.2 Astra development for #101 as the basis of the proof and identifies
its reused material as CC BY 4.0. The extracted Formal Conjectures
definitions are Apache-2.0. The
[archive](evidence/assets/erdos_588_formalization.tar.gz) contains the
entire registered tree with its notices.

The formalization allows a fixed cap on how many dual lines can meet at
a point. The proof outline describes changes to the sweep estimates and
to the final additive obstruction to account for that cap. The README
credits Nempnett Thrubwell's
[preprint](https://hexagonmath.org/abs/2612.01655v1) as motivation and
says the Lean proof uses no assumption about collinear triples on cubics.

**Read status.** The README was read for the argument. The
[[discrete_geometry/tokengrinder_2026_erdos_588/evidence/verify/replay_receipt|kernel replay]]
and
[[discrete_geometry/tokengrinder_2026_erdos_588/evidence/verify/statement_fidelity/grade|graded statement review]]
establish the bound for each fixed $k\ge4$.

**Bears on.** [[../wiki/problems/discrete_geometry/E0588/_index|#588]]
and, by taking the fixed parameter to be four,
[[../wiki/problems/discrete_geometry/E0101/_index|#101]].
