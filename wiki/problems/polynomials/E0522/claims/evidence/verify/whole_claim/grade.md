---
name: problems/polynomials/E0522/claims/evidence/verify/whole_claim/grade
title: "Problem 522 — grade of the written review"
desc: |
  PASS on 22 December 2026 for the review of Chojecki's Theorem 1.1 and its
  application to Problem 522.
created: 2026-12-22T05:08:42Z
updated: 2026-12-22T05:08:42Z
---

# Problem 522 — grade of the written review

***

**PASS** for the **refutation-failed** verdict in [the review](report.md).

**Graded 2026-12-22 05:04:08 UTC.** Independent grader (GPT-6), in a fresh
context separate from both authorship and the independent reviewer (GPT-6).
I had no part in writing the proof or report. I used only the frozen
extraction, the review contract, the assigned sources and the report.
The reviewer records a separate fresh context, a charge to refute the
whole claim, unchanged inputs, allowed and actual reading, and no excluded
exposure. The supplied material contains no advocacy or competing verdict.
I find no independence defect.

## Subject and contract

The extraction frozen 2026-12-22 04:57:19 UTC gives the Statement in
`wiki/problems/polynomials/E0522/_index.md` and the Claim in
`wiki/problems/polynomials/E0522/claims/2026_04_20_chojecki.md`.
I checked Chojecki, *A strong law for the roots of random Littlewood
polynomials*,
[27 April 2026 revision](https://www.ulam.ai/research/erdos522-final.pdf),
pp. 1–10, including Theorem 1.1, against both and against the review.

The report preserves one infinite sequence of independent uniform signs,
every sufficiently large degree on one probability-one event, the random
error constant, multiplicities and the closed disk. It covers the ratio
and the answer separately. It gives explicit findings on all ten audit
items, seven canonical failure modes and twelve named patterns, three
independent derivations, concrete attacks and the premise boundary.
No native claim, pending dependency, computation or batch order enters.
The arguments and witnesses are in the report itself.

## Independent checks

- **Joint comparison.** The two complex covariances use the difference
  and the sum of the angles. Omitting the sum would miss conjugate pairs.
  For either angle doubled or either combination, the bad interval has
  normalized measure $n^{-1/2}/\pi$. Off their union the geometric sum
  bound follows from $|1-r^2e^{it}|\ge 2r|\sin(t/2)|$ and
  $r^{2(n+1)}=O(1)$. Each joint summand has length $\sqrt2\,b_k$ with
  $\sum b_k^3\le\max b_k=O(n^{-1/2})$. Matching covariance cancels the
  quadratic Taylor term, and the square root is Lipschitz on the resulting
  good spectral interval. The product test costs the square of the test
  norm. Subtracting the squared first moment leaves the asserted variance.
- **All degrees.** At $m=j^4$ the variance costs $m^{-0.44}$. Dividing by
  the squared thresholds gives $j^{-1.72}$ for the logarithm cutoff and
  $j^{-1.60}$ for the small disk, both summable. Over the block, shared
  signs and orthogonality give squared distance $O(m^{-1/2}+m^{-1/4})$
  from old and new coefficients respectively. The Lipschitz cost is
  $O(m^{0.01-1/8})$, smaller than either threshold. The displayed cutoff
  in the review keeps the rescaled logarithm bounded on each transition
  annulus, so the derivative bounds used here hold.
- **Logarithmic singularities.** I checked Nazarov, Nishry and Sodin,
  *Log-integrability of Rademacher Fourier series, with applications to
  random analytic functions*,
  [arXiv:1301.0529v1](https://arxiv.org/abs/1301.0529v1),
  pp. 1–3, §1.2, Corollary 1.2, at statement depth. The normalized finite
  series has product $L^2$ norm one. The bound $(Cp)^{6p}$ for $p\ge1$
  allows $p=2\lfloor\log n\rfloor$. Jensen and Markov give a tail at most
  $((2C)^{12}/(\log n)^8)^{\lfloor\log n\rfloor}$, eventually at most
  $n^{-2}$. A fixed angle can have a positive atom at zero, as the reviewer
  demonstrates. The product integral still controls the angular square
  integral. On the exceptional angular set of measure $O(m^{-0.02})$,
  Cauchy–Schwarz costs $O(m^{-0.01}\log^{10}n)=o(n^{-1/200})$.
  The three radii require only a finite intersection.
- **Boundary and rate.** Each root contributes $\max(v,\log|\alpha|)$
  to the circle mean at log radius $v$, up to the common leading term.
  At $v=0$ the right derivative counts boundary multiplicity. The example
  $(1-z)^2(1+z)$ has one-sided slopes 0 and 3, so subtracting the closed
  reciprocal count would fail. The paper uses only radii strictly below
  one for that count, and the report checks both secants directly.
  The curvature of $\log\sigma_n(e^v)$ is twice the weighted variance of
  $k$, at most $n^2/2$, and its slope at zero is $n/2$. For
  $u=-\log\rho_n\asymp n^{-401/400}$ the two errors $n^2u$ and
  $n^{-1/200}/u$ are each $O(n^{399/400})$. The resulting relative error
  is $O_\omega(n^{-1/400})$, proving the affirmative answer under the
  assigned convention.

The grade covers this written argument and its application only. It
does not certify the proof of the external corollary, a formal replay,
the earlier edition, another coupling across degrees or a distinct-root
interpretation.
