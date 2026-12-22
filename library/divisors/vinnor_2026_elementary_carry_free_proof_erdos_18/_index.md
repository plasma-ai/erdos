---
name: divisors/vinnor_2026_elementary_carry_free_proof_erdos_18
desc: |
  The account vinnor proves a bound of order $(\log n)^3\log\log(n+16)$
  for the number of distinct divisors needed to sum to any positive
  integer at most $n!$, using prime fields and the Chinese remainder theorem.
license: MIT
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T04:33:25Z
---

# divisors/vinnor_2026_elementary_carry_free_proof_erdos_18

[[divisors/_index|..]]

[[divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/erdos18_alpha5|erdos18_alpha5]]: For every $n\ge2$, vinnor proves that $O((\log n)^5)$ distinct
divisors of $n!$ suffice to represent any integer from $1$ to $n!$.

[[divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 18.

[[divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/theorem_1_1|theorem_1_1]]: The account vinnor proves a bound of order $(\log n)^3\log\log(n+16)$
for the number of distinct divisors of $n!$ needed to represent any
integer from $1$ to $n!$, uniformly for $n\ge2$.

***

vinnor, *An Elementary Carry-Free Proof of $h(n!)=O((\log n)^3\log\log n)$
for Erdős Problem #18*,
[release 1.0.0](https://github.com/vinnor/erdos-18/releases/tag/v1.0.0),
27 November 2026, TeX manuscript and Lean 4.36.0 with Mathlib. The
[Hexagon record](https://hexagonmath.org/2611.01177v1)
of the same day credits Google Gemini with assistance in the research
and formalization. The author uses the account name vinnor.

**Digest.** The
[[divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/erdos18_alpha5|fifth-power estimate]]
posted on 26 November uses sums modulo powers of two. For the
[[divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/theorem_1_1|sharper bound]]
of 27 November, vinnor represents digits by matching residues in
several prime fields. Both proofs combine the digits in a mixed-radix
expansion and handle the last quotient by recursion.

**Held source.** The
[archive](evidence/assets/erdos_18_formalization.tar.gz) holds the full
`erdos18_lean/` project and the root `LICENSE` of
[vinnor/erdos-18](https://github.com/vinnor/erdos-18/tree/92de2ab5d5025fc5bb20edaa04705f958e517d11)
at `92de2ab5d5025fc5bb20edaa04705f958e517d11`, release 1.0.0.
It omits the paper, `PROOF.md`, README, workflow, ignore file,
separate `lean/` tree and scripts. The license and README give MIT
for the software (read 22 December 2026). The Hexagon record of the
preprint lists CC BY 4.0 (read 20 December 2026). See the
[[divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/evidence/_index|reproduction instructions]]
for the exact selection and the offline check.

**Read status.** Proof verified for `Erdos18.erdos18_alpha5` and
`Erdos18.erdos18_alpha3_loglog1`. The
[[divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/evidence/verify/replay_receipt|kernel replay]]
of 22 December 2026 covers both theorems in release 1.0.0. The
[[divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/evidence/verify/statement_fidelity/grade|graded statement review]]
of the same day checks the consequences of each bound separately.
The TeX argument was read in part. Only the abstract and metadata
were read on Hexagon.

**Bears on.** Either theorem answers all three questions of
[[../wiki/problems/divisors/E0018/_index|Problem 18]] when each target
may use its own set of divisors.
