---
name: ramsey_theory/he_2026_erdos_lean
title: "HongJin HE: Erdős problems in Lean"
desc: |
  HongJin HE's Lean formalizations include claims about paths of
  transcendental entire functions, large sum-free sets, averages along
  lacunary sequences and monochromatic sumsets.
license: Apache-2.0
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

# HongJin HE: Erdős problems in Lean

[[ramsey_theory/_index|..]]

[[ramsey_theory/he_2026_erdos_lean/erdos_1199|erdos_1199]]: HongJin HE formalizes the claim that any two-coloring of the natural
numbers has an infinite set of positive integers whose sums, doubles
included, all have one color.

[[ramsey_theory/he_2026_erdos_lean/erdos_514|erdos_514]]: HongJin HE's Lean statement gives every transcendental entire function a
path to infinity on which its modulus outgrows every power of the radius.
It covers the first question of Problem 514.

[[ramsey_theory/he_2026_erdos_lean/erdos_790|erdos_790]]: HongJin HE's Lean formalization of Korsky's lower bound on the size of
sum-free subsets and its consequences for the two questions of Problem 790.

[[ramsey_theory/he_2026_erdos_lean/erdos_996|erdos_996]]: For each exponent HE's Lean file claims a lacunary counterexample to
almost-everywhere convergence with the required Fourier tail decay.

***

HongJin HE,
[*erdos-lean*](https://github.com/hongjin-he/erdos-lean),
a collection of Lean 4 and Mathlib formalizations. The
[README](https://github.com/hongjin-he/erdos-lean/blob/b932841ff3d80f369a5a9308b6b3e88a78dd37ee/README.md)
credits HE with the formalizations and Claude with assistance. HE credits
the mathematical results separately. In the four folders below under
`ErdosLean/`, `Statement.lean` gives the proposition and `Main.lean`
assembles the proof from lemmas in `Parts/`.

**Scope.** The following folders are cited at the commits that introduced
them, all dated 18 September 2026 UTC.

- [`Erdos514`](https://github.com/hongjin-he/erdos-lean/tree/b932841ff3d80f369a5a9308b6b3e88a78dd37ee/ErdosLean/Erdos514)
  addresses only the first question of
  [[../wiki/problems/analysis/E0514/_index|Problem 514]]. HE credits Boas
  with the result and cites Wu's Theorem B. For a transcendental entire
  function the file claims a path to infinity along which the modulus
  grows faster than every power of $|z|$. It uses nested regions for
  successive Taylor shifts and gives no estimate for path length or growth
  relative to the maximum modulus.
- [`Erdos790`](https://github.com/hongjin-he/erdos-lean/tree/afdea20c9e778d75173d8a13cf7e6548157386b6/ErdosLean/Erdos790)
  states Samuel Korsky's lower bound for the size of a sum-free subset
  in [[../wiki/problems/additive_combinatorics/E0790/_index|Problem 790]].
  No element may equal a sum of two or more distinct other elements.
  Averaging over colorings of dyadic intervals gives the claimed bound
  $l(n)\ge n/(1024(\log n)^2)$ for $n\ge2$.
- [`Erdos996`](https://github.com/hongjin-he/erdos-lean/tree/7b4acaa3e4f4e47595f771564528d6fe78e1cbf2/ErdosLean/Erdos996)
  adapts Boon Suan Ho's counterexample to
  [[../wiki/problems/analysis/E0996/_index|Problem 996]]. For each proposed
  exponent $C>0$ the file claims a separate $L^2$ example meeting the
  Fourier tail bound whose lacunary averages fail to converge to the
  integral on a set of positive measure.
- [`Erdos1199`](https://github.com/hongjin-he/erdos-lean/tree/a48f5d530cc28e50f8580ad17826cb8f89b7d0e3/ErdosLean/Erdos1199)
  follows Huang, Lian, Shao, Xiao, Xu and Zhang on
  [[../wiki/problems/ramsey_theory/E1199/_index|Owings's question]].
  For every two-coloring of the natural numbers, the file claims an
  infinite set $A$ of positive integers with $A+A$ monochromatic, doubles
  included.

**License.** The repository's `LICENSE` gives the Apache License 2.0 at
these commits. The `NOTICE` at the revision for Problem 514 credits the
Formal Conjectures authors for definitions in Problem 996 and the form of
the statements of Problems 996 and 1199. Both files were read for terms
on 2026-12-20. No file of this source is held.

**Read status.** Claims checked on 2026-12-20 against `Statement.lean`
and the final theorems in `Main.lean` for the problems above. The proof
steps joining the imported lemmas were read. Those lemmas were not
verified and nothing was built or replayed here.
