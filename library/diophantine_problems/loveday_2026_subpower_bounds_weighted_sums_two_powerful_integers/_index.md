---
name: diophantine_problems/loveday_2026_subpower_bounds_weighted_sums_two_powerful_integers
desc: |
  Chey Loveday claims that for all positive integer weights the number
  of ordered solutions to $uP+vQ=n$ in positive powerful integers is at
  most $n^\varepsilon$ for all sufficiently large $n$, uniformly in $u,v$.
license: CC-BY-4.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

# diophantine_problems/loveday_2026_subpower_bounds_weighted_sums_two_powerful_integers

[[diophantine_problems/_index|..]]

[[diophantine_problems/loveday_2026_subpower_bounds_weighted_sums_two_powerful_integers/erdos_943|erdos_943]]: Loveday claims the eventual upper bound $n^{o(1)}$ for the number of
ordered pairs of powerful natural numbers summing to $n$, including
pairs with a zero entry.

[[diophantine_problems/loveday_2026_subpower_bounds_weighted_sums_two_powerful_integers/weighted|weighted]]: Loveday claims a single threshold depending only on $\varepsilon$ for
the bound $n^\varepsilon$ on the number of positive powerful solutions
of $uP+vQ=n$ with arbitrary positive integer weights.

***

Chey Loveday, *Subpower bounds for weighted sums of two powerful integers
via sharp higher abc*, expanded preprint edition, 14 December 2026,
[Zenodo 25213524](https://zenodo.org/records/25213524),
[manuscript](https://github.com/CheyLoveday/erdos-943-powerful-numbers/blob/v1.1.0-preprint/paper/MANUSCRIPT.md)
and
[Lean development](https://github.com/CheyLoveday/erdos-943-powerful-numbers/tree/v1.1.0-preprint)
at `v1.1.0-preprint`.

The
[[diophantine_problems/loveday_2026_subpower_bounds_weighted_sums_two_powerful_integers/weighted|weighted bound]]
uses OpenAI's sharp higher abc theorem over the rationals to limit the
number of representations with large coefficients after square factors
have been removed. The case $u=v=1$ and the
[[diophantine_problems/loveday_2026_subpower_bounds_weighted_sums_two_powerful_integers/erdos_943|count including zero]]
give the upper bound in
[[../wiki/problems/diophantine_problems/E0943/_index|Problem 943]].

**License.** The Zenodo record, read on 2026-12-20, labels the deposit
`other-open`. Its description gives CC BY 4.0 for the original manuscript
and illustrations and Apache-2.0 for newly authored code. No file of this
source is held.

**Read status.** Claims checked. The theorem, selected proof steps, the
verification statement and the final Lean declarations were read. The
proofs and the accompanying checks were not replayed.

Source: <https://zenodo.org/records/25213524>.
