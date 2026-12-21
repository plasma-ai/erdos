---
name: divisors/kahlio_2026_erdos_problem_886/target
title: Target of kahlio's submission
desc: |
  The displayed Lean target gives an eventual bound depending only on
  $\epsilon$ for the count with coefficient one.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.** [[divisors/kahlio_2026_erdos_problem_886/_index|Conjectures.io]],
the theorem statement and verification report for kahlio's submission.

**Statement.** The target has the form `True ↔ P`. Here $P$ says that
for every $\epsilon>0$ there exists $K$ such that for all sufficiently
large natural numbers $n$, the cardinality of
`Erdos886.Erdos886Divisors n ε 1` is at most $K$. In the formal-conjectures
notation, also used in
[[divisors/guillabert_2026_crx_erdos_886/erdos_886|Guillabert's statement]],
this counts divisors $d$ of $n$ satisfying
$\sqrt n<d<\sqrt n+n^{1/2-\epsilon}$.

**Proof pointer.** The record gives the outcome of the site's Lean
checks. The argument and its inputs could not be read.

**Read status.** Claims checked against the target as displayed on
2026-12-20. Its auxiliary definition was not unfolded on the record
page. No proof was read or replayed.

**Bears on.** The displayed count and quantifiers match the affirmative
form of [[../wiki/problems/divisors/E0886/_index|Problem 886]].
