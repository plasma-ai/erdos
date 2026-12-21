---
name: analysis/chaudhary_2026_erdos_513_corrected_proof_lean_formalization
desc: |
  Sahil Chaudhary gives a correction to the residue classification in the
  sharp maximum-term argument and claims a Lean proof of the exact value
  and attainment in Problem 513.
license: Apache-2.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# analysis/chaudhary_2026_erdos_513_corrected_proof_lean_formalization

[[analysis/_index|..]]

[[analysis/chaudhary_2026_erdos_513_corrected_proof_lean_formalization/sharp_maximum_term_theorem|sharp_maximum_term_theorem]]: States in Lean the exact maximum-term constant and attainment by the
He–Tang function at the unique solution in the specified box. The proof
assigns the same-sign $(1,2)$ residue relation to the sparse case.

***

Sahil Chaudhary, *Erdős 513 / JSP-000411: corrected proof and complete
Lean formalization*, 26 November 2026.
[Lean source](https://github.com/sahil280114/erdos513-sharp-constant/tree/405289feb53fe7f74d7fdd1d3de09a0008deeb7a)
at the proof revision identified in the README and the
[submission](https://github.com/TheJustinSunPrize/awards/pull/5641).
The accompanying
[Revision 2](https://github.com/sahil280114/erdos513-sharp-constant/releases/download/submission-2026-11-26/main.pdf)
is titled *The sharp constant in the Erdős maximum-term problem: a corrected
and formally verified proof*. Its byline credits Chaudhary and attributes
the sharp theorem and strategy to Howe, Huffman, Kohlmeyer and Kruer.

**License.** The repository's
[LICENSE](https://github.com/sahil280114/erdos513-sharp-constant/blob/591568b4f81ecc584d725cb9187ac887801a1899/LICENSE)
and
[ATTRIBUTION.md](https://github.com/sahil280114/erdos513-sharp-constant/blob/591568b4f81ecc584d725cb9187ac887801a1899/ATTRIBUTION.md),
read 2026-12-20, give Apache-2.0 for new Lean and checker code and
CC-BY-4.0 for material adapted from the original paper. No file of this
source is held.

**Digest.** The Lean declaration
[[analysis/chaudhary_2026_erdos_513_corrected_proof_lean_formalization/sharp_maximum_term_theorem|sharpMaximumTermTheorem]]
states the exact answer to
[[../wiki/problems/analysis/E0513/_index|Problem 513]].
The development adapts analysis and interval arithmetic from Tejasvi
Singh Tomar's *maximum-term-bound*, version 4. It classifies a residue
pattern from §9.2 of the original argument by reflection.

**Read status.** Claims checked in the Lean statement, definitions and
final assembly. The correction, attribution and title source of Revision 2
were read. The full manuscript, Lean proof and computations were not
checked, and the development was not built here.
