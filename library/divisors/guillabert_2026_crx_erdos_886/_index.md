---
name: divisors/guillabert_2026_crx_erdos_886
desc: |
  Guillabert proves Ruzsa's divisor bound in Lean by applying OpenAI's
  joint radical estimate to ratios of divisors.
license: Apache-2.0
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T03:14:38Z
---

# divisors/guillabert_2026_crx_erdos_886

[[divisors/_index|..]]

[[divisors/guillabert_2026_crx_erdos_886/erdos_886|erdos_886]]: Guillabert proves in Lean that for each $\epsilon>0$ all large
$n$ have boundedly many divisors in the upper window of length
$n^{1/2-\epsilon}$.

[[divisors/guillabert_2026_crx_erdos_886/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 886.

***

Max Guillabert, *Erdős Problem #886: Lean proof from openai/math*,
[max-otc/crx-erdos-886](https://github.com/max-otc/crx-erdos-886/tree/31d5dd97c997752523aa71c154dc4436db5a9fa8),
revision of 13 December 2026. The README is dated 12 December 2026.
`formalization.yaml` credits Claude models with writing the proof and
Lean development for CRX.

**Digest.** The development uses a polynomial in ratios of divisors to
control the size of a set in the upper interval. It includes a copy of the
relevant part of
[OpenAI's Lean development](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1).
`OAI/PATCHES.md` lists four files adapted to Mathlib renames.

**Held source.** The
[archive](evidence/assets/erdos_886_formalization.tar.gz) holds the
entire revision, including the OpenAI sources and their notices.
`LICENSE` and `OAI/LICENSE` give Apache-2.0 (read 22 December 2026).
The README, read the same day, records that license for the definition
and statement from Formal Conjectures. The
[replay script](evidence/util/replay.sh) fetches the pinned dependencies
and checks the proof offline on Lean `v4.35.0-rc2`.

**Read status.** Proof verified for `Erdos886.erdos_886`. The
[[divisors/guillabert_2026_crx_erdos_886/evidence/verify/replay_receipt|kernel replay]]
of 22 December 2026 includes the dependencies from OpenAI's development.
The
[[divisors/guillabert_2026_crx_erdos_886/evidence/verify/statement_fidelity/grade|graded statement review]]
of that day covers the full divisor bound for the stated open interval.

**Bears on.**
[[divisors/guillabert_2026_crx_erdos_886/erdos_886|The eventual bound]]
covers [[../wiki/problems/divisors/E0886/_index|Problem 886]] and supplies
the estimate used in the author's
[[divisors/guillabert_2026_crx_erdos_887/erdos_887_parts_ii|fourth-root bound]]
for [[../wiki/problems/divisors/E0887/_index|Problem 887]].
