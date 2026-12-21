---
name: analysis/benson_2026_erdos_514_total_disk_length_superpolynomial_escape_path
desc: |
  Benson's Lean statement gives a path on which a transcendental entire
  function outgrows every power of the radius and whose total length in
  the open disk is little-o of every positive power of the maximum modulus.
license: Apache-2.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# analysis/benson_2026_erdos_514_total_disk_length_superpolynomial_escape_path

[[analysis/_index|..]]

[[analysis/benson_2026_erdos_514_total_disk_length_superpolynomial_escape_path/length_variant|length_variant]]: States that the length of one escaping path inside the open disk,
including all returns, is $o(M_f(r)^\varepsilon)$ for every
$\varepsilon>0$, with superpolynomial growth along that path.

***

Sven Hardy Benson, *Erdős 514(ii): total disk length of a superpolynomial
escape path*,
[PALOMAR-2026-12-11-000027 v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-11-000027&version=1),
registered 11 December 2026.
[Lean source](https://github.com/Svyable/erdos-514-ii-palomar/tree/5c84f9816c5d5ad76bf3079a07ee6b8addbed16e),
`Challenge.lean`.

**License.** The
[registry record](https://data.palomar-registry.org/entries/PALOMAR-2026-12-11-000027-v1.json),
read 2026-12-20, reports Apache-2.0. No file of this source is held.

**Digest.** The
[[analysis/benson_2026_erdos_514_total_disk_length_superpolynomial_escape_path/length_variant|length theorem]]
counts every visit to the disk on the same path that serves for all
powers in [[../wiki/problems/analysis/E0514/_index|Problem 514]].
The entry credits Lewis, Rossi and Weitsman for the argument and lists
Chojecki's note as background. It names Tau Ceti, a port of OpenAI's
Riemann mapping proof and
[[ramsey_theory/he_2026_erdos_lean/erdos_514|HE's path development]]
among the inputs.

**Outside check.** Palomar reports verification with `con-ron` and
`nanoda` at 12:34:34 UTC and a neutral automated review at 15:01:11 UTC
on 10 December 2026.

**Read status.** Claims checked in `Challenge.lean` and the registry
record. The solution and its dependencies were not checked or built here.
