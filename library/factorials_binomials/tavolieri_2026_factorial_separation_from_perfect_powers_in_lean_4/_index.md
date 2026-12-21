---
name: factorials_binomials/tavolieri_2026_factorial_separation_from_perfect_powers_in_lean_4
desc: |
  Chris Tavolieri claims that no perfect power lies within $n$ of $n!$ for
  $n\ge8$, and lists the three Brocard pairs in Lean.
license: Apache-2.0
created: 2026-12-20T03:10:44Z
updated: 2026-12-20T03:10:44Z
---

# factorials_binomials/tavolieri_2026_factorial_separation_from_perfect_powers_in_lean_4

[[factorials_binomials/_index|..]]

[[factorials_binomials/tavolieri_2026_factorial_separation_from_perfect_powers_in_lean_4/brocard_pairs|brocard_pairs]]: The claim lists all nonnegative solutions of $n!+1=m^2$.

[[factorials_binomials/tavolieri_2026_factorial_separation_from_perfect_powers_in_lean_4/separation|separation]]: The claimed distance from $n!$ to each $m^k$ exceeds $n$ once $n\ge8$.

***

Chris Tavolieri, *Factorial separation from perfect powers in Lean 4*,
[registered source](https://github.com/CTTerrapin/factorial-separation/tree/6269aa133644e92ec1bb3859acfc8478b3d9b086),
16 December 2026. The registry and the README at this commit give the
author's name above. The [reading copy](https://github.com/CTTerrapin/factorial-separation/tree/194e02b9db758dde2275cef58c2c867ed8660943)
uses the citation name C. T. Terrapin. The source is linked, with no
copy held here.

**Scope.** The README credits OpenAI Codex with developing the argument
and Lean code under the author's direction. It credits Berish's signed
estimate and weight argument, describes edits to 43 of the 806 supplied
OpenAI modules and cites Hotta's Theorem 1.2 for the same separation
claim. It makes no priority claim.

**Standing.** The [Palomar entry](https://data.palomar-registry.org/entries/PALOMAR-2026-12-19-000203-v1.json)
pins `6269aa13` on Lean `v4.36.0`. It reports verification by
`con-ron` and `nanoda` on 16 December 2026 at 20:07 UTC, allowing
`propext`, `Quot.sound` and `Classical.choice`. Its automated review
was neutral. The target declarations were read as text. No
build, certificate check or replay was made here.

## Bears on

- [[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]] for all nonnegative indices and roots.
