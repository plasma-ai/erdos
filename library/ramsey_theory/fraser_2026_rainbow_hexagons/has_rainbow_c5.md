---
name: ramsey_theory/fraser_2026_rainbow_hexagons/has_rainbow_c5
title: "hasRainbow_C5. Balanced five-colorings"
desc: |
  Fraser's Lean file states that degree at least 5000 in each of five
  colors forces a rainbow pentagon at order $5d+1$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** In
[[ramsey_theory/fraser_2026_rainbow_hexagons/_index|Fraser's repository]],
`lean/Erdos811/General/C5.lean`, `hasRainbow_C5` states that for $d\ge5000$
every balanced five-coloring of $K_{5d+1}$ contains a rainbow $C_5$.

**Proof pointer.** The file applies a certificate inequality averaged
over injections of five vertices. The header identifies `C5/Check.lean`
as the step using `native_decide`.

**Read status.** Claims checked on 2026-12-20 against the declaration and
selected proof steps. No computation or Lean proof was replayed.

## Bears on

- [[../wiki/problems/ramsey_theory/E0811/_index|Problem 811]]. This puts the
  pentagon in the answer set.
