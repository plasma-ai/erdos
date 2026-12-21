---
name: integer_sequences/an_2026_erdos_problem_145_lean_4
desc: |
  An Xiru's Lean formalization claims all nonnegative real moments of
  squarefree gaps converge by a uniform bound on the tails of the integer
  moments.
license: Apache-2.0
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# integer_sequences/an_2026_erdos_problem_145_lean_4

[[integer_sequences/_index|..]]

[[integer_sequences/an_2026_erdos_problem_145_lean_4/erdos_145|erdos_145]]: An Xiru claims convergence of each normalized squarefree gap moment
for a nonnegative real exponent.

***

An Xiru, *Erdős Problem 145 (JSP-000146) in Lean 4*,
[`dawncx0825/jsp-000146-lean`](https://github.com/dawncx0825/jsp-000146-lean/tree/1d8dfeb93fc4b2135e1076cdbef748bf826623bb),
13 December 2026. An's
[submission](https://github.com/TheJustinSunPrize/awards/pull/5801)
names Claude as the assistant on the new Lean files. The write-up is
`PROOF.md` and the theorem is
[[integer_sequences/an_2026_erdos_problem_145_lean_4/erdos_145|Erdos145.erdos_145]].

**Inputs.** The `NOTICE` credits
[Eonwoo Yoo](https://github.com/yooeonwoo/erdos-145-squarefree-gaps-lean/tree/880fd5d0b540833814f8beff85ecc6356f06030a)
for the formalization through exponent two, Peilin Liu for the bound on
products of consecutive integers and OpenAI for the imported Lean code on
linear forms. An's argument replaces the quadratic tail estimate with one
for every integer power. The README reports only `propext`,
`Classical.choice` and `Quot.sound` for the result.

**License.** The repository's `LICENSE`, `NOTICE` and the header of
`Erdos145/Main.lean` give Apache-2.0, read 2026-12-20. No file of this
source is held.

**Read status.** Claims checked on 2026-12-20 in `Erdos145/Main.lean` and
`Erdos145/Defs.lean`. The opening argument of `PROOF.md` and the final Lean
reduction were read. No proof was verified or built.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0145/_index|Problem 145]] is
  the full conclusion of the development.
