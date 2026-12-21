---
name: analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons
desc: |
  Sven Hardy Benson's Lean development addresses paths of rapid growth
  for transcendental entire functions and the failure of fixed comparisons
  with the maximum modulus. It also relates families of comparisons to
  the dominating number.
license: Apache-2.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons

[[analysis/_index|..]]

[[analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/parts_i|parts_i]]: States that a transcendental entire function outgrows every power of the
radius on one path to infinity.

[[analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/parts_iii|parts_iii]]: States that one transcendental entire function defeats every positive
power of its maximum modulus as a comparison along paths to infinity.

[[analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/variants_cardinal_threshold|variants_cardinal_threshold]]: Claims that the minimum size of a fixed family of divergent comparisons
that works for every transcendental entire function equals the dominating
number.

[[analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/variants_fixed_comparison|variants_fixed_comparison]]: States that no single divergent function of the maximum modulus can be
outgrown on some escaping path for every transcendental entire function.

[[analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/variants_hayman|variants_hayman]]: States that a transcendental entire function can have infinite order
globally and finite order along every escaping path on which its
modulus tends to infinity.

***

Sven Hardy Benson, *Erdős 514: paths of entire functions and universal
growth comparisons*,
[PALOMAR-2026-12-08-000043 v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-08-000043&version=1),
registered 8 December 2026.
[Lean source](https://github.com/Svyable/formal-conjectures/tree/55cbc7cb26a75048238ae11ff586861eb81ea085),
`UpstreamChallenge.lean` and `UpstreamSolution.lean`.
The
[formal-conjectures file](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/514.lean)
describes Benson's formalization as AI-assisted.

**License.** The
[registry record](https://data.palomar-registry.org/entries/PALOMAR-2026-12-08-000043-v1.json),
read 2026-12-20, reports Apache-2.0. No file of this source is held.

**Digest.** For [[../wiki/problems/analysis/E0514/_index|Problem 514]],
the development builds on
[[ramsey_theory/he_2026_erdos_lean/erdos_514|HongJin HE's proof]]
for
[[analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/parts_i|the first question]].
It states a
[[analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/variants_hayman|growth property of Hayman type]]
and negative answers for
[[analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/parts_iii|powers of the maximum modulus]]
and for
[[analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/variants_fixed_comparison|a fixed divergent comparison]].
The latter adapts Oriike's revised note. The
[[analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/variants_cardinal_threshold|cardinality result]]
extends the third question. The registration makes no claim of historical
priority and excludes the length question.

**Outside check.** Palomar reports verification by `con-ron` and `nanoda`
at 06:00:30 UTC on 8 December 2026 and a neutral automated review at
06:42:15 UTC.

**Read status.** Claims checked against the definitions, the five challenge
statements and their final proofs in the two named files. The underlying
modules were not checked and the development was not rebuilt here.
