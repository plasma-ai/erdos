---
name: integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/erdos774_uniform
title: Uniform coloring by dissociated sets
desc: |
  For every positive extraction fraction one finite number of colors
  suffices for all eligible sets of natural numbers, finite or infinite.
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T03:53:47Z
---

***

**Statement.** In the
[[integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/_index|JenW1N solution]],
`Erdos774.erdos774_uniform`, lines 5424–5425, states that for every real
$c>0$ there is $k\in\mathbb N$ with the following property. Suppose every
finite $B\subseteq A\subseteq\mathbb N$ contains a set $D$ of size at
least $c|B|$ whose finite subsets all have distinct sums. There is a map
$\mathbb N\to\{0,\ldots,k-1\}$ whose fibers restricted to $A$ each have
distinct finite subset sums. Taking the family of fibers gives the finite
union for infinite $A$ in
[[../wiki/problems/integer_sequences/E0774/_index|Problem 774]].

**Proof pointer.** In `Main.lean`, `uniform_of_finite_estimates` (line 1852)
uses compactness to turn failure into finite obstructions for every
number of colors. For a fixed integer $H\ge1$, `Extraction.extract_weighted`
gives a proportion $0<p\le1$ depending only on $c$ and $H$. Under any
nonnegative weighting one can retain at least $p$ of the total weight
on a subset admitting no nontrivial integer relation with coefficients
of absolute value at most $H$.

The product argument in `amplify` raises this proportion to
$1-(1-p)^m$ while preserving the existence of finite families that
defeat any prescribed number of colors. For the $H$ and $\epsilon>0$
of `finite_colouring_estimate`, choose $m$ so that $(1-p)^m<\epsilon$.
The estimate then gives two colors with no nontrivial relation in
either class having coefficients in $\{-1,0,1\}$. This contradicts the
obstruction for two colors.

**Target.** The Conjectures.io task selects `Bounty.target` (line 5434
of `Main.lean` before wrapping). Its affirmative answer requires a finite
family of dissociated sets with union exactly $A$ for each eligible
infinite $A$. The family of restricted fibers supplies it. The common
bound on the number of colors comes from the separate declaration
`Bounty.Erdos774.erdos774_uniform`.

**Read status.** Proof verified for both declarations. On 2026-12-22
Plasma AI rebuilt the submission on Lean `v4.35.0-rc2`. Comparator accepted
both statements against the
[independent challenge](evidence/assets/comparator/Challenge.lean) and the
[[integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/evidence/verify/replay_receipt|kernel replays]]
checked both full dependency closures. The
[[integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/evidence/verify/statement_fidelity/grade|graded statement review]]
of that day covers the Statement above and the target, including the
dependence of the number of colors on the extraction fraction alone.

## Bears on

- [[../wiki/problems/integer_sequences/E0774/_index|Problem 774]] asks for
  the finite union. The uniform theorem gives a partition even for finite
  sets and leaves the dependence of $k$ on $c$ implicit.
