---
name: integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/evidence/verify/whole_claim/grade
title: "Problem 455 — independent grade of the substituted argument"
desc: |
  PASS for the review of the substituted proof of Theorem 1 and
  its application to Problem 455.
created: 2026-12-22T05:43:51Z
updated: 2026-12-22T05:43:51Z
---

# Problem 455 — independent grade of the substituted argument

***

**PASS** for the **refutation-failed** verdict in `review.md`, examined by the
independent mathematical reviewer (GPT-6) on 22 December 2026 at 05:22 UTC.
The grade covers both the uniform finite bound and the full one-based limit
under the external premise specified in `../../assets/whole_claim/subject.md`.

## Scope and independence

Graded on 22 December 2026 at 05:26:31 UTC by the independent grader (GPT-6).
I had no role in authorship or review and worked in a separate fresh
context. My only mathematical inputs were
the supplied `../../assets/whole_claim/subject.md`, `review.md` and `howe.pdf`
(pp. 1–13 and the references on p. 14, excluding the acknowledgments).
I used `docs/verification.md` as the grading contract. I received no
outside argument, prior evaluation or
author guidance. I checked the assignment and independence on the supplied
record. The reviewer identifies the refutation charge, allowed and actual
reading, exclusions, unchanged reading copies and absence of exposure.
I see no evidence of contamination or subject drift.

The frozen text of 22 December 2026 at 04:57:19 UTC comprises the Statement in
`wiki/problems/integer_sequences/E0455/_index.md` and Claim in
`wiki/problems/integer_sequences/E0455/claims/2026_12_17_howe_huffman_kohlmeyer_kruer.md`.
The combined subject of 05:15 UTC that day takes Theorem 1 and §§1–5 of
Howe, Huffman, Kohlmeyer and Kruer, *Superquadratic growth of sequences
of primes with nondecreasing gaps*, Hexagon 2612.03252v1, 17 December 2026,
with the specified replacement in Lemma 6. The report preserves the
absolute threshold, every increasing list of $N+1$ primes, possible equality
of successive gaps, strict endpoint inequality, and natural logarithms.

## Contract

The report supplies all required parts. It addresses all ten Erdos checklist
items, the seven general modes and twelve named patterns, including reasons
for inapplicability. Its three weakest-step derivations cover the analytic
and sieve argument, the two determinants, and the sampling argument. It
also reconstructs the initial bounds and both directions of the entropy
comparison. Its strongest attack identifies the precise way selecting
origins separately at each prime could invalidate the use of Lemma 3.
The frozen proof handles that risk with the common record partition
on p. 8. The derivations are mathematical and require no executable
certificate. There is no native claim dependency, pending premise decision
or batch order. I found no material omission in the stated reading depth
or stronger conclusion than the one examined.

## Independent mathematical checks

1. **Exact external interface.** The supplied expansion of Alpöge's
   `LFunction_ne_zero_of_half_lt_re` (20 November 2026 release,
   `src/Main.lean` and `src/Statements.lean`, with the supplied 27 November
   item 3 and Mathlib v4.33.1 continuation interface) uses
   $\chi\ne1\lor s\ne1$ and $\Re s>1/2$. The nonprincipal case includes
   $s=1$. For $Q=4|\Delta|$, odd prime factors of odd exponent supply a
   nonresidue witness by fixing the other factors and $n\bmod 8$ to 1.
   With no such factor, $n=5\bmod8$ detects odd 2-adic exponent. Otherwise
   nonsquareness forces negative sign, detected at $3\bmod8$. In both
   cases impose $n=1$ modulo each odd divisor prime. Reciprocity gives
   periodicity on units modulo $Q$ since any required factor of period
   8 occurs only when $8\mid Q$. Extension by zero agrees with the
   Kronecker symbol. Thus even an imprimitive character is covered directly.
   Nonvanishing on the whole complex disk $|s-2|<9/8$ follows. A statement
   on real zeros alone would leave a gap here.

2. **Uniform endpoint estimate.** The period sum vanishes, giving the
   continuation via $s\int_1^\infty A(x)x^{-1-s}dx$ with $|A(x)|\le Q$.
   On the closed disk of radius $1.10$ this gives $|L(s,\chi)|\le31Q/9$.
   Normalize the holomorphic logarithm at 2 by the Euler series, which
   then agrees on the connected overlap with $\Re s>1$. Its value at 2 is
   bounded by $\log\zeta(2)$. Borel–Carathéodory costs a factor 42 to
   radius $1.05$, so the outer logarithm bound is $O_C(M)$. The inner
   bound at $1-1/L$ is $\log(1+L)$, and the interpolation weight on the
   outer bound at radius $1+1/L$ is $O(1/L)$. Since $\log M=L$,
   interpolation costs only a bounded factor. Radius $1/(2L)$ about every
   point between $1+L^{-23}$ and $1+L^{-3}$ fits. Cauchy's estimate
   bounds the change in the logarithm by $O_C(L^{-2}\log L)$.

   Subtracting at the endpoints in that order gives $20\log L+o_C(1)$
   from the combined logarithms. The sum over prime powers of exponent
   at least two is bounded in absolute value by
   $2\sum_{n\ge2}1/(n(n-1))=2$. The remaining terms have nonnegative
   weights. Below or at $y=M^{100}$ the cost is $O(L^{-3}\log^2 y)$,
   and above $z=\exp(L^{24})$ it is $O(L^{23}e^{-L})$. Both vanish.
   Bounding the middle weights above by $1/\ell$ gives Lemma 6 in the
   required lower-bound direction.

3. **Application to a growing family.** The close triple gives
   $D\le(2D_0)^3$ and coefficient bounds $6N^3W^3$ for $DP$ by minors.
   For $DP=AX^2+EX+F$, the two nonconstant coefficients after the
   substitution in (29) are $AD$ and $2A(t_0+a)+E$. One occurrence
   forces integrality of the constant. The secant bounds, $|h_a|\le L^4k^2$
   and $D_0,W=N^{o(1)}$ give height at most $N^5$ eventually, independent
   of the rational graph. Consequently $C=11$ works simultaneously for
   all irreducible quadratic discriminants. The reducible case has at
   most four possible inputs. In the remaining case common leading term
   and distinct values exclude proportionality, so all pairwise resultants
   are nonzero. Omitting the forbidden primes loses $O(k^3M/y)=o(1)$
   since $k\le M^{0.0485}$. Linear roots contribute $23\log L+O(1)$
   per polynomial before omissions. Thus (30) absorbs even the accumulated
   $O(k)$ error in Lemma 6.

   The even Bonferroni cutoff has $e\mu/j\le e/10$ beyond it. Its additive
   counting error has logarithm $O(\lambda^{0.97} L^{24}\log L)=o(\lambda)$
   even at scale $b$, since $\log\lambda\ge0.001(\log L)^2+o(1)$.
   After the record count, the remaining exponent $12k\log L$ dominates
   $\lambda^{0.95}$. The discarded long spacings cost at most $1+W/D_0$.
   This proves the strict graph bound with uniform constants.

4. **Concentration and residues.** The small-height replacement polynomial
   controls the vertical derivative even at multiple roots after taking
   the indicated derivative of order $a-1$. Vertical fibers cost at most
   $Y$ points. A single prime $\ell$ retains at least half the others
   because each derivative excludes only $O(Y^3)$ primes in a range with
   $\gg W^{0.90}/\lambda$ primes. In each smooth residue group, solving
   the vertical coordinate modulo $\ell^4$ uses a unit derivative. Both
   five-row determinants have valuation at least 10 but size at most
   $5!W^{8+o(1)}<\ell^{10}$. The second determinant excludes a genuine
   cubic. Large groups therefore use at most $Y$ graphs over $\mathbb Q(X)$
   in total. The small groups cost $O(Y^3W^{0.90})$. These bounds imply
   Lemma 8 at both scales.

   In the larger determinant, distinct bidegrees in a residue class of
   size $r$ cost at least $r^{3/2}/4-O(r)$ in valuation by counting pairs
   of sum at most $\lfloor\sqrt r/2\rfloor$. The first-dependence bound
   (36) makes restoration of singular samples cost $o(1)$ before Jensen.
   The resulting ratio is $O((Y^3\lambda+nY)/(n^{3/2}Y))=O(\lambda/Y)$.
   For (18), the primorial obstruction to a run of $\lceil4M\rceil$ gaps
   bounds the identical-gap probability by $O(M/|\mathcal T|)$.
   Nonzero differences cost at most $\log(BL^2)$ in prime log weights.

5. **Prime-dependent exceptions.** I checked whether the selected
   successful representative could bias the distribution used in (26).
   Retained short windows give mean heavy-point loss $O(Y^{-0.004})$.
   The incidence variance bound and mark loss give $O(Y^{1.34})$
   exceptional lines. The margin $0.97\cdot0.98-0.95=0.0006$ absorbs
   the relative overlap $O(mp^{-0.99})=o(1)$. Outside the exceptional
   translations in Lemma 5, one slope matches only $O(Y^{0.68})=o(m)$,
   so distinct-slope pairs determine the other two parameters. The
   resulting cover sizes are $O(Y^{0.89})$ and $O(Y^{1.79})$.

   The common draws cost $\exp(O(Y^{0.091}\log^2 Y))$ records, below
   $\exp((\log B)^{0.93})$ by a vanishing ratio. At a fixed prime the
   passing decision depends only on the record and fixed lines. The
   representative chooses the cover, while the probability law still
   uses the entire prime-independent class. Lemma 3 then yields savings
   $Y^{-1/200}$ and $Y^{-1/300}$. The failure probability for regular
   pairs is bounded by $p^3\exp(-cKm/p)=o(1)$ before averaging. Conversely
   the actual map passes with probability at least $1/92$ for every
   deficient prime. This proves Lemma 4. Protected hits make all $J$
   shifts disjoint, and $J/B=o(1/p)$ supplies Proposition 2.

6. **Entropy and consequence.** Earlier-state conditioning uses a fresh
   state from the same class against the fixed exceptional set. The
   largest residue probability for a prefix product $P$ is
   $O(ML^{1/16}/P)$, so partial summation of the prefix entropy inequalities
   yields the coefficient $9/109$. The bad-origin and exceptional-prime
   weights cost $o(\log L)$ by band uniformity. The actual state always
   survives, so conditioning the prior on survival gives the claimed
   lower bound on relative entropy. The same observation throughout each
   band permits the information chain rule.

   On the upper side the shift is bijective given its offsets. Enlarging
   the observation before changing the conditioning costs the second
   $H(F_t)$ in (14). The index coupling bounds each joint entropy change by
   $O((B/N)\log N)$ regardless of alphabet size. Divisibility of successive
   block lengths and the same coupling justify (15) and telescoping.
   The geometric entropy bound gives $(\log L)/16+O(1)$, incompatible
   with lower coefficient $801/10900>1/16$. Every error estimate is
   uniform in the proposed offending list. With $N=n-1$ the quotient
   exceeds $(1-1/n)^2(\log\log(n-1))^{1/16}$ for every sufficiently
   large $n$, proving divergence to positive infinity.

## Limits

This judgment uses the specified external theorem at statement depth as
given in the frozen extracts. It does not verify Alpöge's proof, the full
linked source, a formal replay, or the paper's original appeal to
[5, Theorem 1.1]. The grade concerns only this written argument with the
substitution and its stated consequence.
