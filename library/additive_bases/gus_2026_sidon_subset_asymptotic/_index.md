---
name: additive_bases/gus_2026_sidon_subset_asymptotic
title: "gus on the Sidon subset asymptotic"
desc: |
  The solver gus claims a sequence of finite real sets in which the largest
  Sidon subset falls a fixed proportion short of the square root of the
  cardinality.
license: reserved
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# gus on the Sidon subset asymptotic

[[additive_bases/_index|..]]

[[additive_bases/gus_2026_sidon_subset_asymptotic/target|target]]: The Lean target negates the assertion that the best uniform guarantee
for Sidon subsets of real sets of size N is asymptotic to the square
root of N.

***

Conjectures.io,
[result b03bcd66](https://conjectures.io/results/b03bcd66-f923-4d67-a866-76f87400bb8c),
solver handle gus, verified 27 November 2026 and certified 4 December 2026
according to the record. The
[Lean solution](https://conjectures.io/results/b03bcd66-f923-4d67-a866-76f87400bb8c/solution)
has no named author in its header.

**Provenance.** Record and proof read 20 December 2026. No file is held.
The [site terms](https://conjectures.io/terms) license submissions to
Conjectures.io alone, as recorded in the
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/_index|library's account of the terms]]
of 14 October 2026.

**Digest.** Deleting integers from a long interval is claimed to prevent any
Sidon subset from retaining close to the square root of the remaining size.
The proof transfers the obstruction to finite real sets in
[[additive_bases/gus_2026_sidon_subset_asymptotic/target|the final theorem]],
a claimed negative answer to the asymptotic question in
[[../wiki/problems/additive_bases/E0530/_index|Problem 530]].

**Read status.** Claims checked. The statement definitions, integer
construction's conclusion and transfer to the target were read. No replay
or independent proof check here.
