---
name: analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps
title: "Conjectures.io: Jordan's Lean submission for Problem 517"
desc: |
  Jordan claims that an entire function with Fabry gaps assumes each value
  infinitely often, by descent on the exponential factor of a function
  with finitely many zeros.
license: reserved
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# Conjectures.io: Jordan's Lean submission for Problem 517

[[analysis/_index|..]]

[[analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/target|target]]: Jordan claims that an entire series with Fabry gaps takes every complex
value infinitely often, with no restriction on the order of the function.

***

Jordan, *Fabry gaps and finite fibres of entire functions*, Lean 4 submission
for [Erdős problem 517](https://conjectures.io/problems/erdos517-erdos-517).
Conjectures.io's
[record](https://conjectures.io/results/aadf8628-bd7f-4665-b75b-91f841128c5c)
reports verification on 7 December 2026, review on 15 December and
certification on 16 December. The record credits Jordan as solver.

**Terms.** No file of this source is held. The
[terms of service](https://conjectures.io/terms) of 13 August 2026, read
on 2026-10-14 and quoted in the
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/conjectures_io_2026_lean_solutions_erdos_problems|record of the site's terms]],
grant Conjectures.io permission to distribute submissions and leave
ownership with the submitter. The Lean file carries no further license.

**Digest.** The
[[analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/target|target theorem]]
claims a positive answer to
[[../wiki/problems/analysis/E0517/_index|Problem 517]]. Assuming that a
value has only finitely many preimages gives a factorization of the
translated function into a polynomial times an exponential. The argument
uses the sparseness of the Taylor series to descend through subseries
of the exponent.

**Read status.** Claims checked against the record and the Lean file on
2026-12-20. Selected proof steps were read without a rebuild or replay.
