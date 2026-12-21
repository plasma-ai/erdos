---
name: diophantine_problems/veljjanoski_2026_erdos_935_powerful_parts_products_consecutive_integers
title: "Veljjanoski (2026): Powerful parts of products of consecutive integers"
desc: |
  Daniel Veljjanoski claims a Lean proof of the infinite limsup in Problem
  935 by cubing solutions of a Pell equation.
license: Apache-2.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

# Veljjanoski (2026): Powerful parts of products of consecutive integers

[[diophantine_problems/_index|..]]

[[diophantine_problems/veljjanoski_2026_erdos_935_powerful_parts_products_consecutive_integers/erdos_935_parts_ii|erdos_935_parts_ii]]: Veljjanoski states that for every fixed $\ell\ge2$ the powerful part of
$n(n+1)\cdots(n+\ell)$ exceeds every multiple of $n^2$ infinitely often.

***

Daniel Veljjanoski, *Erdős Problem 935: powerful parts of products of
consecutive integers*. The
[standalone development](https://github.com/veljjanoski/erdos935-palomar/tree/80decbdd1cca367db2185caf5e62acefc28a71d6)
on Lean 4.35.0-rc4 is the version
[Palomar registered](https://palomar-registry.org/entry?id=PALOMAR-2026-11-01-000027&version=1)
on 1 November 2026. The entry identifies
[FcProofs/Erdos935.lean](https://github.com/veljjanoski/formal-conjectures-proofs/blob/03e17cd05ef4d72abf00c889294efcfe9feb0d5f/FcProofs/Erdos935.lean)
as the author's earlier version on Lean 4.33.1.

**Digest.** To make the powerful part of a block large relative to $n^2$,
Veljjanoski puts the $x$ of $x^2-8y^2=1$ in the middle of the first three
factors. Their outside factors multiply to $8y^2$, and cubing the Pell unit
repeatedly forces a large power of $3$ into $x$. The
[[diophantine_problems/veljjanoski_2026_erdos_935_powerful_parts_products_consecutive_integers/erdos_935_parts_ii|limsup theorem]]
uses just those three factors for every block length at least three.

**License.** The earlier file's header gives MIT. Palomar records Apache-2.0
as both declared and detected in `LICENSE` for the standalone version. Both
records were read on 2026-12-20. No file of this source is held.

**Read status.** Claims checked. The statements and the Pell argument were
read in the Lean files on 2026-12-20. The proofs were not built or replayed.

**Bears on.** The second question of
[[../wiki/problems/diophantine_problems/E0935/_index|Problem 935]].
