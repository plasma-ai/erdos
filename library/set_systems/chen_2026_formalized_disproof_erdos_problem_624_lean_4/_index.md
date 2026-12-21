---
name: set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4
desc: |
  Chen formalizes the unrestricted set-mapping disproof with different
  parameters, claiming a gap of at most $31$ on powers $2^{8k}$.
license: Apache-2.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4

[[set_systems/_index|..]]

[[set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/erdos_624|erdos_624]]: The theorem states that $H(n)-\log_2 n$ does not tend to infinity,
using $H(2^{8k})\le8k+31$ for $k\ge30$.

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

**License.** Apache 2.0 in `LICENSE` and the header of `Solution.lean`,
read 2026-12-20. No file is held.

**Read status.** Claims checked in the Lean statements. The README,
metadata and final proof steps were read for the method and scope. No
build or replay here.

**Bears on.** The unrestricted negation in
[[../wiki/problems/set_systems/E0624/_index|Problem 624]] follows in the
development from a subsequence alone.
