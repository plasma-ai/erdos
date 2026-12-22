---
name: set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4
desc: |
  Ying Chen formalizes the disproof of divergence for unrestricted maps
  by the method of Howe, Huffman, Kohlmeyer and Kruer.
license: Apache-2.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-21T22:27:08Z
---

# set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4

[[set_systems/_index|..]]

[[set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/erdos_624|erdos_624]]: For the least unrestricted covering threshold, $H(n)-\log_2 n$ does
not tend to infinity.

[[set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 624.

***

Ying Chen, *Formalized Disproof of Erdős Problem 624 in Lean 4*,
[yingchen066/erdos-624-lean](https://github.com/yingchen066/erdos-624-lean),
at `01b50e4fd89b72f59d0fbd5755a04b02a225f564`, as registered in
[Palomar](https://palomar-registry.org/entry?id=PALOMAR-2026-12-07-000016&version=1)
on 7 December 2026.

**Digest.** The
[[set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/erdos_624|Lean theorem]]
uses the method of
[[set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem/theorem_1_2|Howe, Huffman, Kohlmeyer and Kruer]]
with different fields and a different choice of subset sizes for repairing
the coloring. Chen credits the argument to them. The metadata name
`gemini-3.1-pro` with Antigravity for the Lean work and report review
by Chen.

**Held source.** The
[archive](evidence/assets/erdos_624_formalization.tar.gz) contains the
entire tree at the registered commit, with no omissions. The repository's
`LICENSE` and the header of `Solution.lean` give Apache 2.0, read
2026-12-21. The [replay script](evidence/util/replay.sh) fetches the
pinned dependencies and checks the proof offline.

**Read status.** Claims checked in the Lean statements. The README,
metadata and final proof steps were read for the method and scope. The
[[set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/evidence/verify/replay_receipt|kernel replay]]
and
[[set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/evidence/verify/statement_fidelity/grade|graded statement review]]
of 2026-12-21 establish the negation of the proposed limit. The explicit
bound on powers of two has no separate statement review.

**Bears on.** The theorem disproves
[[../wiki/problems/set_systems/E0624/_index|Problem 624]] for unrestricted
maps on all subsets.
