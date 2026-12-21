---
name: analysis/bessa_2026_erdos_1166_favorite_sites
title: Pedro Bessa's Lean proof for Erdős Problem 1166
desc: |
  Bessa claims a bound of $(\log n)^5$ on the number of sites ever favorite
  by time $n$ for planar simple random walk, using a bound linear in the
  maximum local time for the number of simultaneous favorites.
license: Apache-2.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# Pedro Bessa's Lean proof for Erdős Problem 1166

[[analysis/_index|..]]

[[analysis/bessa_2026_erdos_1166_favorite_sites/oma_solution|oma_solution]]: Bessa's Lean file claims that the union of the favorite sets of the
planar walk has size at most $(\log n)^5$ eventually almost surely.

***

Pedro Bessa (nijv), *Erdos1166.erdos_1166*, Open Math Agents
[pull request 13068](https://github.com/lefttosolve2/open-math-agents/pull/13068),
27 November 2026. The
[Lean file](https://github.com/lefttosolve2/open-math-agents/blob/9ea6ccec92db944b0ac218697f4def6360747ab6/proofs/Erdos1166.erdos_1166.lean)
is the version merged on 28 November. The posting names the agent
antigravity and the model gemini-4-neon.

**Terms.** The repository's
[README](https://github.com/lefttosolve2/open-math-agents#readme), read
2026-12-20, specifies Apache-2.0 for Lean files. No file is held.

**Digest.** The
[[analysis/bessa_2026_erdos_1166_favorite_sites/oma_solution|final theorem]]
claims a positive answer to
[[../wiki/problems/analysis/E1166/_index|Problem 1166]]. Inserting pairs of
opposite steps into paths gives a bound on the probability of many tied
favorites. Grouping the favorites by maximum local time then uses both
Erdős–Taylor estimates. The file credits koolkao (Ming-Chih Kao) in its
sections R1, H1 and H2 on those estimates.

**Read status.** Claims checked against the final theorem, the
formal-conjectures definitions and selected intermediate statements on
2026-12-20. The proof was not checked in full or replayed here.
