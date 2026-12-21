---
name: analysis/hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale
title: "Erdős Problem #995: A Lean 4 disproof and sharp universal L² growth scale for lacunary dilates"
desc: |
  Sigurd Høystad claims a Lean disproof of the proposed double-logarithm
  bound, the universal $o(N\sqrt{\log N})$ bound and a lacunary example
  for every prescribed smaller scale.
license: Apache-2.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# Erdős Problem #995: A Lean 4 disproof and sharp universal L² growth scale for lacunary dilates

[[analysis/_index|..]]

[[analysis/hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale/erdos995_disproof|erdos995_disproof]]: Høystad claims the negation of the universal almost-everywhere
$o(N\sqrt{\log\log N})$ bound for centered square-integrable functions.

[[analysis/hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale/erdos995_erdos_lower_bound|erdos995_erdos_lower_bound]]: Høystad claims one centered example with infinite normalized limsup for
every positive loss in the double-logarithm exponent.

[[analysis/hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale/erdos995_general_lower|erdos995_general_lower]]: Høystad claims a lacunary counterexample for every real
$b(N)=o(\sqrt{\log N})$ at the scale $N\max(1,b(N))$.

[[analysis/hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale/erdos995_sharp_upper|erdos995_sharp_upper]]: Høystad claims the almost sure $o(N\sqrt{\log N})$ bound for all
sequences of positive integers and all real square-integrable functions.

***

Sigurd Høystad,
[Erdos995](https://github.com/saasom/Erdos995/tree/7754f40734a437cc0e9e5967461ae979c48ad9ef),
version 1.0.1 in `CITATION.cff`, 8 December 2026,
[Palomar v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000007&version=1).
The repository's `LICENSE` gives Apache 2.0 (read 2026-12-20). No file
of this source is held.

## Digest

For [[../wiki/problems/discrepancy/E0995/_index|Problem 995]],
`Erdos/Problem995/Final.lean` states
[[analysis/hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale/erdos995_disproof|the negative answer]]
and
[[analysis/hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale/erdos995_sharp_upper|the upper bound]]
for arbitrary positive integer dilates. A construction using dyadic spikes
gives both
[[analysis/hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale/erdos995_general_lower|examples adapted to a prescribed scale]]
and
[[analysis/hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale/erdos995_erdos_lower_bound|one example for all positive exponent losses in Erdős's bound]].

In `paper/erdos995.tex` Høystad credits Quas and Wierdl for the sharp
scale and Ho for the method of the lower construction. The Lean proofs
use direct arguments. The project records AI assistance in
`formalization.yaml`.

**Read status.** Claims checked. The four statements, definitions and
parts of the proof files were read. No Lean build or replay was made here.
