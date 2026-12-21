---
name: set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem
desc: |
  Howe, Huffman, Kohlmeyer and Kruer claim that the least covering
  threshold is within a constant of $\log_2 n$, both for unrestricted
  maps and when every proper subset maps outside itself.
license: Apache-2.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem

[[set_systems/_index|..]]

[[set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem/lemma_2_1|lemma_2_1]]: Forcing each proper subset to map outside itself raises the least
covering threshold by at most one.

[[set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem/theorem_1_1|theorem_1_1]]: The paper claims eventual gaps above $\log_2 n$ of at most $1317$
for unrestricted maps and $1318$ under the outside-input convention.

[[set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem/theorem_1_2|theorem_1_2]]: The construction claims an unrestricted covering threshold of at
most $d+1217$ on $2^d$ points for sufficiently large multiples of $100$.

***

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
[A constant-gap bound for the Erdős–Hajnal set-mapping problem](https://github.com/Ghuffy1/erdos624-jsp-submission/blob/main/paper/erdos-624-constant-gap.pdf),
dated 12 November 2026. The authors credit all four equally and acknowledge
assistance from OpenAI's AI systems. The
[repository](https://github.com/Ghuffy1/erdos624-jsp-submission)
was read at `a16235353a0aea0a3ec300f22d491a804b11c40e`.

**Digest.** The argument first colors subsets of sets of
[[set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem/theorem_1_2|power-of-two size]]
by ratios of linear labels over finite fields and a separate assignment
for the colors missed. Restriction and a
[[set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem/lemma_2_1|change of convention]]
give the
[[set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem/theorem_1_1|bounds for all large sizes]].
`JSP624.lean` states both negations as `jsp_000505_false` and
`jsp_000505_original_false` in the namespace `Erdos624`.

**License.** The repository's `LICENSE` and README, read 2026-12-20, give
Apache 2.0 for the original code. No separate license for the paper was
seen in its TeX source. No file is held.

**Read status.** Claims checked against pp. 1–2 and 6 of the PDF,
`paper/erdos-624-constant-gap.tex` and the Lean statements. The concluding
proofs were read. The construction was not checked in full and no Lean
development was built here.

**Bears on.** The paper writes $H_0$ for the unrestricted threshold of
[[../wiki/problems/set_systems/E0624/_index|Problem 624]] and $H$ for
the original set-mapping threshold. It claims to disprove divergence for
both.
