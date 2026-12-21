---
name: diophantine_problems/guillabert_2026_crx_erdos_935
title: "Guillabert (2026): Erdős Problem 935, parts (i) and (iii)"
desc: |
  Max Guillabert claims Lean proofs of the eventual upper bound and the
  limit in Problem 935 from OpenAI's Lean abc theorem.
license: Apache-2.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

# Guillabert (2026): Erdős Problem 935, parts (i) and (iii)

[[diophantine_problems/_index|..]]

[[diophantine_problems/guillabert_2026_crx_erdos_935/erdos_935_parts_i|erdos_935_parts_i]]: Guillabert claims that for every fixed $\ell\ge1$ and $\varepsilon>0$,
eventually $Q_2(n(n+1)\cdots(n+\ell))<n^{2+\varepsilon}$.

[[diophantine_problems/guillabert_2026_crx_erdos_935/erdos_935_parts_iii|erdos_935_parts_iii]]: Guillabert claims that the ratio of the powerful part of a block to
$n^{\ell+1}$ tends to zero for each $\ell\ge2$.

***

Max Guillabert, *Erdős Problem 935, parts (i) and (iii)*. The
[Lean package](https://github.com/max-otc/crx-erdos-935/tree/5251d98a4eaae1f00a4104b4314a9358ead19d23)
is the version registered by
[Palomar](https://palomar-registry.org/entry?id=PALOMAR-2026-12-08-000057&version=2)
on 15 December 2026, on Lean 4.35.0-rc2. The
[repository README](https://github.com/max-otc/crx-erdos-935)
attributes the writing of the proofs to AI systems and credits Guillabert
and C. Camelo with checking the 8 December release. Palomar names Guillabert
as the author.

**Digest.** In `Derivations.lean`, two products over alternating shifts
have a difference of low degree. Applying abc to their values gives a lower
bound on the radical of the block, following an estimate the file credits
to de Weger and van de Woestijne. This gives the
[[diophantine_problems/guillabert_2026_crx_erdos_935/erdos_935_parts_i|upper bound]]
and hence the
[[diophantine_problems/guillabert_2026_crx_erdos_935/erdos_935_parts_iii|limit]].
The
[first registration](https://palomar-registry.org/entry?id=PALOMAR-2026-12-08-000057&version=1)
takes abc as a hypothesis. Version 2 imports the
[[diophantine_problems/openai_2026_abc_conjecture_lean/abc|constant form of abc]]
from OpenAI's unrefereed development.

**License.** Palomar lists Apache-2.0 as declared and detected in
`LICENSE` for both packages, read 2026-12-20. No file of this source is held.

**Read status.** Claims checked. Both version 2 statements and the main
steps in `Derivations.lean` were read on 2026-12-20. Version 1 was read in
the registry record. Nothing was built or replayed here.

**Bears on.** The first and third questions of
[[../wiki/problems/diophantine_problems/E0935/_index|Problem 935]].
