---
name: additive_bases/holland_2026_fixed_power_saving_sidon_subsets_squares
desc: |
  Holland claims a fixed power saving in the size of a Sidon subset of the
  first N squares, even when only sums of distinct elements are counted.
license: Apache-2.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# additive_bases/holland_2026_fixed_power_saving_sidon_subsets_squares

[[additive_bases/_index|..]]

[[additive_bases/holland_2026_fixed_power_saving_sidon_subsets_squares/four_distinct_roots|four_distinct_roots]]: Holland claims two equal sums of squares on four distinct roots in any
set of at least $N^{1-10^{-120}}$ roots in $[1,N]$ for all large $N$.

[[additive_bases/holland_2026_fixed_power_saving_sidon_subsets_squares/theorem|theorem]]: Holland claims that for all large N a Sidon subset of the first N squares
has fewer than $N^{1-10^{-120}}$ elements.

***

Tyler Holland, *A fixed power saving for Sidon subsets of the squares*,
[manuscript](https://github.com/GitDrippin/Erdos773/blob/37b898e0a3dbe7a980238dcd5eaa862a5f6989eb/Manuscript.md)
and
[Lean development](https://github.com/GitDrippin/Erdos773/tree/37b898e0a3dbe7a980238dcd5eaa862a5f6989eb),
12 December 2026, version registered as PALOMAR-2026-12-15-000029 v1.
The README credits OpenAI Codex and other AI systems with proof development.

**Results.** The
[[additive_bases/holland_2026_fixed_power_saving_sidon_subsets_squares/theorem|theorem in Section 1]]
claims a negative answer to the second question of
[[../wiki/problems/additive_bases/E0773/_index|Problem 773]]. The proof uses a
[[additive_bases/holland_2026_fixed_power_saving_sidon_subsets_squares/four_distinct_roots|stronger assertion]]
about two Gaussian integers of equal norm whose four coordinates are
distinct and all belong to a prescribed set of positive roots.

**License.** The repository's LICENSE gives Apache 2.0, read 2026-12-20.
No file of this source is held.

**Read status.** Claims checked in Section 1 and in the Lean statements
on 2026-12-20. The proof was read in outline only.
