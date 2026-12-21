---
name: analysis/howe_et_al_2026_sharp_constant_erdos_maximum_term_problem
desc: |
  Howe, Huffman, Kohlmeyer and Kruer claim the exact maximum-term constant
  for transcendental entire functions and an extremizer in the He–Tang
  family. Two Lean developments address a disputed step in §9.2.
license: CC-BY-4.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# analysis/howe_et_al_2026_sharp_constant_erdos_maximum_term_problem

[[analysis/_index|..]]

[[analysis/howe_et_al_2026_sharp_constant_erdos_maximum_term_problem/theorem_1_1|theorem_1_1]]: Claims the maximum-term constant $B=1/A_*$ with
$1.70917142<A_*<1.70917143$, where a system of three equations
determines $A_*$ and a He–Tang series attains $B$.

***

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
*The sharp constant in the Erdős maximum-term problem*,
[Hexagon 2611.00583v1](https://hexagonmath.org/abs/2611.00583v1),
18 November 2026, [27 pages](https://hexagonmath.org/pdf/2611.00583v1).
The manuscript is dated 17 November 2026. Page 1 discloses AI assistance
with the mathematics and writing. Hexagon describes the text as primarily
AI-generated.

**License.** CC-BY-4.0 in the Hexagon record, read 2026-12-20. No file
of this source is held.

**Digest.** For [[../wiki/problems/analysis/E0513/_index|Problem 513]],
[[analysis/howe_et_al_2026_sharp_constant_erdos_maximum_term_problem/theorem_1_1|Theorem 1.1]]
claims the optimum is the reciprocal of a circle norm at the unique
solution of three equations in a small box. Section 2 computes the ratio
in the He–Tang family. The argument for a matching upper bound over all
transcendental entire functions follows the gaps between the indices
of successive largest Taylor terms.

**Section 9.2.** On p. 15 the same-sign relation with coefficients
$(1,2)$ is treated as an arithmetic progression.
[[analysis/chaudhary_2026_erdos_513_corrected_proof_lean_formalization/sharp_maximum_term_theorem|Chaudhary's correction]]
puts it in the sparse case. Chaudhary also reports this repair in
[[analysis/chan_2026_erdos_problem_513_lean/exact_value_claim|Chan Tin Ping's formalization]].

**Read status.** Claims checked on pp. 1–2. The reduction in §5, the
end of §4 and the classification in §9.2 were read. The proof and its
finite comparisons were not verified.
