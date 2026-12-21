---
name: divisors/teruhashisama_2026_five_divisors_near_square_root
desc: |
  Teruhashisama claims a sharp upper bound of five near the square root
  via a surface cut out by four quadrics and a ramification argument.
license: unstated
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# divisors/teruhashisama_2026_five_divisors_near_square_root

[[divisors/_index|..]]

[[divisors/teruhashisama_2026_five_divisors_near_square_root/catalog_five_lower_bound|catalog_five_lower_bound]]: The Lean archive claims arbitrarily large integers with at least five
divisors in the fourth-root window with coefficient ten.

[[divisors/teruhashisama_2026_five_divisors_near_square_root/theorem|theorem]]: Teruhashisama claims that for each fixed $C>0$ a sufficiently large
integer has at most five divisors in the fourth-root window.

***

Teruhashisama (account name), *Five divisors near the square root: the
sharp bound for Erdős #887*,
[note](https://github.com/Teruhashisama/erdos-887-sharp-five/blob/18c605ebd64a3a8ed1b391d5b9c58aeb39dc6168/PROOF.md)
dated 14 December 2026 and
[repository with Lean archive](https://github.com/Teruhashisama/erdos-887-sharp-five/tree/6fc376407a64c551ea3c91b34eb3a632d42ef41b)
dated 15 December. The note acknowledges AI assistance.

**Digest.** The
[[divisors/teruhashisama_2026_five_divisors_near_square_root/theorem|upper bound]]
uses the rational-point case of OpenAI's unrefereed truncated Vojta
inequality, with empty boundary. For
[[divisors/teruhashisama_2026_five_divisors_near_square_root/catalog_five_lower_bound|sharpness]]
the note credits m-czech and links an earlier formalization.

**License.** No terms for the note or original code were found in the
repository root on 2026-12-20. The archive's `OPENAI-UPSTREAM-LICENSE`
gives Apache-2.0 for the upstream code. No file of this source is held.

**Read status.** Claims checked. Read the note, the two final Lean
statements and the archive's axiom report for them on 2026-12-20.
The development was not built or independently verified here.

**Bears on.** The upper bound alone would answer
[[../wiki/problems/divisors/E0887/_index|Problem 887]].
