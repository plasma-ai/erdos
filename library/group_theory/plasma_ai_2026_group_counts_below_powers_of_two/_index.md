---
name: group_theory/plasma_ai_2026_group_counts_below_powers_of_two
title: Group counts below powers of two
desc: |
  Plasma AI's computer-assisted proof for every exponent and its partial
  Lean formalization, with a conditional reduction for the full comparison.
license: Apache-2.0
created: 2026-12-17T08:50:21Z
updated: 2026-12-22T04:33:25Z
---

# Group counts below powers of two

[[group_theory/_index|..]]

[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence/_index|evidence/]]: The complete source tree for Problem 1160, including the paper, the
computations and the separate Lean formalization with 41 targets.

[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/finite_comparisons|finite_comparisons]]: The pointwise comparison through exponent 15, strict below 32768 at
exponent 15, and the strict cumulative inequalities from 7 to 15.

[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/growth|growth]]: Doubling an order never decreases its count. The dyadic counts increase
strictly from order two and satisfy an explicit cubic lower bound.

[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/large_exponents|large_exponents]]: A restricted cumulative comparison from 35740 and three implications
using two facts about nonabelian finite simple groups.

[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/restricted_orders|restricted_orders]]: Pointwise bounds at restricted orders, including orders with at most
five prime factors and groups with an odd normal subgroup of small index.

[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/written_proof|written_proof]]: The computer-assisted proof claims the weak inequality for every
exponent and strictness below the endpoint from exponent two. The
general Lean reduction assumes four inputs.

***

Plasma AI, [*Group counts below powers of two*](https://github.com/plasma-ai/erdos-1160/blob/9227238a3b0f33dab835ff61abf13090d9863b58/paper/group_counts_below_powers_of_two.pdf). The
[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence/_index|held source]] is the tree of
[plasma-ai/erdos-1160](https://github.com/plasma-ai/erdos-1160), public since 17 December 2026,
at commit `9227238a3b0f33dab835ff61abf13090d9863b58`.
It contains the paper and its TeX source, the proof notes, the programs
and tables, and the Lean development. The formalization is Plasma AI's.
The copy of `formalization.yaml` read on 2026-12-20 names a member of
Plasma AI's staff as author and responsible maintainer. It gives the
review status as `self-assessed`. Plasma AI credits GPT-6.2 Sol, Qwen4
Max and Claude Opus 5.5 for the written proof, and GPT-6.2 Sol and
Claude Opus 5.5 for the Lean formalization and preparation of the
paper. `formalization.yaml` also credits Claude Fable 5.2 with
restructuring four proofs and with running the build and kernel checks.

## Results and scope

Let $g(n)$ count isomorphism classes of finite groups of order $n$.
In its [[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/written_proof|written proof]],
Plasma AI claims $g(n)\le g(2^m)$ for $1\le n\le2^m$, with strict
inequality for $m\ge2$ below the endpoint. It uses the classification
of finite simple groups and presentation estimates from version 3 of
Li and Qiao's unrefereed preprint, which they describe as a work in
progress.

The 41 targets fall into four groups. The
[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/growth|growth bounds]] compare orders along a fixed odd part
and give a lower bound at powers of two. The
[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/finite_comparisons|finite comparisons]] reach exponent 15.
The [[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/restricted_orders|restricted comparisons]] treat families
of orders or groups. The [[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/large_exponents|large-exponent results]]
include a strict cumulative bound over a restricted family from exponent
35740. Three targets assume two simple-group facts. The separate
four-input implication in `Solution.lean` is outside this list.

## Who proved what

The following credits come from Section 1 of the paper, the README
and `formalization.yaml`.

- **Small exponents.** [Patrick White](https://www.erdosproblemaday.com/day/1160-group-count-m11) checked the cumulative
  comparison at $m=11$. [Leandre Jack](https://www.erdosproblems.com/forum/thread/1160#post-8713) checked the pointwise
  inequality through $m=11$ and the weak cumulative inequality for
  $7\le m\le11$. [Joost Orchidee Winter](https://github.com/joostw/erdos-1160-small-m/tree/cc308ed8d1f5cdf6bb1cf7dadd1a8687ce1ad9a7) treated the pointwise
  inequality through $m=13$. On [Left to Solve](https://lefttosolve.com/api/desk/board?problem=Erdos1160.erdos_1160&since=0), `dannyward630`
  posted proof notes for each exponent from 12 through 24. Plasma AI
  has not independently checked those notes.
- **Sufficiently large exponents.** [Su and Xia](https://arxiv.org/html/2610.11092v1) and, independently,
  [Li and Qiao](https://arxiv.org/html/2610.14509v3) proved the strict cumulative inequality
  $\sum_{1\le n<2^m}g(n)<g(2^m)$ for all sufficiently large $m$ without
  an explicit threshold. [Tetrick and Flock](https://github.com/manintheandes/erdos-1160-sum/tree/14f67e5137c1195e29519fb540ad6125e7b765ea) and, separately,
  [`siddsrini`](https://github.com/siddsrini/erdos-1160-sum-lean/tree/f333f523d493cc61393019abc6c068bf61324d08) formalized the eventual weak cumulative inequality
  in Lean.
- **All exponents.** [Guillabert and Camelo](https://github.com/max-otc/crx-erdos-1160/blob/55adde401cba48c5834bb3d6121f05151de1561f/paper/erdos-1160.pdf) and [Heugh](https://doi.org/10.5281/zenodo.24912759)
  give separate computer-assisted arguments for the pointwise inequality
  at every exponent.
  [Meng](https://github.com/sezryo/open-math-agents/blob/80a2aba1d7f5941071e5945885733ecc55c67743/paper/Meng-Dyadic-Groups.pdf) argues for the strict cumulative inequality from $m=7$
  and uses the small cases to deduce the pointwise comparison for all
  exponents. Plasma AI accepted Heugh's written proof in version 5
  for the weak pointwise inequality. The other two manuscripts have
  not been independently verified here in full. Plasma AI states
  that its written proof is independent of all three.
- **Lean sources.** `Challenge.lean` copies the definition of $g$ from
  [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1160.lean). The prescribed Sylow modules adapt
  [Dolcruz's theorem](https://github.com/lefttosolve2/open-math-agents/blob/bdd399ae9a0f63504cc1d82c6154ea4a1460efb3/proofs/Erdos1160.erdos_1160.variants.sum.R3.H1.R1.H3.R3.H1.lean), with chief-series counting by `nathanrblum-lab`
  and a representation bound from `wispiANt`.

## Method and formal evidence

Cancellation makes direct product with the cyclic group of order two
injective on isomorphism classes. This reduces the search at each odd
part to its largest order in the interval. The paper compares a lower
bound from Higman's construction with upper counts from extensions,
Sylow actions and presentations. At odd part 15 for exponents 29 to 32
the nonsolvable contribution uses tables derived from Li and Qiao's
estimates, separately from the ordinary rank table for the solvable
count. The proof sums over families of odd parts from exponent 331.

The formalization pins Lean and Mathlib v4.35.0. It uses Yawara Ishida's
OddOrder modules, an adaptation of Ian Klatzco and Rado Kirov's Burnside
proof, prescribed Sylow results adapted from Left to Solve, and data
from Smallgroups for groups of order 32. The held source's README and
`formalization.yaml` identify the upstream revisions and the contributors.
The permitted axioms are `propext`, `Classical.choice` and `Quot.sound`.

**Read status.** Claims checked. The statements, definitions, dependency
pins and the scope of the paper and the Lean reduction were compared.
The graded
[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence/verify/statement_fidelity/_index|statement review]]
finds the formal coverage partial. The
[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence/verify/_index|verification record]]
distinguishes Plasma AI's reported checks of all 41 targets, by Lean's
kernel and by con-ron, from an independent replay. No independent
replay receipt is filed.

## Bears on

- [[../wiki/problems/group_theory/E1160/_index|Problem 1160]]: the written proof claims the
  full comparison. The Lean statements cover specified cases and
  conditional implications.
