---
name: diophantine_problems/liu_2026_jsp_000778_lean
desc: |
  Peilin Liu's Lean development claims that each of $2^n\pm1$ and $n!\pm1$
  is powerful for only finitely many indices. It uses OpenAI's abc theorem
  in its finite-exception form.
license: Apache-2.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

# diophantine_problems/liu_2026_jsp_000778_lean

[[diophantine_problems/_index|..]]

[[diophantine_problems/liu_2026_jsp_000778_lean/erdos_936|erdos_936]]: Liu's four Lean statements give eventual failure of powerfulness for
both neighbors of powers of two and of factorials, with no abc premise.

***

Peilin Liu,
[jsp-000778-lean](https://github.com/peilinliu66-dev/jsp-000778-lean),
Lean 4.34.1, revision
`feea8bbb7c7da8c7e1cdfee121c4cd037cb5725f`, dated 12 December 2026 UTC.
Liu's [prize submission](https://github.com/TheJustinSunPrize/awards/pull/5762)
credits OpenAI Codex with assistance.

The [[diophantine_problems/liu_2026_jsp_000778_lean/erdos_936|four variants]]
of [[../wiki/problems/diophantine_problems/E0936/_index|Problem 936]]
use one bound on a number with a powerful neighbor. The file imports
OpenAI's unrefereed proof of abc. The
[[number_theory/liu_2026_number_theory_notes/erdos_936|cutoff in Liu's note]]
is outside the scope of these statements.

**License.** The header of `JSP778.lean`, read on 2026-12-20, gives the
Apache License 2.0. No file of this source is held.

**Read status.** Claims checked in `JSP778.lean`, including the definitions
and the four final statements. Nothing was built or replayed here.

Source: <https://github.com/peilinliu66-dev/jsp-000778-lean>.
