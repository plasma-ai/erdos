---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs
title: "Leung: Formal Conjectures Proofs"
desc: |
  A collection of Lean 4 developments for formal-conjectures. Among the
  claims are the order of the Erdős–Rogers function for triangles in
  $K_4$-free graphs and a negative answer to the logarithmic bound question
  for additive complements to the primes.
license: Apache-2.0
created: 2026-12-20T02:30:32Z
updated: 2026-12-22T02:30:42Z
---

# Leung: Formal Conjectures Proofs

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_1183|erdos_1183]]: Mira Leung claims a Lean proof that the guaranteed size of a monochromatic
union-closed family grows faster than every power and slower than every
exponential of base greater than one.

[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_1189_parts_iii|erdos_1189_parts_iii]]: Mira Leung claims a Lean proof that the largest reciprocal sum for $k$
irreducible covering moduli has order $\log k$.

[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_1199|erdos_1199]]: Mira Leung formalizes the two-color theorem of Huang, Lian, Shao, Xiao,
Xu and Zhang on infinite sumsets with repetitions.

[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_1201|erdos_1201]]: Mira Leung claims the lower-density bound for every positive epsilon
and eta in Lean, including the case epsilon equals one half.

[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_32_log_bound|erdos_32_log_bound]]: Leung formalizes Radomskii's claim that no additive complement of the
primes has counting function $O(\log N)$.

[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_566|erdos_566]]: Howe, Huffman, Kohlmeyer and Kruer's disproof, ported by Mira Leung,
gives a graph satisfying the local edge bound that is not Ramsey
size linear.

[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_569|erdos_569]]: Mira Leung proves that for each $k\ge1$ the least coefficient in the
odd-cycle Ramsey inequality is $2k+1$.

[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_573|erdos_573]]: Leung's Lean formalization of the construction of Howe, Huffman, Kohlmeyer
and Kruer proves that the proposed asymptotic fails for graphs of girth at
least five.

[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_60|erdos_60]]: Leung's Lean development disproves the uniform square-root lower bound
for four-cycle counts above the extremal number.

[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_620|erdos_620]]: Mira Leung's Lean development proves that the largest triangle-free induced
subgraph guaranteed in a $K_4$-free graph on $n$ vertices has order
$\sqrt{n\log n}$.

[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_643|erdos_643]]: Leung's Lean formalization proves the asymptotic for the forcing
threshold for every fixed positive uniformity, including the
coefficient one for all uniformities at least three.

[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_706|erdos_706]]: Mira Leung disproves a polynomial bound for the chromatic number
of finite distance graphs in the Euclidean plane in terms of the
number of forbidden distances.

[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_876_parts_i|erdos_876_parts_i]]: Leung's Lean statement excludes an infinite sum-free sequence of positive
integers whose $n$th gap is less than $n$ for all sufficiently large $n$.

[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_911|erdos_911]]: Mira Leung's Lean proof gives a uniform superlinear lower bound in
the density for the size Ramsey number divided by the edge count.

[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_995|erdos_995]]: Mira Leung claims a Lean disproof of the universal almost-everywhere
$o(N\sqrt{\log\log N})$ bound even for centered functions.

[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_996|erdos_996]]: Mira Leung proves that no triple-logarithmic Fourier tail exponent
guarantees almost-everywhere convergence to the integral along all
lacunary sequences.

[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/_index|evidence/]]: Lean source, reproduction and review records for ten Lean projects.

***

Mira Leung,
[*Formal Conjectures Proofs*](https://github.com/miraleung/formal-conjectures-proofs),
2026. The
[README of 1 December](https://github.com/miraleung/formal-conjectures-proofs/blob/e9d5fe02a609187db84fd7e2d27c0199b09d4fd0/README.md)
describes separate Lean 4 projects for statements from
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures).
Each Palomar registration identifies a project folder and a revision of the
repository. Within the folder, `Challenge.lean` gives the statement,
`Solution.lean` supplies the proposed proof and `comparator.json` names the
declarations to compare.

**Bears on.** The scope and credits vary by project.

- [[../wiki/problems/additive_bases/E0032/_index|Problem 32]].
  [`erdos-32-log-bound`](https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000062&version=1)
  states Radomskii's negative answer to the $O(\log N)$ question for
  additive complements to the primes. The theorem leaves the
  $o((\log N)^2)$ question open.
- [[../wiki/problems/ramsey_theory/E0566/_index|Problem 566]].
  [`erdos-566`](https://palomar-registry.org/entry?id=PALOMAR-2026-12-08-000004&version=1)
  lists Will Howe, Grant Huffman, Jensen Kohlmeyer, Liam Kruer and Mira Leung.
  The entry describes a port of the first four authors' Lean disproof of
  Ramsey size linearity for graphs in which each set of $k\ge2$ vertices
  spans at most $2k-3$ edges.
- [[../wiki/problems/extremal_graph_theory/E0620/_index|Problem 620]].
  [`erdos-620`](https://palomar-registry.org/entry?id=PALOMAR-2026-12-10-000002&version=1)
  states $f_{3,4}(n)=\Theta(\sqrt{n\log n})$. Leung credits Morris,
  Sahasrabudhe and Verstraëte for the construction and OpenAI for the
  independence bound used in the opposite direction.
- [[../wiki/problems/set_systems/E0643/_index|Problem 643]].
  [`erdos-643-parts-i`](https://palomar-registry.org/entry?id=PALOMAR-2026-12-03-000039&version=1)
  states the asymptotic threshold for two distinct pairs of disjoint edges
  with the same union for every fixed uniformity $t\ge1$. The
  [project README of 3 December](https://github.com/miraleung/formal-conjectures-proofs/blob/ef2479f8deb153a4cc46ddec9359ba0277806cdc/erdos-643-parts-i/README.md)
  credits Zhang for $t=3$ and Huang, Ma and Yang for $t\ge4$.
- [[../wiki/problems/covering_systems/E1189/_index|Problem 1189]].
  [`erdos-1189-parts-iii`](https://palomar-registry.org/entry?id=PALOMAR-2026-12-12-000013&version=1)
  claims that the maximum reciprocal sum over irreducible covering sets
  of size $k$ has order $\log k$. The construction gives a claimed lower
  bound of $(\log k)/64$ for $k\ge262144$.

**Formal proofs.** Leung formalizes three results of Howe, Huffman,
Kohlmeyer and Kruer. The first two disprove
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_60|the uniform square-root bound for four-cycles]]
and
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_573|the triangle and four-cycle asymptotic]].
The third gives
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_911|a superlinear size Ramsey bound in the density]].
In analysis, Leung proves that
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_996|no triple-logarithmic exponent suffices]]
for almost-everywhere convergence along every lacunary sequence.

**Held versions and license.** Each archive holds the complete repository
at the commit registered for the indicated projects. The root `LICENSE`
at each revision gives Apache-2.0 (read 21 December 2026).

- [Problems 60, 573, 706 and 911](evidence/assets/erdos_60_formalization.tar.gz),
  commit `1c0bc1e398939d7f6bb512efbb0c844a60a33041`
  ([license](https://github.com/miraleung/formal-conjectures-proofs/blob/1c0bc1e398939d7f6bb512efbb0c844a60a33041/LICENSE)).
- [Problems 643 and 996](evidence/assets/erdos_996_formalization.tar.gz),
  commit `e9d5fe02a609187db84fd7e2d27c0199b09d4fd0`
  ([license](https://github.com/miraleung/formal-conjectures-proofs/blob/e9d5fe02a609187db84fd7e2d27c0199b09d4fd0/LICENSE)).
- [Problem 566](evidence/assets/erdos_566_formalization.tar.gz),
  commit `8408bf583121c0af9081233c56d573ab5d8e6ca0`
  ([license](https://github.com/miraleung/formal-conjectures-proofs/blob/8408bf583121c0af9081233c56d573ab5d8e6ca0/LICENSE)).
- [Problem 569](evidence/assets/erdos_569_formalization.tar.gz),
  commit `7cf6c8a74b007417e4252bd9a7b4db1e8b0da5ee`
  ([license](https://github.com/miraleung/formal-conjectures-proofs/blob/7cf6c8a74b007417e4252bd9a7b4db1e8b0da5ee/LICENSE)).
- [Problem 1199](evidence/assets/erdos_1199_formalization.tar.gz),
  commit `fe89b6601e7a779f9a0a9832644ef2b1dbdcad17`
  ([license](https://github.com/miraleung/formal-conjectures-proofs/blob/fe89b6601e7a779f9a0a9832644ef2b1dbdcad17/LICENSE)).
- [Problem 620](evidence/assets/erdos_620_formalization.tar.gz),
  commit `685fd7877cffea5a0bbdba88015276fabf0b84c0`
  ([license](https://github.com/miraleung/formal-conjectures-proofs/blob/685fd7877cffea5a0bbdba88015276fabf0b84c0/LICENSE)).

**Read status.** The Lean `v4.35.0-rc2` builds, Comparator checks and
kernel replays passed for
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/replay_receipt|60, 573, 911 and 996]]
on 21 December 2026 and
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/replay_receipt_2|566, 569, 643, 706 and 1199]]
on 22 December 2026. The result pages link the graded statement reviews.
The [[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/_index|reproduction instructions]]
give the commands for each project.

For [[extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_620|Problem 620]],
the registered challenge leaves the answer undefined. The
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/replay_receipt_3|separate replay]]
against a statement specifying the rate passed on 22 December 2026.
For Problems 32 and 1189 the statements and definitions were read at
the registered revisions above.
