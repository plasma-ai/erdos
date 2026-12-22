---
name: polynomials/gao_2026_disk_covers_polynomial_lemniscates
desc: |
  Leo Gao proves that the closed unit lemniscate of a monic polynomial
  of degree $n\ge1$ has a cover by at most $n$ closed disks of total
  radius at most $2$. The constant is sharp even for summable covers.
license: Apache-2.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-22T02:47:05Z
---

# polynomials/gao_2026_disk_covers_polynomial_lemniscates

[[polynomials/_index|..]]

[[polynomials/gao_2026_disk_covers_polynomial_lemniscates/erdos_509_finite|erdos_509_finite]]: A monic polynomial of degree $n\ge1$ has its closed unit lemniscate
covered by at most $n$ closed disks with positive radii summing to
at most $2$.

[[polynomials/gao_2026_disk_covers_polynomial_lemniscates/erdos_509_sharp|erdos_509_sharp]]: Every bound below $2$ fails for some monic polynomial, even for
covers by closed disks with positive summable radii.

[[polynomials/gao_2026_disk_covers_polynomial_lemniscates/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 509.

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
The port's README identifies the
[revision it adapts](https://github.com/Leo66Gao/solved-conjectures/tree/e52c9e7448338f04f1aaee11718ae06c9d41f407/45-erdos-509-rotational-lemniscates).
Neither version claims to formalize a general inequality for arbitrary
compact sets.

**License.** The port's `LICENSE` and `NOTICE` read on 2026-12-20 give
Apache 2.0 and credit the Formal Conjectures statement. The
[archive](evidence/assets/erdos_509_formalization.tar.gz) holds the
complete registered tree with its notices. The
[replay script](evidence/util/replay.sh) fetches the dependencies and
checks the port offline. No general license was found for the original
repository or the manuscript. Neither is held here.

**Read status.** Claims checked in the original Lean source. The
manuscript's opening theorem and selected proof steps were read. The
[[polynomials/gao_2026_disk_covers_polynomial_lemniscates/evidence/verify/replay_receipt|kernel replay]]
and
[[polynomials/gao_2026_disk_covers_polynomial_lemniscates/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 establish the closed-disk cover, the bound on the
number of disks and uniform sharpness in the registered port.

**Bears on.** [[../wiki/problems/polynomials/E0509/_index|Problem 509]],
including the disconnected case.
