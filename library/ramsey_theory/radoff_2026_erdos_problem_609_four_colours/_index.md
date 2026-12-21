---
name: ramsey_theory/radoff_2026_erdos_problem_609_four_colours
title: "Erdős Problem #609 for four colours"
desc: |
  Jon Radoff gives a Lean development for the value $f(4)=7$, crediting
  ipezygj with the earlier claim and Day and Johnson with the construction.
license: MIT
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# Erdős Problem #609 for four colours

[[ramsey_theory/_index|..]]

[[ramsey_theory/radoff_2026_erdos_problem_609_four_colours/f_four_eq_seven|f_four_eq_seven]]: Radoff claims that seven is the least length up to which every four-coloring
of the edges of the complete graph on 17 vertices has a monochromatic odd
cycle.

***

Jon Radoff, *Erdős Problem #609 for four colours: f(4) = 7 in Lean*,
[Zenodo v1.0.0](https://doi.org/10.5281/zenodo.24702001),
1 December 2026. The
[accompanying note](https://github.com/metavert-io/erdos-609-f4/blob/v1.0.0/note/erdos609-f4.md)
is dated 30 November 2026.

**Terms.** Zenodo gives MIT for the archive. Its `LICENSE-note.md` specifies
MIT for the Lean sources and scripts, Apache 2.0 for the three definitions
from Formal Conjectures and CC BY 4.0 for the note (read 2026-12-20).
No file is held.

**Digest.** The author credits ipezygj with the claim, several structural
arguments and an earlier computation, and Day and Johnson with the lower
bound. Radoff gives a different reduction of the upper bound to finite
coloring problems and reports checking certificates for those problems
within Lean. The resulting
[[ramsey_theory/radoff_2026_erdos_problem_609_four_colours/f_four_eq_seven|value for four colors]]
is a special case of
[[../wiki/problems/ramsey_theory/E0609/_index|Problem 609]].

**Read status.** Claims checked. The definitions, conclusion, summary of the
note and README proof outline were read. No computation was repeated.
