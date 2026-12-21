---
name: problems/additive_combinatorics/E0819/claims/2026_12_12_howe_huffman_kohlmeyer_kruer
title: Two arguments for the truncated sumset asymptotic
desc: |
  Howe, Huffman, Kohlmeyer and Kruer claim $f(N)\sim N/2$ by two routes.
  The Lean proof uses arithmetic progressions and Discovery Lab's cyclic
  construction.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: claimed
claim: answered
scope: full
published: 2026-12-12
submitted: null
links:
- url: https://github.com/Ghuffy1/erdos-819/blob/6f96d3046bfd1a40bde9b8958a702502212a2aa1/paper/Sumsets.pdf
  kind: preprint
  date: 2026-12-12
- url: https://github.com/Ghuffy1/erdos-819
  kind: formalization
  date: 2026-12-12
- url: https://github.com/TheJustinSunPrize/awards/pull/5759
  kind: record
  date: 2026-12-12
created: 2026-12-20T02:33:13Z
updated: 2026-12-20T02:33:13Z
---

***

**Claim.** The authors claim $f(N)\sim N/2$ as $N\to\infty$ for
[[problems/additive_combinatorics/E0819/_index|Problem 819]].
Both arguments count distinct sums up to and including $N$, allowing
equal summands, from exactly $\lfloor\sqrt N\rfloor$ integers in $[1,N]$.

**Depends on.** The paper deduces
[[../library/additive_combinatorics/howe_et_al_2026_quasi_sidon_sets_truncated_sumset_problem_erdos_freud/theorem_1_1|Theorem 1.1]]
from its
[[../library/additive_combinatorics/howe_et_al_2026_quasi_sidon_sets_truncated_sumset_problem_erdos_freud/theorem_1_2|quasi-Sidon construction]].
The second proof, also given in Lean, uses
[[../library/additive_combinatorics/discovery_lab_2026_asymptotic_solution_erdos_problem_819/proposition_2_2|Discovery Lab's finite cyclic result]]
and replaces the residues by progressions. The authors include the Lean
proof of the finite result. They do not assume the limit theorem.

**Dating.** The Justin Sun Prize submission opened on 12 December 2026
at 18:23:08 UTC. It acknowledges
[[problems/additive_combinatorics/E0819/claims/2026_12_11_davis|Davis's announcement]]
and
[[problems/additive_combinatorics/E0819/claims/2026_12_12_discovery_lab|Discovery Lab's release]]
as earlier work.

**Standing.** Claimed. The authors report assistance from OpenAI Codex
and ChatGPT. Their submission reports a build and replay on 12 December
with only `propext`, `Classical.choice` and `Quot.sound` for
`Truncated.erdos_819`. The proof has not been built or replayed here.
