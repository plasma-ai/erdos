---
name: ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests
title: Size Ramsey numbers of star forests
desc: |
  Robert Leshner's Lean 4 development whose theorem Erdos561.erdos_561 states
  the exact size Ramsey number of two star forests, the formula of Problem
  561; held here at its pinned commit, with the records of its rebuild and
  kernel replay of 2026-12-04 and of the graded review of its statement.
license: MIT
created: 2026-12-04T02:48:29Z
updated: 2026-12-04T04:57:48Z
---

# Size Ramsey numbers of star forests

[[ramsey_theory/_index|..]]

[[ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/erdos_561|erdos_561]]: For star forests F_1, F_2 of s, t >= 1 stars with n_1 >= ... >= n_s >= 1 and
m_1 >= ... >= m_t >= 1 leaves, the size Ramsey number of (F_1, F_2) is the
sum over 2 <= k <= s + t of max{n_i + m_j - 1 : i + j = k}; stated in Lean,
its proof rebuilt and replayed in the kernel here on 2026-12-04.

[[ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/_index|evidence/]]: The held Lean formalization of the Problem 561 formula, as its repository's
tree at the pinned commit, with the challenge, solution and Comparator
configuration it lacks, the script that rebuilds and replays it, and the
records of its replay and statement review of 2026-12-04.

***

Robert Leshner, *Erdős Problem 561: Size Ramsey Numbers of Star Forests*, a
Lean 4 formalization in
[rleshner/erdos-561](https://github.com/rleshner/erdos-561), with notes on
earlier proof attempts under `docs/history/`. The source version inspected is
commit `e295aeb88d59b15a0eeb2036712ea7d074a001fc`, of 3 December 2026 (23:48
UTC), a root commit with no earlier history. That tree is held in the
[[ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/_index|evidence folder]].

The README names Robert Leshner as author and adds: "AI assistance: The
mathematical proofs were completed by Google Neon and OpenAI Astra."
`CITATION.cff` names him as sole author. `LICENSE` is the MIT License,
"Copyright (c) 2026 Robert Leshner", which permits copies with its notice
kept; the held archive is a copy on those terms. These files were read at the
pinned commit on 2026-12-04; this card records their terms without changing
their attribution.

## Results and scope

The README names one theorem as the result, `Erdos561.erdos_561`, declared in
`Erdos561.lean` at line 104. Let $F_1$ be the vertex-disjoint union of the
stars $K_{1,n_1},\ldots,K_{1,n_s}$ and $F_2$ that of
$K_{1,m_1},\ldots,K_{1,m_t}$, with $s,t\ge1$, $n_1\ge\cdots\ge n_s\ge1$ and
$m_1\ge\cdots\ge m_t\ge1$. The theorem states

$$
\hat R(F_1,F_2)=\sum_{k=2}^{s+t}\max\{n_i+m_j-1:i+j=k\},
$$

where $\hat R(F_1,F_2)$ is the least number of edges of a graph every red-blue
colouring of whose edges has a red copy of $F_1$ or a blue copy of $F_2$. This
is the formula of
[[ramsey_theory/burr_1978_ramsey_minimal_graphs_multiple_copies/conjecture_p194|the 1978 star-forest conjecture]],
for every pair of star forests, stars with one edge included. The
[[ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/erdos_561|result page]]
states it in full and quotes the Lean.

The theorem's statement is Formal Conjectures' statement of the problem,
`Erdos561.erdos_561` in `FormalConjectures/ErdosProblems/561.lean` at commit
`9097e2f90e66d2f6244209cb1c07f7120d17ec53`, with that file's local notation
for the star forests written out. Its size Ramsey number is Formal
Conjectures' `SimpleGraph.sizeRamsey`, which the development imports and does
not redefine.

## Method and formal evidence

The README's proof map: the upper bound takes one host star for each index
$k$, with as many leaves as the maximum $l_k$; the lower bound is a strong
induction on families of shifted star forests, in which a bound on the
matching number keeps the shift at zero and a dispatcher sends the remaining
cases to two branches, one split by trapped layers and one using a Tutte–Berge
bound on the vertices of maximum degree.

The development pins Lean `v4.33.1` in `lean-toolchain` and requires Formal
Conjectures at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` in
`lakefile.toml`; `lake-manifest.json` pins Mathlib at
`0df444a360eaa60ab8c11dca51a86af692955474`, its tag `v4.33.1`, and Mathlib's
own dependencies. It uses Lean's module system. Its library is 396 modules,
185,877 lines and 11,527,624 bytes of Lean, and it raises `maxHeartbeats` 120
times, up to 6,000,000. A text search of the library finds `sorry` only in
comments and docstrings, and no `axiom`, `admit`, `native_decide`,
`implemented_by`, `extern` or `unsafe`; a text search is not a check of the
proof. The source's `scripts/verify.py` builds the modules, compiles Formal
Conjectures' file with its `sorry` replaced by the theorem, and audits the
axioms; the README says that Lean reports exactly `propext`,
`Classical.choice` and `Quot.sound` for the theorem.

Formal verification. On 2026-12-04 this corpus rebuilt the development from
the held tree, at its own toolchain, offline in a sandbox. Comparator accepted
`Erdos561.erdos_561` against a challenge that is Formal Conjectures' statement
with its imports replaced; the theorem's whole dependency closure, 45,087
constants, was replayed in the kernel from an empty environment; its type is
the challenge's type; and it uses the axioms `propext`, `Classical.choice` and
`Quot.sound` alone. The
[[ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/replay_receipt|replay receipt]]
records the run, with the two earlier attempts of that day and why each
stopped. A graded statement review of the same day found that the
challenge's statement is the formula of Problem 561's modified Statement for
every pair of star forests
([[ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/verify/statement_fidelity/grade|grade]]).
The
[[ramsey_theory/leshner_2026_size_ramsey_numbers_star_forests/evidence/_index|evidence folder]]
holds the tree, the challenge, the solution module, Comparator's
configuration, the script that rebuilds and replays the tree, and those
records. A formal proof checks the proof term; the written account of the
proof in the source's README was not reviewed.

Read status: claims checked, for the statement only. On 2026-12-04 the
statement of `Erdos561.erdos_561` (`Erdos561.lean`, lines 104 to 118) was read
clause by clause against Formal Conjectures' file at the pinned commit (lines
35 to 66) and its definition of `sizeRamsey`
(`FormalConjecturesForMathlib/Combinatorics/SimpleGraph/SizeRamsey.lean`,
lines 43 to 48), and the README, `CITATION.cff`, `LICENSE`, `lakefile.toml`,
`lake-manifest.json` and `scripts/verify.py` were read. The proof was not
read; the kernel checked it, as the receipt records.

## Bears on

- [[../wiki/problems/ramsey_theory/E0561/_index|Problem 561]]: the theorem
  states the formula of the modified Statement for every pair of star
  forests; the proof was rebuilt and replayed here on 2026-12-04, and the
  problem's claim page records the acceptance.
