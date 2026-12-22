---
name: problems/polynomials/E1039/claims/evidence/verify/whole_claim/grade
title: "Problem 1039 — grade of the written proof review"
desc: |
  Grade for Problem 1039. The assessment covers the unrestricted asymptotic
  and the exact guarantee at a zero.
created: 2026-12-22T04:55:01Z
updated: 2026-12-22T04:55:01Z
---

# Problem 1039 — grade of the written proof review

***

**PASS.** I accept the **refutation-failed** verdict in the accompanying
[report](report.md) for the complete mathematical argument specified below.

**Independent grader (GPT-6).** Graded at 2026-12-22 04:53:32 UTC. I worked in a
fresh context, separate from the authors and the independent reviewer
(GPT-6). I took no part in developing the subject or writing the report.
My inputs were the frozen extraction, the supplied verification contract,
the permitted portions of the paper and the report. The reviewer records
the refutation charge, separation from authorship and prior use, the
unchanged extraction, the allowed and actual reading and the exclusions.
That account agrees with the supplied material. I found no evidence of
excluded exposure or influence on the choice of attacks.

## Subject and coverage

The freeze at 2026-12-22 04:37:38 UTC covers the Statement in
`wiki/problems/polynomials/E1039/_index.md` and the Claim in
`wiki/problems/polynomials/E1039/claims/2026_09_06_geng_qiu.md`.
I checked the report against Geng and Qiu,
[arXiv:2609.06461v1](https://arxiv.org/pdf/2609.06461v1), §§1–7,
conclusion and references. The scope includes the exact radius when a
zero must be the center, the asymptotic infimum over unrestricted centers,
the example giving sharpness, and the all-degree question.

The restatement preserves multiplicity, closed unit disk for the zeros,
monicity, every degree $n\ge1$, open disks in the strict sublevel set and
the order of the uniform quantifiers. The largest open disk exists since
distance to the complement has a positive maximum on $|z|\le2$ and
vanishes outside that compact disk. The argument requires no attainment
of the infimum over polynomials.

The ten checklist verdicts cover the applicable failure modes and give
grounds for the exclusions. The report independently reconstructs three
weak steps, exhibits a genuine obstruction to an attainment argument,
and checks how the proof avoids it. It also checks the product argument
and each consequence. This is one written proof with no computational
or batch reproduction requirement.

## Checks of deductions and applications

- **Product (§2).** The conjugate in the real inner product changes
  $\sum S_m h_m=n$ to its conjugate, leaving its value unchanged. The
  telescoping identity for each Blaschke factor preserves the norm,
  giving the denominator $1-\prod |v_j|^2$ in (2.2). With
  $v_j=\sqrt a\,u_j$ the derivative comparison integrates from zero
  to (2.1). In (2.4) choosing a boundary maximizer at each step
  suffices. The report's radial counterexample is valid and does not affect
  this use of maximum modulus. In (2.6) the two scales supply powers
  $A^{n(n-1)/2}$ and $A^{3n(n-1)/2}$ for $A=1+t$. After taking the
  square root the bound is $((1+t)^n-1)^n$. Failure at every zero gives
  a common $t<2^{1/n}-1$ by finiteness, contradicting a product at
  least one. For $z^n-1$ each zero has a radial level point exactly
  $2^{1/n}-1$ away. This proves restricted sharpness and
  the unrestricted lower bound $R_n\ge 2^{1/n}-1>(\log 2)/n$ for all $n$.
- **Uniform estimates (§§3–4).** The variance disk bounds the *sum* of
  squared-radius defects by $C^2/n$. Nonnegativity bounds each defect.
  The enlarged radius $q+\eta$ works even at $\rho=q$. Harnack gives a
  factor $1/2$ per $3q$ step. The two step counts leave nonnegative
  radius and radius at least $1/2$, respectively. Cauchy's estimate
  and $\lfloor n/(12C)\rfloor\ge2K$ give (3.9). Subtracting the first
  $K$ terms of $T=-zG'/n$ leaves a zero of order at least $m=K+1$.
  The half-plane estimate at $r=e^{-1/n}$ stays bounded since
  $(r/(1-b_n))^m\to e^{-1/(24C)}<1$. Radial integration costs $n/m$,
  bounded by $24C$. Thus the decay in (4.3) holds for every $a>1$
  with a common degree threshold depending only on $C$.
- **First limit (§5).** The scaled logarithms of the root radii lie
  in $[-\eta_n,0]$ with $\eta_n\to0$. Comparing distances to each such
  logarithm in the hyperbolic cosine factors proves both shifted bounds
  even at zero factors. The full-strip estimate (5.10)
  precedes passage to the limit and gives (5.6) there. The shifted
  comparison (5.4) squeezes the limit to exact modulus reflection.
  The normalized first root gives $F(0)=0$. The bound on the left
  passes pointwise with a constant independent of height. These facts
  supply all of Theorem 6.2's assumptions, including (5.6) implicit in
  the reference to Proposition 5.2 on p. 15.
- **Second limit (§6).** The positive line suprema of $|F-1|$ have
  convex logarithm by three-lines. Comparison with secants at both
  ends bounds every secant slope between $\delta$ and $1$. Fixed-length
  secants far to the left converge to the infimum of the slopes.
  I checked the report's example of nonattainment. Alignment requires
  two odd multiples of $\pi$ in irrational ratio. The odd coefficients
  of $(1+\sqrt2)^{2k+1}$ stay odd under multiplication by $3+2\sqrt2$,
  and conjugation shows that the phase errors tend to zero. Relative
  near-maximizers still give a limit with modulus one at zero. The
  exponential bound makes $e^{-\lambda w}H(w)$ constant. For each
  $r<\pi/2$ the translated tangent has negative real part bounded away
  from zero, so the linear term dominates the quadratic term on the
  whole closed disk.
- **Transfer and sharpness (§§5, 7 and conclusion).** Fix one such
  disk in $F$ before varying the degree. Its compact strict margin
  survives the substitution $n\log(1+w/n)=w+O(1/n)$ uniformly there.
  The physical map is then affine with scale $1/n$. A countersequence
  with scaled radii tending to $L<\pi/2$ fails for any fixed
  $L<r<\pi/2$. For the model, continuity fixes one root-of-unity
  rotation on each disk. The maximal boundary height $H_n$ satisfies
  $H_n^n=2\sin^{n+1}(\pi/(2(n+1)))$, as the derivative of the height
  raised to power $n$ has the sign of $\cos((n+1)\theta)$ in the
  positive half-lobe. Each disk has radius at most $H_n$ by vertical
  projection, and $nH_n\to\pi/2$. This squeezes both $nR_n$ and
  $n\rho(z^n-1)$ to $\pi/2$, without
  claiming finite-degree minimization.

## Premises and limits

I found no native premise, outstanding standing check or conditional
antecedent. I checked the six supplied analytic statements at statement
depth against the uses of Harnack, Cauchy, Schwarz, normal families,
the identity theorem and three-lines. The quotient argument supplies
the needed real-part estimate. The report also justifies maximum modulus.
The cited baseline argument is proved within §2.

The grade is confined to the supplied written mathematics. The historical
attribution agrees with p. 1 and reference [1] of this edition. I did
not check priority or the original references independently, compare with
a live checkout, or assess formalizations or the excluded discussion.
