---
name: divisors/guillabert_2026_crx_erdos_885
desc: |
  Guillabert's Lean development claims a negative answer to Problem 885
  through a polynomial vanishing on grids of square differences.
license: Apache-2.0
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# divisors/guillabert_2026_crx_erdos_885

[[divisors/_index|..]]

[[divisors/guillabert_2026_crx_erdos_885/not_erdos_885|not_erdos_885]]: Guillabert claims that some $k\ge1$ precludes $k$ positive integers
with at least $k$ common factor differences.

***

Max Guillabert, *Erdős Problem #885: negative answer*,
[max-otc/crx-erdos-885](https://github.com/max-otc/crx-erdos-885/tree/ca54c7ea50fbadb27f6ada2d808367d736ee0b03),
the Lean development in
[Palomar version 2](https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000014&version=2),
registered 18 December 2026. The README credits Claude and GPT models with
the Lean proof.

**Digest.** Factor differences give square differences on a rational grid.
The proof uses an estimate from
[OpenAI's Vojta development](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1)
to constrain these grids by one polynomial. The README reports four changes
to the imported proofs for Mathlib renames. Version 1 of the registration
(9 December) assumes uniformity for rational points on genus-five curves.
The theorem of version 2 has no such hypothesis.

**License.** The repository's `LICENSE` and the registry record give
Apache-2.0, read 2026-12-20. No file of this source is held.

**Read status.** Claims checked. The Lean statement, the transfer argument,
the use of the arithmetic input and the registry record were read on
2026-12-20. Neither development was built or verified here.

**Bears on.**
[[divisors/guillabert_2026_crx_erdos_885/not_erdos_885|The grid bound]]
would disprove [[../wiki/problems/divisors/E0885/_index|Problem 885]].
