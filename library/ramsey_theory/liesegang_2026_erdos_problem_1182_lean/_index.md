---
name: ramsey_theory/liesegang_2026_erdos_problem_1182_lean
title: Erdős Problem 1182 in Lean 4
desc: |
  Liesegang proves in Lean that the maximum edge count of a connected
  $3$-good graph has order $n^{3/2}\sqrt{\log n}$ and the threshold
  guaranteeing $3$-goodness for every connected graph has order $n$.
license: Apache-2.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T02:47:05Z
---

# Erdős Problem 1182 in Lean 4

[[ramsey_theory/_index|..]]

[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 1182.

[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_i|part_i]]: Liesegang proves $f(n)=\Theta(n^{3/2}\sqrt{\log n})$.

[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_ii|part_ii]]: Liesegang proves $F(n)=\Theta(n)$.

[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_iii|part_iii]]: Liesegang proves that $F(n)/n$ does not tend to infinity.

***

Liesegang (account), *Erdős Problem 1182 in Lean 4*,
[repository](https://github.com/Liesegang/erdos-1182-lean/tree/92fa79dc1e872d725aa07c13b507c7f217a1b64a),
version
[registered with Palomar](https://palomar-registry.org/entry?id=PALOMAR-2026-11-28-000021&version=1)
on 28 November 2026. The README credits Claude Fable 5.2 with the
proofs, Lean code and text.

**Held source.** The
[archive](evidence/assets/erdos_1182_formalization.tar.gz) contains the
entire registered tree at `92fa79dc1e872d725aa07c13b507c7f217a1b64a`.
The repository's `LICENSE` gives Apache 2.0 (read 2026-12-20). The
[replay script](evidence/util/replay.sh) fetches the pinned dependencies
and checks the proofs offline.

**Digest.** The declarations in `Solution.lean` address all three
questions in [[../wiki/problems/ramsey_theory/E1182/_index|Problem 1182]].
For the
[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_i|largest good graph]]
the development uses the triangle-free process. It combines a tree
embedding with a sparse expanding graph for the
[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_ii|universal threshold]]
and deduces
[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_iii|failure of divergence]].

**Read status.** The definitions, theorem statements, final steps and
README outline were read. The
[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/evidence/verify/replay_receipt|kernel replay]]
on Lean `v4.35.0-rc2` covered all eight registered targets. The
[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 confirms that the three main targets answer both
order-of-magnitude questions and the question about divergence.
