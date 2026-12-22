---
name: polynomials/cook_2026_erdos_1041_lean
title: Cook's Lean formalization of ani's example for Problem 1041
desc: |
  Will Cook's Lean proof for ani's degree-seven example rules out
  short paths by both total variation and the Hausdorff measure of
  the image.
license: Apache-2.0
created: 2026-12-22T05:42:33Z
updated: 2026-12-22T06:06:37Z
---

# Cook's Lean formalization of ani's example for Problem 1041

[[polynomials/_index|..]]

[[polynomials/cook_2026_erdos_1041_lean/erdos_1041|erdos_1041]]: For ani's polynomial at $s=10^{-6}$, every path between two distinct
zeros inside the strict lemniscate has length greater than $2$,
both in total variation and in Hausdorff measure of its image.

[[polynomials/cook_2026_erdos_1041_lean/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 1041.

***

Will Cook, [Plectis](https://github.com/wcook04/plectis-erdos/tree/0ee31b3a99ef93d2b679a427b474b23710597bad),
22 September 2026, Lean 4.29.1. The
[[polynomials/cook_2026_erdos_1041_lean/erdos_1041|three statements]]
concern the member $s=10^{-6}$ of
[[../wiki/problems/polynomials/E1041/claims/2026_09_07_ani|ani's family]].
In the [7 September announcement](https://www.erdosproblems.com/forum/thread/1041#post-8861)
ani credits GPT 6 with assistance. In his
[14 September post](https://www.erdosproblems.com/forum/thread/1041#post-9040)
William Cook credits ani with the mathematics and says AI tools wrote
most of the Lean under his direction.

**Two meanings of length.** The
[version linked on 14 September](https://github.com/wcook04/plectis-erdos/blob/969dddcedcdd87907821e2c3db66a7fa8072fde8/lean/ErdosProblems/Erdos1041/Counterexample/Assembly.lean)
uses total variation. Retracing part of a path can increase its
variation without enlarging its image. The 22 September revision
also treats one-dimensional Hausdorff measure of the image, the
convention in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/a01ad23474c14781e4f16f48f6e5a430895e10a0/FormalConjectures/ErdosProblems/1041.lean).
It states the stronger bound for every connected subset of the strict
lemniscate containing two distinct roots. The universal question counts
root occurrences with multiplicity. The seven roots in this example
are simple, so the two endpoints must differ.

**Argument.** Cook's construction uses a Cayley transform and seven
sign changes of a real polynomial to locate the roots on the circle
of radius $1-s^{16}$. Barrier curves in $\{|f|\ge1\}$ and the
intermediate value theorem restrict how the roots can be joined.
The length estimate requires entry into a small region near a
critical point. It does not require passage through the point itself.
For the Hausdorff bound the preimage of a slit separates the two
roots in the relevant component. The distance to the critical point
is $1$-Lipschitz. Its ranges on the two disjoint pieces give two
contributions to the lower bound.

**Held source.** The
[archive](evidence/assets/erdos_1041_formalization.tar.gz) holds
19 files at `0ee31b3a99ef93d2b679a427b474b23710597bad`.
It contains the 14 Lean files in
`lean/ErdosProblems/Erdos1041/Counterexample/`, the toolchain pin,
Lake file and manifest, `LICENSE` and `REUSE.toml`. It omits
manuscripts, figures, third-party originals, documentation, tests,
scripts, verification projects and unrelated Lean modules. No packages
are vendored. The selected imports exclude `Algebra.lean` and
`CatalogueAdapter.lean`.

**License.** The [license](https://github.com/wcook04/plectis-erdos/blob/0ee31b3a99ef93d2b679a427b474b23710597bad/LICENSE)
and [REUSE declarations](https://github.com/wcook04/plectis-erdos/blob/0ee31b3a99ef93d2b679a427b474b23710597bad/REUSE.toml)
cover Cook's code and project files under Apache-2.0, copyright 2026
Will Cook. The comparison adapts the Plectis statements and credits
the 2025 Formal Conjectures authors. Both Apache-2.0 license texts
were read on 22 December 2026. Of the nine manifest packages, Cli is
MIT and the other eight, including Mathlib, are Apache-2.0.

**Read status.** Proof verified for the three named declarations on
22 December 2026. The
[[polynomials/cook_2026_erdos_1041_lean/evidence/verify/replay_receipt|Linux replay receipt]]
records the offline build and a separate replay into an empty Lean
4.29.1 kernel for each target. The caller split each full proof
closure into dependency batches to avoid name collisions in the
temporary elaborator index. It kept inductive families together and
passed the checked kernel from one batch to the next. All three
replays passed. Each closure and a separate axiom print gave exactly
`propext`, `Classical.choice` and `Quot.sound`.

Comparator has no tag for 4.29.1. The pinned Comparator accepted the
solution using Lean 4.33.0-rc2, separately from the 4.29.1 kernel
replays. The standalone exporter used 4.29.1. The
[[polynomials/cook_2026_erdos_1041_lean/evidence/_index|reproduction instructions]]
identify the inputs, the comparison prepared by Plasma AI and the
limits of the packaged script.

The independent
[[polynomials/cook_2026_erdos_1041_lean/evidence/verify/statement_fidelity/report|statement review]]
compared the three targets in the Mathlib-only challenge with the
result page and
[[../wiki/problems/polynomials/E1041/_index|Problem 1041]],
including [[polynomials/erdos_1958_metric_properties_polynomials/problem_5|Problem 5 on p. 139]]
of Erdős, Herzog and Piranian. The
[[polynomials/cook_2026_erdos_1041_lean/evidence/verify/statement_fidelity/grade|grade]]
is **PASS** for all three statements. Together they give the full
negative answer under either length convention. The checks exclude
ani's linked manuscript, other values of $s$ and Cook's separate
[[../wiki/problems/polynomials/E1041/claims/2026_09_11_cook|affirmative cases]].
