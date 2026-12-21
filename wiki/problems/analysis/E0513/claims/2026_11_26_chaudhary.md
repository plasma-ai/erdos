---
name: problems/analysis/E0513/claims/2026_11_26_chaudhary
title: Chaudhary's corrected proof and Lean formalization of the sharp constant
desc: |
  Sahil Chaudhary claims a corrected proof and Lean formalization of the
  exact maximum-term constant and its attainment. He credits Howe, Huffman,
  Kohlmeyer and Kruer with the theorem and proof strategy.
authors:
- Sahil Chaudhary
status: claimed
claim: answered
scope: full
published: 2026-11-26
submitted: 2026-11-26
claim_id: 01M8CHAW8GD417ZYTBSKBPJ87Y
links:
- url: https://github.com/sahil280114/erdos513-sharp-constant/tree/405289feb53fe7f74d7fdd1d3de09a0008deeb7a
  kind: formalization
  date: 2026-11-26
- url: https://github.com/sahil280114/erdos513-sharp-constant/releases/download/submission-2026-11-26/main.pdf
  kind: preprint
  date: 2026-11-26
- url: https://github.com/TheJustinSunPrize/awards/pull/5641
  kind: discussion
  date: 2026-11-26
- url: https://erdosproblems.ai/problems/513#claim-01M8CHAW8GD417ZYTBSKBPJ87Y
  kind: discussion
  date: 2026-11-26
created: 2026-12-20T02:34:48Z
updated: 2026-12-20T02:34:48Z
---

***

**Claim.** Chaudhary claims a corrected proof in Lean of the
[[problems/analysis/E0513/claims/2026_11_18_howe_huffman_kohlmeyer_kruer|sharp theorem of Howe, Huffman, Kohlmeyer and Kruer]].
The answer to [[problems/analysis/E0513/_index|Problem 513]] is claimed
to be $1/\sqrt{R(q,t,1)}$ at the unique solution of (1.1) in (1.2) of
their paper. The square root lies strictly between $1.70917142$ and
$1.70917143$, and the corresponding He–Tang series attains the supremum.

**Submission note.** Posted to erdosproblems.ai as a full proof claim by
the account Sahil Chaudhary on 26 November 2026. Revision 2 lists Lean
(Lean theorem prover, 4.34.0), ChatGPT / Codex (OpenAI) and Claude
(Anthropic). Its title and body read

> Erdős 513: corrected proof and complete Lean formalization of the sharp
> maximum-term constant

> We submit a corrected exposition and complete Lean formalization of the sharp
> result for Erdős Problem 513, for verification and public recording.
>
> ## Result
> For transcendental entire functions f, let μ(r,f) denote the maximum Taylor
> term and M(r,f) the maximum modulus. The theorem determines B = sup_f
> liminf_{r→∞} μ(r,f)/M(r,f) as 1/A, where A is the minimum circle norm in the
> He–Tang theta family, and proves attainment. It includes the critical
> equations, uniqueness in the stated parameter box, and 1.70917142 < A <
> 1.70917143 (B approximately 0.5850788196745). The universal bound covers every
> admissible transcendental entire function.
>
> ## Attribution and contribution
> The sharp theorem and overall strategy are due to Will Howe, Grant Huffman,
> Jensen Kohlmeyer and Liam Kruer, The sharp constant in the Erdős maximum-term
> problem, Hexagon 2611.00583v1 (18 November 2026):
> https://hexagonmath.org/2611.00583v1.
>
> Sahil Chaudhary supplies this AI-assisted formalization, the Section 9.2
> residue-classification correction, alternative verified arguments and
> corrected exposition. The repair routes a same-sign residue branch to a sparse
> pattern rather than an arithmetic progression. Reused analytic foundations and
> interval machinery are credited to Tejasvi Singh Tomar, maximum-term-bound v4,
> commit 2c3f8bb7f3e16ef63625bc62760ec8ebd6191db1, under Apache 2.0.
> ATTRIBUTION.md records provenance and licenses. ChatGPT/OpenAI, Codex and
> Claude/Anthropic assistance in development, audits and writing is disclosed.
>
> ## Formal proof and reproduction
> Repository: https://github.com/sahil280114/erdos513-sharp-constant
> Proof commit: 405289feb53fe7f74d7fdd1d3de09a0008deeb7a
> Theorem: Erdos513.sharpMaximumTermTheorem
> Statement: Erdos513.Target.SharpMaximumTermTheorem
> Files: lean/Erdos513/SharpMaximumTerm.lean and lean/Erdos513/Target.lean.
>
> The endpoint has no mathematical hypotheses and uses the actual Taylor
> coefficients, maximum term, maximum modulus, limit inferior and supremum over
> transcendental entire functions. Lean: leanprover/lean4:v4.34.0. Mathlib:
> 5ed2965256430c3649e86755f9576b54eca72435.
>
> From the pinned checkout, run lake exe cache get, lake build and lake env lean
> Erdos513/AxiomAudit.lean in lean/. From the root, python3 -u
> scripts/verify_project.py reproduces the project checks.
> HANDOVER_NEXT_AGENT.md gives full instructions and substantial resource
> requirements (approximately 128 GB RAM and 100 GB free disk recommended).
>
> ## Verification and manuscript
> The saved notes/build_verification.json record (26 November 2026, 12:18:31
> UTC) reports a successful incremental build and axiom audit using only
> propext, Classical.choice and Quot.sound.
>
> The corrected manuscript is Revision 2, 26 November 2026, 91 pages, commit
> 9731b5a69705c3dc9f34ff6f22ca91b32f8de18d; Theorem 2.7, printed page 7, states
> the exact target.
>
> Related submission https://github.com/TheJustinSunPrize/awards/pull/5640 also
> formalizes the sharp result and repairs the same classification issue. Our
> existing review submission is
> https://github.com/TheJustinSunPrize/awards/pull/5641.

**Depends on.** The declaration
[[../library/analysis/chaudhary_2026_erdos_513_corrected_proof_lean_formalization/sharp_maximum_term_theorem|Erdos513.sharpMaximumTermTheorem]]
uses Tomar's Lean foundations and adapts the argument for
[[../library/analysis/howe_et_al_2026_sharp_constant_erdos_maximum_term_problem/theorem_1_1|Theorem 1.1]].
For $u+2v=0$ modulo $E$, reflecting by $r\mapsto v-r$ puts the residues
$\{0,u,v\}$ in the sparse case of the comparisons.

**Dating.** The Justin Sun Prize submission and the erdosproblems.ai
claim both date the corrected proof to 26 November 2026. The original
theorem was public on 18 November.

**Standing.** Claimed. The build and axiom report of 26 November 2026 are
the submitter's. The site lists the claim as unreviewed. The proof has
not been rebuilt or replayed here.
