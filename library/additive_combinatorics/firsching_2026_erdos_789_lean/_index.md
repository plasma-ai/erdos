---
name: additive_combinatorics/firsching_2026_erdos_789_lean
title: Korsky's lower bound for Erdős Problem 789 in Lean
desc: |
  Moritz Firsching proves Korsky's lower bound for Problem 789 in Lean.
  Equal sums of nonempty subsets must have equally many terms.
license: Apache-2.0
created: 2026-12-22T04:52:10Z
updated: 2026-12-22T05:33:55Z
---

# Korsky's lower bound for Erdős Problem 789 in Lean

[[additive_combinatorics/_index|..]]

[[additive_combinatorics/firsching_2026_erdos_789_lean/erdos_789|erdos_789]]: For all sufficiently large $n$, each set of $n$ integers has an admissible
subset of size at least a positive constant times $\sqrt{n\log\log n/\log n}$.

[[additive_combinatorics/firsching_2026_erdos_789_lean/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 789.

***

**Source.** Moritz Firsching,
[Erdős Problem 789](https://github.com/mo271/formal-conjectures/blob/57a0dc60e2cc245b69870647d122fb851f72d8e4/FormalConjectures/ErdosProblems/789.lean),
29 September 2026. The verified revision of
[mo271/formal-conjectures](https://github.com/mo271/formal-conjectures/tree/57a0dc60e2cc245b69870647d122fb851f72d8e4)
is `57a0dc60e2cc245b69870647d122fb851f72d8e4`.

**Credit.** Firsching formalizes Samuel Korsky's argument in
_A near-square-root bound for an additive problem of Erdős and Straus_.
Google DeepMind's Formal Conjectures supplies the problem and definitions.
Plasma AI adapted the definitions and lower bound for the
[comparison statement](evidence/assets/comparator/Challenge.lean).

**Files and license.** The
[archive](evidence/assets/erdos_789_formalization.tar.gz) preserves 239
of the revision's 1,748 files. It contains the Problem 789 module,
`FormalConjecturesForMathlib` and `FormalConjecturesUtil` with their
root modules, the Lean 4.33.1 toolchain file, Lake configuration and
manifest, `AUTHORS` and `LICENSE`. Other problems, scripts, site files
and documentation are omitted. Lake fetches dependencies separately.
The [Apache-2.0 license](evidence/assets/comparator/LICENSE) and source
headers, read 22 December 2026, credit the Formal Conjectures Authors.
The archive retains the Tau Ceti and Mathlib notices.

**Digest.** The
[[additive_combinatorics/firsching_2026_erdos_789_lean/erdos_789|lower bound]]
guarantees an admissible subset of size
$\gg\sqrt{n\log\log n/\log n}$ in every set of $n$ integers for all
large $n$. In such a subset, any two nonempty subsets with equal sums
have equal cardinality. They may overlap. Firsching works with signed
relations after removing zero, maps many elements to bounded integers
and counts prime valuations. The proof uses Chebyshev's estimates on
intervals $(y,16y]$ in place of Mertens' theorem.

**Read status.** Proof verified for
`Erdos789.erdos_789.variants.sqrt_loglog_div_log_isBigO` by
[[additive_combinatorics/firsching_2026_erdos_789_lean/evidence/verify/replay_receipt|kernel replay]]
and
[[additive_combinatorics/firsching_2026_erdos_789_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
on 22 December 2026. The
[[additive_combinatorics/firsching_2026_erdos_789_lean/evidence/_index|evidence]]
includes the [replay script](evidence/util/replay.sh) and reproduction
instructions. The selected proof uses none of the file's placeholders.
The checks cover only this Lean lower bound. They leave Korsky's
written proof and Straus's upper bound outside the review.

**Bears on.** The lower bound gives a partial answer to
[[../wiki/problems/additive_combinatorics/E0789/_index|Problem 789]].
The order of growth remains undetermined by these estimates.
