# Problem 931

Frozen 2026-12-22 04:57:24 UTC. No native L-claims are consumed.

## wiki/problems/diophantine_problems/E0931/_index.md

**Statement.** Let $k_1\geq k_2\geq 3$. Are there only finitely many $n_2\geq
n_1+k_1$ such that

$$
\prod_{1\leq i\leq k_1}(n_1+i)\textrm{ and }\prod_{1\leq j\leq k_2}(n_2+j)
$$

have the same prime factors?

**Formulation.** Following the
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/931.lean),
we ask for finiteness of the pairs $(n_1,n_2)$ of nonnegative integers for
each fixed $k_1\ge k_2\ge3$. For fixed $n_1$ the second block uses only
primes dividing the first product, so Størmer's theorem leaves only
finitely many possibilities for its first two terms. Display (10) on
p. 29 of
[[../library/diophantine_problems/erdos_1976_problems_results_number_theoretic_properties_consecutive/_index|Erdős's 1976 paper]]
assumes only $\min(k_1,k_2)\ge3$ and permits the shorter block first.

## wiki/problems/diophantine_problems/E0931/claims/2026_12_12_liu.md

**Claim.** Peilin Liu claims that for fixed integers $k\ge\ell\ge3$ only
finitely many pairs of nonnegative integers $(x,y)$ satisfy $x+k\le y$
and

$$
\operatorname{rad}\!\left(\prod_{i=1}^k(x+i)\right)
=\operatorname{rad}\!\left(\prod_{j=1}^{\ell}(y+j)\right).
$$

Equal radicals mean equal prime factors. The lengths are ordered as in
[[problems/diophantine_problems/E0931/_index|Problem 931]], including
equal lengths and adjacent blocks.

## Written proof

Peilin Liu, [version 1](https://github.com/peilinliu66-dev/number-theory-notes/tree/01cdeec7b31184e94a752efe47924ae7fa5ed405),
13 December 2026. JSP-000773.md and the entire Erdos-931 directory,
including Appendices A–D, coefficient files, certificates and seven
programs (suffix .txt added to .py files). Static reading only.
The equal-degree exclusion includes §§1–3 of [power.md](https://github.com/peilinliu66-dev/number-theory-notes/blob/91db66fdde17e974c5cecf371941b7efee8b918a/Erdos-931-power-separation.md),
version 1 dated 13 December 2026. Scope is the ordered blocks theorem.

## External premises

- OpenAI, [Vojta's conjecture and strong Bombieri–Lang](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L223-L287),
  December 2026, height.tex lines 223–287 of the original. Theorem A,
  with its height and counting conventions, is cited in §1 for rational
  points on the product of two projective lines. Statement only.
- S. Venkat, [2611.00599v1](https://hexagonmath.org/pdf/2611.00599v1),
  18 November 2026, venkat.pdf, §§3.1, 3.5 and 4.8 (pp. 6, 8–9,
  13–14), for marked points, curve reduction and two poles.
- Standard inputs include finiteness of solutions u+v=1 in S-units
  of a number field for fixed finite S, and Siegel's theorem that
  infinitely many S-integral points on a smooth affine curve over a
  number field require genus zero and at most two geometric points
  at infinity. For a degree d map of smooth projective curves in
  characteristic zero, Riemann–Hurwitz gives 2g−2 = d(2g′−2)+Σ(e−1)
  with source genus g, target genus g′ and geometric ramification
  indices e.
