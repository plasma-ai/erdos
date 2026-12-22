# Problem 336

Frozen on 22 December 2026 at 05:31:34 UTC. The line numbers identify
the two extracts as supplied for review. The contract is
`verification.md`, the supplied copy of `docs/verification.md`.
The proof is `derivation.md` in this directory.

## wiki/problems/additive_bases/E0336/_index.md (lines 24–33)

**Statement.** For $r\geq 2$ let $h(r)$ be the maximal finite $k$ such that
there exists a basis $A\subseteq \mathbb{N}$ of order $r$ (so every large
integer is the sum of at most $r$ integers from $A$) and exact order $k$ (so
every large integer is the sum of exactly $k$ integers from $A$).

Find the value of

$$
\lim_r \frac{h(r)}{r^2}.
$$

## wiki/problems/additive_bases/E0336/claims/2026_07_15_snyder.md (lines 31–40)

**Claim.** For $r\ge2$ let $h(r)$ be the largest finite exact order of an
asymptotic basis of order at most $r$. The development states that this
maximum is attained for every $r$ and that

$$
\lim_{r\to\infty}\frac{h(r)}{r^2}=\frac13,
$$

which would answer [[problems/additive_bases/E0336/_index|Problem 336]].

## Written scope

Examine derivation.md as an independent proposed proof of the mathematical
claim above. Its proposed location is
wiki/problems/additive_bases/E0336/claims/evidence/assets/whole_claim/derivation.md.
The source links identify provenance only. The report, archive and
published literature on bases supply no assumed mathematical result.
No formal verification, reconstruction of the source's endpoint analysis,
or validation of its code is in scope. Review the entire written argument,
including finiteness and attainment at each r, order at most r, the sharp
coefficient and the transfer between compact groups and integer bases.
Try to refute each deduction.

## Standard analysis inputs

In addition to elementary mathematics and ordinary measure and integration
theory the following textbook facts can be used at statement depth.

- Compact metrizable groups have a unique translation-invariant Borel
  probability, regular and positive on nonempty open sets. Translations
  are continuous in L¹. On compact metric spaces probability measures
  are sequentially compact for convergence on continuous functions.
- A conjugation-closed complex algebra of continuous functions containing
  constants and separating points on a compact Hausdorff space is uniformly
  dense in the continuous functions. Continuous functions are dense in L²
  for finite regular measures on compact metric spaces. Parseval holds for
  an orthonormal basis.
- A unitary operator V on a complex Hilbert space admits a projection-valued
  spectral measure E on the unit circle. For integer j its power V^j is the
  integral of z^j against E. Matrix coefficients integrate against finite
  complex measures given by the corresponding matrix coefficients of E.
  E of a singleton projects onto the eigenspace for that point.

No special additive-combinatorial theorem is assumed.
