---
name: problems/integer_sequences/E0455/claims/2026_12_17_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer on convex prime sequences
desc: |
  For all sufficiently large $N$, every increasing list of $N+1$ primes
  with nondecreasing gaps ends above $N^2(\log\log N)^{1/16}$.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: accepted
claim: proved
scope: full
evidence:
- reviewed
published: 2026-12-17
submitted: null
links:
- url: https://hexagonmath.org/abs/2612.03252v1
  kind: preprint
  date: 2026-12-17
- url: https://github.com/H0W4RD-dev/erdos-455-proof/blob/14023e55a424db58dac5ff6bae5b9e09c34f60a9/Erdos455.pdf
  kind: paper
  date: 2026-12-17
- url: https://github.com/H0W4RD-dev/erdos-455-proof
  kind: formalization
  date: 2026-12-17
- url: https://github.com/TheJustinSunPrize/awards/pull/5848
  kind: record
  date: 2026-12-17
created: 2026-12-20T02:37:39Z
updated: 2026-12-22T05:43:40Z
---

***

**Claim.** Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer
give $q_N>N^2(\log\log N)^{1/16}$ for all sufficiently large $N$,
uniformly over primes $q_0<\cdots<q_N$ with nondecreasing gaps.

**Covers.** The threshold is absolute. Equal consecutive gaps are
allowed, and the finite list need not extend to an infinite one.
In [[problems/integer_sequences/E0455/_index|Problem 455]], apply
the bound to the list starting at $q_1$ and ending at $q_n$. Taking
$N=n-1$ gives the eventual lower bound
$(1-1/n)^2(\log\log(n-1))^{1/16}$ for $q_n/n^2$. It tends to
infinity, proving the full limit.

**Depends on.**
[[../library/integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/theorem_1|Theorem 1]]
uses the uniform root estimate in
[[../library/integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/lemma_6|Lemma 6]].
For its nonvanishing step on p. 9 the proof accepted here uses
[[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_ne_zero_of_half_lt_re|Levent Alpöge's Dirichlet theorem]]
from the original release of 20 November 2026. The character modulo
$4|\Delta|$ for a nonsquare discriminant is nonprincipal. The
theorem applies to that character itself, primitive or not, on
the complex disk $|s-2|<9/8$.

**External premise.** The
[[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|Alpöge source card]]
accepts this named theorem under the exception for the five release
results. For the Dirichlet theorem the basis is Andrew Sutherland's
published checks. The joint certification by the Lean FRO and Mathlib
Initiative addresses the Riemann zeta function. No local replay or
verification tier follows from the exception.

**Printed citation.** The authors cite the Dirichlet case of
[[../library/primes/openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/theorem_1_1|OpenAI's Theorem 1.1]]
for $\Re s>7/8$ in [5]. The substitution supplies the required disk
without using that paper. The review makes no finding about its proof
or general Hecke $L$-functions.

**Acceptance.** Plasma AI accepted the written argument with this
substitution on 22 December 2026 UTC under the project owner's
authorization for independently reviewed written proofs. The
[[../library/integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/evidence/verify/whole_claim/review|whole-claim review]]
returned **refutation-failed** for the finite bound and its one-based
consequence. A separate
[[../library/integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/evidence/verify/whole_claim/grade|grade of PASS]]
covers both and the use of Lemma 6 in (30).
The [[../library/integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/evidence/verify/lemma_6/review|focused review]]
of that lemma also returned **refutation-failed**, with a separate
[[../library/integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/evidence/verify/lemma_6/grade|grade of PASS]].
Each reviewer and grader was an independent mathematical reader
(GPT-6) in a fresh context. The
[[../library/integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/evidence/verify/whole_claim/_index|review record]]
identifies the exact texts and statements used. Neither review
checks the proof of the external nonvanishing theorem.

**Formalization.** `Bounty.target` gives the limit and
`Bounty.uniform_sixteenth` the finite bound. Hexagon records extensive
use of OpenAI Codex for the argument, text and formalization, with Howe
directing the formalization.

**Dating.** Hexagon v1 and the prize filing are both dated 17 December
2026. The prize filing opened at 03:35:27 UTC that day and links the
repository.

Hexagon reports no confirmed human review of either proof. The
authors' Lean statements were read without a rebuild or replay.
Their development supplies an imported nonvanishing theorem. The
substitution above is specific to the written argument.
