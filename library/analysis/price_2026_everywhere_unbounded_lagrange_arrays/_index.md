---
name: analysis/price_2026_everywhere_unbounded_lagrange_arrays
title: Price's Lean file on everywhere-unbounded Lagrange arrays
desc: |
  The Lean file posted by Liam Price claims one array with unbounded
  Lebesgue functions at every point and a point of convergence of the
  interpolants for each continuous function.
license: unstated
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# Price's Lean file on everywhere-unbounded Lagrange arrays

[[analysis/_index|..]]

[[analysis/price_2026_everywhere_unbounded_lagrange_arrays/erdos_671|erdos_671]]: Price's file claims an array of interpolation points with Lebesgue
functions unbounded at each point, yet for each continuous function
all its interpolants converge to it at some point.

***

Liam Price, *Everywhere-Unbounded Lagrange Arrays (Erdős Problem 671)*,
Lean source linked in the
[forum post](https://www.erdosproblems.com/forum/thread/671#post-7142)
of 22 June 2026. The post credits GPT Pro for the argument and Codex for
the formalization. The version read is the
[copy of 12 August 2026](https://github.com/umaia1234/agentic-conjectures/blob/1e29723fee8bad1066f276c37ca022c4454937df/problems/erdos-671/upstream/Erdos671.public.lean)
in `umaia1234/agentic-conjectures`. That repository describes it as the
decoded source from Price's web-editor link.

**Terms.** The file has no license header. The
[upstream README](https://github.com/umaia1234/agentic-conjectures/tree/1e29723fee8bad1066f276c37ca022c4454937df/problems/erdos-671/upstream)
records no license for the original. The repository's own `LICENSE`
specifies Apache-2.0. Both were read on 2026-12-20. No file is held.

**Digest.** For [[../wiki/problems/analysis/E0671/_index|Problem 671]],
[[analysis/price_2026_everywhere_unbounded_lagrange_arrays/erdos_671|the theorem]]
claims a positive answer to both questions. It uses a fixed array and a
nested sequence of intervals chosen separately for each function.

**Read status.** Claims checked on 2026-12-20 against the copy's definitions
and final theorem. The original web-editor link and the repository's
repackaged module were not compared here. No proof was replayed.
