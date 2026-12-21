---
name: ramsey_theory/liesegang_2026_erdos_problem_1182_lean
title: Erdős Problem 1182 in Lean 4
desc: |
  Liesegang claims a Lean proof of both orders of magnitude for the
  extremal edge counts of connected graphs with triangle Ramsey number
  $2n-1$.
license: Apache-2.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# Erdős Problem 1182 in Lean 4

[[ramsey_theory/_index|..]]

[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_i|part_i]]: Liesegang claims $f(n)=\Theta(n^{3/2}\sqrt{\log n})$.

[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_ii|part_ii]]: Liesegang claims $F(n)=\Theta(n)$.

[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_iii|part_iii]]: Liesegang claims that $F(n)/n$ does not tend to infinity.

***

Liesegang (account), *Erdős Problem 1182 in Lean 4*,
[repository](https://github.com/Liesegang/erdos-1182-lean/tree/92fa79dc1e872d725aa07c13b507c7f217a1b64a),
version
[registered with Palomar](https://palomar-registry.org/entry?id=PALOMAR-2026-11-28-000021&version=1)
on 28 November 2026. The repository's LICENSE gives Apache 2.0 (read
2026-12-20). No file is held. The README credits Claude Fable 5.2 with
the proofs, Lean code and text.

**Digest.** The declarations in `Solution.lean` address all three
questions in [[../wiki/problems/ramsey_theory/E1182/_index|Problem 1182]].
For the
[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_i|largest good graph]]
the development uses the triangle-free process. It combines a tree
embedding with a sparse expanding graph for the
[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_ii|universal threshold]]
and deduces
[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_iii|failure of divergence]].

**Read status.** Claims checked. The definitions and theorem statements
were read, with the final steps and README outline. The development was
not built or replayed here.
