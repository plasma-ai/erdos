---
name: number_theory/niedzielski_2026_formal_conjectures_proofs
title: "Niedzielski: Formal Conjectures Proofs (Lean 4)"
desc: |
  Skyler Niedzielski's Lean formalizations of results from Formal
  Conjectures include a construction of an irrationality sequence whose
  $n$th roots do not tend to infinity and a criterion for the failure of
  irrationality under bounded shifts.
license: Apache-2.0
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:39:18Z
---

# Niedzielski: Formal Conjectures Proofs (Lean 4)

[[number_theory/_index|..]]

[[number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_1133|erdos_1133]]: Niedzielski's Lean theorem states the robust interpolation obstruction
for real polynomials and allows repeated nodes.

[[number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_1189_parts_iv|erdos_1189_parts_iv]]: The Lean theorem deduces infinitely many examples from Sun's family.

[[number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_1189_variants_sun|erdos_1189_variants_sun]]: Niedzielski formalizes Sun's family of irreducible covering sets formed by
divisors.

[[number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_263_parts_ii|erdos_263_parts_ii]]: The Lean theorem denies that all strictly increasing irrationality sequences
have $n$th roots tending to infinity.

[[number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_264_parts_i|erdos_264_parts_i]]: The Lean theorem gives a negative answer for the powers of two.

[[number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_264_variants_ko_tao_neg|erdos_264_variants_ko_tao_neg]]: Niedzielski formalizes Kovač and Tao's criterion for bounded nonzero integer
shifts to give a rational reciprocal sum.

[[number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_917_parts_i|erdos_917_parts_i]]: For each $k\ge4$ the maximum edge count is at least quadratic in
the order under both vertex and edge criticality.

[[number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_917_parts_iii|erdos_917_parts_iii]]: The formal statement negates the universal asymptotic formula for
the maximum edge count of critical graphs.

[[number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_917_variants_lower_construction|erdos_917_variants_lower_construction]]: The Lean statement gives the residue-dependent lower bound of Toft
for arbitrarily large orders at each $k\ge6$.

[[number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_917_variants_not_asymptotic|erdos_917_variants_not_asymptotic]]: The pointwise disproof in Lean covers each $k\ge6$ not divisible
by three.

[[number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_917_variants_stiebitz_upper|erdos_917_variants_stiebitz_upper]]: For each $k\ge4$ the formal upper bound is strictly below the
extremal number for a clique of order $k-1$.

[[number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_939_variants_infinite_of_six_le|erdos_939_variants_infinite_of_six_le]]: Niedzielski's Lean theorem states infinitude of jointly coprime sets
of $r-2$ positive $r$-powerful numbers with $r$-powerful sum for $r\ge6$.

[[number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_939_variants_triples|erdos_939_variants_triples]]: Niedzielski's Lean theorem states that there are infinitely many
coprime triples of positive 3-powerful integers satisfying $a+b=c$.

***

Skyler Niedzielski, *Formal Conjectures Proofs (Lean 4)*,
[ChironTheCentaur/formal-conjectures-proofs](https://github.com/ChironTheCentaur/formal-conjectures-proofs),
2026. The Palomar entries below name Niedzielski as the author of the
formalizations. The
[revision registered for Problem 263](https://github.com/ChironTheCentaur/formal-conjectures-proofs/tree/7d4eaab86231d7713825c2097e1280beb2075930)
contains the proof files discussed below. The same files appear at the
revisions named by the individual registrations.

**The collection.** The files under `FormalConjecturesProofs/` give Lean
proofs for statements drawn from
[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures).
The project pins Lean 4.35.0. Its Palomar submissions group results by
subject. For example, in `Palomar/ZeroSumsSidonBasesAndGraphToughnessI/`,
`Challenge.lean` gives the statements to compare. `Solution.lean` imports
three groups of proofs, one of which imports `Erdos263IrrationalitySeqFC`.
The root README's table of 139 theorems omits that module.

**Irrationality sequences.** Two files use the name `IsIrrationalitySequence`
for different conditions on the denominators of a sum of reciprocals.

- In [[../wiki/problems/irrationality/E0263/_index|Problem 263]], one may
  replace the denominator sequence by any asymptotically equivalent
  sequence of positive integers.
  The
  [15 December registration](https://palomar-registry.org/entry?id=PALOMAR-2026-12-15-000015&version=1)
  credits Liam Price with a counterexample to the proposed growth condition.
  Niedzielski's proof of `erdos_263.parts.ii` uses another sequence, made of
  blocks of consecutive integers starting at powers of two. The argument
  bounds the $n$th root by $2$ at the end of each block.
- In [[../wiki/problems/irrationality/E0264/_index|Problem 264]], the changes
  are bounded nonzero integer shifts that leave every denominator nonzero.
  In the
  [4 December registration](https://palomar-registry.org/entry?id=PALOMAR-2026-12-04-000002&version=1),
  `Erdos264FC` applies Kovač and Tao's criterion to rule out the powers
  of two.

**Other formalizations.**

- The same registration as for Problem 263 includes
  [[../wiki/problems/integer_sequences/E0455/_index|Problem 455]].
  For a strictly increasing sequence of primes $q_n$ with nondecreasing
  gaps, `Erdos455ConvexPrimesFC` claims $q_n/n^2\ge43/100$ for $n\ge2600$,
  giving Richter's lower bound for the limit inferior.
- For [[../wiki/problems/graph_coloring/E0917/_index|Problem 917]], the
  [critical graph registration](https://palomar-registry.org/entry?id=PALOMAR-2026-12-13-000001&version=1)
  lists edge bounds for graphs critical under both vertex and edge
  deletion. The problem requires only edge criticality.
- For [[../wiki/problems/diophantine_problems/E0939/_index|Problem 939]],
  the
  [powerful sums registration](https://palomar-registry.org/entry?id=PALOMAR-2026-12-12-000038&version=1)
  claims that for each $r\ge6$ infinitely many $r$-powerful integers
  are sums of $r-2$ distinct, jointly coprime $r$-powerful integers.
  It also claims infinitely many coprime $3$-powerful triples $a+b=c$.
- For [[../wiki/problems/polynomials/E1133/_index|Problem 1133]], the
  [registered formalization](https://palomar-registry.org/entry?id=PALOMAR-2026-12-13-000011&version=1)
  states Yang's result for real polynomials with repeated interpolation
  points allowed. The accompanying `formalization.yaml` credits Gemini
  with assistance.
- For [[../wiki/problems/covering_systems/E1189/_index|Problem 1189]], the
  [registered formalization](https://palomar-registry.org/entry?id=PALOMAR-2026-12-04-000053&version=1)
  applies Sun's construction to the fourth question, on irreducible
  covering sets formed by the divisors greater than one of an integer.

**License.** The repository's `LICENSE`, read 2026-12-20, gives the Apache
License 2.0 at each of these revisions. No file of this source is held.

**Read status.** Claims checked for the statements above. The definitions,
theorem statements and selected proof steps were read on 2026-12-20, along
with the Palomar listings and the registration record for Problem 263.
No proof was verified here and nothing was built or replayed.
