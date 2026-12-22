---
name: problems/analysis/E0514/claims/evidence/verify/whole_claim/report
title: "Problem 514 — Review of the universal comparison in the third question"
desc: |
  Review for Problem 514. The proof answers the third question. The comparison
  function is fixed before the entire function is chosen.
created: 2026-12-22T02:43:23Z
updated: 2026-12-22T02:43:23Z
---

# Problem 514 — Review of the universal comparison in the third question

***

## Subject and independence

An independent proof reviewer (GPT-6) examined the direct construction and
its application to the growth question on 2026-12-22 UTC. The subject was
frozen at 2026-12-22 02:31:48 UTC. The comparison is fixed before the entire
function. The argument and independent checks below are mathematical and
require no code or data.

The allowed and actual file inputs were the frozen `subject.md` and
`verification.md` for each of Problems 514 and 623. The second problem has no
role in this argument. For 514 the extraction contained these sections.

- `wiki/problems/analysis/E0514/_index.md`, lines 26–45, Statement and Formulation.
- `wiki/problems/analysis/E0514/claims/2026_04_28_oriike.md`, lines 44–63, Claim.
- `library/analysis/oriike_2026_negative_answer_universal_function_version_erdos/oriike_2026_negative_answer_universal_function_version_erdos.md`,
  lines 17–77 and 199–505, Oriike's revision of 10 May 2026, §1 and the
  supplied portions of §§3–8.

This was a fresh review with no part in the construction or prior assessment.
I used the supplied text unchanged, without access to author discussions,
earlier verdicts, working copies, search results or outside source files.
I received no excluded material.

## Restatement

Given any finite threshold $T_0$ and any positive, finite, nondecreasing
$\Phi$ on $[T_0,\infty)$ tending to infinity, one can choose an entire
nonpolynomial $f$ such that for every continuous
$\gamma:[0,\infty)\to\mathbb C$ with $|\gamma(t)|\to\infty$,

$$
\liminf_{t\to\infty}
\frac{|f(\gamma(t))|}{\Phi(M_f(|\gamma(t)|))}=0,
\qquad M_f(r)=\max_{|z|=r}|f(z)|.
$$

Thus for each $\eta>0$ and each starting time there is a later time in
the domain of the quotient with value at most $\eta$. No positive comparison
$\Psi$ tending to infinity, even without monotonicity, can give a ratio
tending to infinity along some escaping path for every such $f$. This includes
each fixed $T^\varepsilon$ for $\varepsilon>0$ on a positive tail.

## Weakest steps

1. **The two directions of the induction.** I tried to force incompatibility
   by taking $\Phi$ with arbitrarily long plateaus. Fix $r_n>n$ larger than
   every preceding radius. Write $A_n=A(X_n)$ with
   $A(x)=\min(\Phi(e^x/2),e^x/4)$. Both entries tend to infinity, so $X_n$
   can exceed $x_0$ and $n\log r_n+n$ while $A_n$ exceeds $2^{n+4}$ and
   every $2^{m+n+4}\exp(-a_m+\lambda_m r_n)$ for $m<n$. Now $\lambda_n$
   need only dominate
   $$
   \frac{X_n+n^2}{r_n-n},\qquad
   \frac{X_n+(n+k+4)\log 2-\log A_k}{r_n-r_k}\quad(k<n).
   $$
   All denominators are positive. Taking $a_n=\lambda_n r_n-X_n$ keeps
   the prescribed peak unchanged and enforces (3) and all inequalities
   for the new term at old radii. At $n=1$ only the first lower bound
   remains. Each ordered pair in (1) is settled at its larger index.

2. **The series and the actual quotient.** On $|z|\le R$ the tail $n>R$
   is bounded term by term by $\exp(-n^2)$, independently of $\lambda_n$.
   The partial sums are entire, so their locally uniform limit is entire.
   At radius $r_n$ the other terms have total modulus at most
   $2^{-n-4}(1-2^{-n})A_n\le 2^{-n-6}e^{X_n}$. In particular the stated
   $e^{X_n}/16$ bound holds even at the first index. At
   $z=(-1)^{n+1}r_n$ the selected term equals $e^{X_n}$ and all terms are
   positive real, giving an independent check against cancellation.
   Even the weaker half-peak bound implies
   $M_f(r_n)/r_n^d\ge e^n r_n^{n-d}/2\to\infty$ for each fixed degree $d$.
   On the closed semicircle where $(-1)^{n+1}\operatorname{Re}z\le0$ the
   selected term has modulus at most $1\le2^{-n-4}A_n$. Adding the rest
   and dividing by $\Phi(M_f(r_n))\ge\Phi(e^{X_n}/2)\ge A_n$ gives
   $2^{-n-3}$ as an upper bound on the ratio. The choice of $x_0$ places
   even the lower comparison argument in the domain.

3. **Loss of monotonicity in the corollary.** A comparison may have downward
   jumps arbitrarily far out. Restrict to a tail on which $\Psi\ge1$.
   Its tail infimum lies in $[1,\Psi(T)]$, increases weakly as the tail
   shrinks, and eventually exceeds any prescribed bound because the whole
   tail does. Attainment is unnecessary. With this infimum as $\Phi$, the
   quotient for $\Psi$ is bounded above by the one for $\Phi$. The same
   small values therefore disprove divergence for the original comparison.

## Strongest attack

A path might hit each preferred semicircle first, then retreat to much
smaller radii before changing sides. The intervening imaginary-axis crossing
need not have modulus at least $r_n$. For $r_n>|\gamma(0)|$, continuity and
escape give a nonempty closed set of hitting times with an attained minimum.
The first hit of $r_{n+1}$ must follow a hit of $r_n$. Boundedness on every
compact time interval forces these minima to tend to infinity. Consequently
any intervening crossing times tend to infinity, and escape forces their
moduli to do the same.

There is also a direct obstruction to any positive lower bound on a tail.
On the whole imaginary axis $|f(iy)|\le\sum_{n\ge1} e^{-n^2}$. The circle
maxima tend to infinity at all radii by the maximum modulus principle and
the peak bounds. Thus the quotient on the axis tends to zero. A tail with
a positive lower bound must eventually avoid the axis and stay in one open
half-plane by continuity. It still hits all sufficiently large circles, so
one parity gives the small semicircle estimate infinitely often. This
contradiction excludes the proposed escape, including paths with repeated
hits or nonmonotone modulus.

## Checklist

- **Quantifiers and scope.** All escaping paths for the same constructed
  $f$ are covered. No exceptional sets or density argument occur. The
  quotient is eventually defined and nonnegative, so arbitrarily small
  late values give precisely the asserted liminf and conversely.
- **Circularity.** No assumed growth path or termination claim. Each finite
  stage succeeds with the preceding parameters fixed.
- **Models and conventions.** The estimates apply to the actual entire
  sum and its circle maximum. No averaged model or change of path class
  enters. The envelope comparison has the required inequality direction.
- **Finite and statistical overreach.** Every pair of indices is covered
  by induction. No numerical sample, probability or averaging is used.
- **Uniformity.** The disk tail bound depends on $R$ only through its
  starting index. The axis bound is global. The semicircle constants are
  independent of path and angle. The radii and coefficients may depend on
  $\Phi$, and hitting times may depend on the path.
- **Extrema.** Circle maxima exist by compactness. The hitting minima and
  the potentially unattained comparison infimum are justified above.
  No zero of $f$ or attainment of the liminf is required.
- **Consequences and composition.** Theorem 1 supplies the obstruction for
  the envelope, which supplies Corollary 1 and its power case. No inference
  about the first two questions or a general comparison chosen after $f$
  is needed.
- **Computation.** Inapplicable. There are no finite searches, numerical
  enclosures, iteration limits or test harnesses.
- **Reproduction.** Inapplicable. No rerun, cached output or computational
  coverage claim supports the proof.
- **Source and verdict fidelity.** The frozen claim matches Theorem 1 and
  Corollary 1 in the supplied revision and the stated universal reading.
  No previous verifier's ruling was supplied or used.

## Premises

I checked the proof of Lemma 2, the direct proof of Theorem 1 and its
Corollary 1 in that order. The analytic inputs are compactness and continuity,
the intermediate value theorem, the summable uniform majorant test, the
holomorphic limit theorem on compact subsets and the maximum modulus
principle on disks. Their hypotheses are checked above. There is no
consumed local claim or dependency on the other review. Hayman's theorem,
the omitted selection argument and the related-work citations are unused
and unexamined. The review covers the extracted mathematics, without an
independent comparison to the underlying PDF or historical problem sources.

## Verdict

**refutation-failed** for the direct proof of Theorem 1, Corollary 1 and
the negative answer to the third question under the stated convention.
The review makes no finding on path length, the first question or the
alternative proof.
