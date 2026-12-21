---
name: problems/ramsey_theory/E0811/claims/2026_12_08_fraser_iii
title: Fraser's five- and six-clique exclusions
desc: |
  Fraser states Lean exclusions of the five- and six-cliques by iterating
  colorings of orders 21 and 16.
authors:
- Samson Fraser
status: claimed
claim: disproved
scope: partial
published: 2026-12-08
submitted: null
links:
- url: https://github.com/samsonmaximus/c6-proof/tree/b5665b6102434d8deb57fce51865753026abad4d/lean/Erdos811/General
  kind: formalization
  date: 2026-12-08
created: 2026-12-20T02:39:15Z
updated: 2026-12-20T02:39:15Z
---

***

**Claim.** For $q=5,6$ Fraser claims that arbitrarily large admissible
complete graphs have balanced $\binom q2$-colorings with no rainbow $K_q$.
The initial colorings have orders 21 and 16 respectively.

**Covers.** These are two negative cases of
[[problems/ramsey_theory/E0811/_index|Problem 811]], both covered by earlier
claims for all cliques of order at least four.

**Depends on.** The Lean files for
[[../library/ramsey_theory/fraser_2026_rainbow_hexagons/not_in_answer_set_k5|five vertices]]
and
[[../library/ramsey_theory/fraser_2026_rainbow_hexagons/not_in_answer_set_k6|six vertices]]
lift the two colorings by lexicographic powers.

**Dating.** Both files appear in the first repository commit on
8 December 2026, the day the companion paper was deposited.

**Standing.** Claimed. The five-clique file uses kernel reduction and
the six-clique file uses `native_decide` for the finite exclusion.
Neither proof has been rebuilt or replayed here.
