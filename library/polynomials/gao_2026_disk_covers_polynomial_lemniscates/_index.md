---
name: polynomials/gao_2026_disk_covers_polynomial_lemniscates
desc: |
  Leo Gao claims that a monic polynomial of degree n at least one has its
  closed unit lemniscate covered by at most n disks of total radius at most
  two, with sharpness even for infinite covers with summable radii.
license: Apache-2.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# polynomials/gao_2026_disk_covers_polynomial_lemniscates

[[polynomials/_index|..]]

[[polynomials/gao_2026_disk_covers_polynomial_lemniscates/erdos_509_finite|erdos_509_finite]]: States that a monic polynomial of positive degree n has its closed unit
lemniscate covered by at most n closed disks with positive radii summing
to at most two.

[[polynomials/gao_2026_disk_covers_polynomial_lemniscates/erdos_509_sharp|erdos_509_sharp]]: States that every bound below two fails for some monic polynomial,
even for summable families of closed disks.

***

Leo Gao, *Disk covers of polynomial lemniscates*, 16 December 2026.
The
[Lean 4.33.1 development](https://github.com/Leo66Gao/solved-conjectures/tree/46901c328b59c6b9a35af777ed603137c5d5496d/45-erdos-509-rotational-lemniscates/lean)
and
[manuscript source](https://github.com/Leo66Gao/solved-conjectures/blob/e52c9e7448338f04f1aaee11718ae06c9d41f407/45-erdos-509-rotational-lemniscates/verified-route.tex)
state the finite cover and optimality. Gao credits OpenAI GPT-6.3 Astra
with developing the argument, formalizing it and checking it under his
direction (`SUBMISSION.md`).

The
[[polynomials/gao_2026_disk_covers_polynomial_lemniscates/erdos_509_finite|finite covering argument]]
uses a comparison of energies to split the set while controlling the sum
of the capacities of the pieces. Induction on the number of distinct roots
gives a bound on the number of disks. The manuscript credits Baernstein,
Laugesen and Pritsker for the projected comparison and cites C. Davis's
two-interval comparison as motivation. The separate
[[polynomials/gao_2026_disk_covers_polynomial_lemniscates/erdos_509_sharp|sharpness argument]]
uses lemniscates containing long real intervals.

The
[Lean 4.36.0 port](https://github.com/Leo66Gao/erdos509-palomar/tree/54ebacfd169df0bb6e1002b40183d8d706f95416)
is the edition registered in
[Palomar 000181 v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000181&version=1).
The port's README identifies the same proof. Neither version claims to
formalize a general inequality for arbitrary compact sets.

**License.** The port's `LICENSE` and `NOTICE` read on 2026-12-20 give
Apache 2.0 and credit the Formal Conjectures statement. No general license
was found for the original repository or the manuscript. No file of this
source is held.

**Read status.** Claims checked for the finite cover and sharpness in
the original Lean source, with the corresponding statements in the port.
The manuscript's opening theorem and selected proof steps were read.
The developments were not built or replayed here.

**Bears on.** [[../wiki/problems/polynomials/E0509/_index|Problem 509]],
including the disconnected case.
