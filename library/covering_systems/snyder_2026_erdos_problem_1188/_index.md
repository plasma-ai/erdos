---
name: covering_systems/snyder_2026_erdos_problem_1188
title: "Star Fleet Math, Erdős Problem #1188"
desc: |
  Star Fleet Math's construction of minimal distinct covering systems
  gives $\log\log F(x)\sim\log x$ for the number $F(x)$ with all moduli
  at most $x$.
license: unstated
created: 2026-12-22T05:39:21Z
updated: 2026-12-22T06:06:37Z
---

# Star Fleet Math, Erdős Problem #1188

[[covering_systems/_index|..]]

[[covering_systems/snyder_2026_erdos_problem_1188/erdos1188_loglog_ratio_tendsto_one|erdos1188_loglog_ratio_tendsto_one]]: The number of minimal distinct covering systems with moduli at most
$x$ satisfies $F(x)=\exp(x^{1+o(1)})$.

***

Star Fleet Math, [Erdős Problem #1188](https://www.starfleetmath.com/solutions/3ba934e6-6256-435e-bbd1-2a2ddc1ac5a7),
[verification bundle](https://www.starfleetmath.com/downloads/verify/erdos-1188/erdos-1188-solution.zip).
The [Star Fleet Math home page](https://www.starfleetmath.com/) names
Colin Snyder as the builder. Snyder
[submitted the result to erdosproblems.com](https://www.erdosproblems.com/forum/thread/1188/proof-claims#proof-claim-51)
on 15 July 2026, crediting GPT-5.6 in a custom harness.

**Edition.** Entry F-023, *The double-logarithmic asymptotic estimate
for F(x)*, dated 12 July 2026. Paths below start at
`erdos-1188/verified_math/F-023_loglog-asymptotic-estimate/`.
The statement is in `entry.md` and the project in `Proof/` uses
Lean 4.31.0. No license was found in the archive listing, README, entry
or source headers read on 22 December 2026. No source file is held.

**Digest.** For [[../wiki/problems/covering_systems/E1188/_index|Problem 1188]],
the construction assigns pairs of earlier primes to nonzero residues
at later primes. A final prime handles integers divisible by every
base prime. Special classes at the final prime ensure that each
earlier class covers an integer missed by all the others. The many
choices of pairs give the lower bound in the
[[covering_systems/snyder_2026_erdos_problem_1188/erdos1188_loglog_ratio_tendsto_one|estimate of the number of systems]].

**Read status.** Claims checked against the definition, bounds and
limit in the bundle. Plasma AI's
[[../wiki/problems/covering_systems/E1188/claims/evidence/verify/whole_claim/_index|independent review]]
covers a separate written proof of the estimate. The source development
has not been built or replayed here.
