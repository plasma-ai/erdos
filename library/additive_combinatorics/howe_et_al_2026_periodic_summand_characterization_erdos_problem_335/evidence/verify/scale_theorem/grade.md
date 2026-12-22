---
name: additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/evidence/verify/scale_theorem/grade
title: "Grade of the independent written review for Problem 335"
desc: |
  PASS for the findings on the printed proof and its replacement
  and for the application to the common scales in Problem 335.
created: 2026-12-22T05:43:51Z
updated: 2026-12-22T05:43:51Z
---

# Grade of the independent written review for Problem 335

***

Independent grader, GPT-6. Graded on 2026-12-22 at 05:08:50 UTC.
I graded `review.md` (independent reviewer, GPT-6, 2026-12-22 05:05 UTC)
against `../../assets/scale_theorem/subject.md`, frozen 2026-12-22 04:58:18 UTC,
and `docs/verification.md`. All short paths here refer to the supplied private
extraction.

- **I. PASS** for the review of Theorem 8.7. The verdict on the printed
  argument is **proof defective; statement unresolved** by that argument.
  The witness defeats the construction. It does not disprove the theorem.
  I separately checked the replacement proof in Part I and find it
  establishes the full frozen statement.
- **II. PASS** for **refutation-failed** on the scale selection, common
  starts and count limits, with the replacement proof in I and the stated
  external cyclic premises. The printed proof of 8.7 alone would leave
  this justification incomplete.

## Independence, contract and scope

I had a fresh grading context separate from authorship, proof construction
and review. I read only the two files defining the assignment and contract,
the report, and the specified material in `ackelsberg-richter.pdf`,
`tao-higher.pdf`, `335-overview.pdf` and `335-scales.md`. I found no
excluded advocacy or other verdict in the assignment. The reviewer records
the frozen reading, isolation, exclusions and absence of exposure. I found
no conflict with that account or undisclosed premise in the reasoning.

Both parts give the exact subjects, conventions, restatements, premise
boundaries and reading depth, three rederivations, a concrete strongest
attack, itemized checklist findings, verdicts and limits. The second
attack is in step 2 of Part II. Both checklists cover the ten governing
items, including the named failure modes and reasons for inapplicability.
The mathematical witnesses are retained in the report. No computation,
reproduction leg or native ledger dependency is involved. I checked I
before relying on it in II. The original problem and associated claim
paths identify the application. Neither supplies a theorem premise.

## I. Printed proof and replacement

I compared Definition 8.6 and Theorem 8.7 on printed pp. 54–55 of
arXiv:2604.12864v1 with the report, including the common index map on
p. 45, the prefix limits of §§7.4–7.5 and the three different tests
in (ii). The report retains every intermediate sequence.

**The decisive defect.** With $N=K^+=2^{s^2}$ and
$K^-=\lfloor N/\log N\rfloor$, the p. 56 scale divided by $N$ is
asymptotic to $(\log N)^{\lambda+\eta-1}$. Thus the ratio for
$(1/4,1)$ over $(1/2,0)$ tends to infinity, contradicting (8.14).
For each interior $\lambda$, half the proposed top block length exceeds
the entire prefix eventually. This persists on all subsequences and
prevents the use of the top model at (8.24).

The independent attacks on limits also work. Alternating constant shells
give zero residual yet no limiting structural energy. On the zero input,
indexing the permitted constant approximants by subsets of shell indices
makes the error oscillate for some parameter on every proposed common
subsequence. Lemma 7.12 needs actual pairings. Its strict-increase
interpretation also fails on the reported initial-segment example.
I checked the central-half example for (8.12) and (8.3). The long-window
average is $3/4$ and the short-window average is $1/2$. In the parity
example, the oscillating residual has long-window Fourier supremum
alternately $a$ and zero up to negligible ends. The fixed coarse/fine
pairing example gives $a^2$, defeating the unrestricted precision bound
in (8.23).

The order-one discussion correctly distinguishes the two pairing orders,
ratio separation from additive gaps and actual mean convergence from a
single threshold test. With the block-mean specialization and the slow
schedule stated in the report, the glued means are constant on almost
every required window. Finitely many overlapping windows cover a fixed
multiple, and averaging short subwindows bounds both residual averages.
This gives the comparison used for (8.26) with parameter $C^2$. For a
forbidden frequency distance $b$, $D=\lfloor H/C^2\rfloor$ gives
$Db<1/C$. The short mean has modulus at least $2/\pi$, the long one
less than $1/(2C)$. Their difference in modulus exceeds $1/C^2$ for
$C\ge4$. This corrects the direction of the printed inference. The
auxiliary scale remains a separate obligation.

**Finite input.** I checked the specialization of Tao's preliminary
text, §1.2.2, pp. 33–39. For the mean-zero residual a correlated
character yields a correlated level set since the excluded thresholds have
length $O(\eta)$ and the
integrand is bounded by one. The ramp and polynomial approximation give
complexity independent of interval length. Clipping approximants to
indicators before polynomial approximation controls products. Joining
the partition gains at least a constant times $\delta^2$ in squared
projection norm. Consequently Proposition 1.2.10 from the trivial
partition suffices. The projection preserves the mean and range and
is orthogonal to the residual. The bounded polynomial approximation
with mean error $\varepsilon^2/3$ has squared error at most
$\varepsilon^2$. Coefficient splitting preserves that polynomial.
No uniform atom count in the iteration index alone for arbitrary growth
functions in Theorem 1.2.11 is needed.

For a block of length $D$, zero extension gives the sum of squares of
pair-sum multiplicities $(2D^3+D)/3$ in the denominator of the fourth
power. For the numerator, Parseval gives the upper bound $D^3u^2$ on
unit-bounded input, and Cauchy–Schwarz gives the lower bound
$(Du)^4/(2D-1)$, with $u$ the normalized Fourier supremum. This
verifies the two inequalities used in the report and passage to zero
after averaging. The unavailable Tao–Vu comparison is unused.

**Replacement proof.** I checked the following points independently.

1. For $R=K^+/K^-\to\infty$, rational powers between the endpoints
   give separated lengths $T_q=o(N)$. Each fixed tiling exists on a
   tail. After the countable extraction, the last original shell
   occupies $1-o(1)$ of every retained prefix. Translates, products,
   pairings and all rational frequency thresholds require only countably
   many limits. Block orthogonality gives
   $E(r,i)=\langle g_{r,i},f\rangle$. For $q<r$ the uncovered fraction
   in a coarse block is $O(T_q/T_r)$, and for $q=r$ the tilings agree.
   The polynomial error costs $\varepsilon_i$ and the whole fine
   blocks cost $d_i\varepsilon_j$. Expanding the squared distance
   therefore gives (1) with the indicated sign. Taking $j$ to infinity
   first proves existence of $E(q)$ and monotonicity without a uniform
   bound on $d_i$.
2. Every monotone rational family has at most countably many open
   jumps. A common irrational cut exists for the energies and all
   frequency tests. At that cut (1) bounds the limsup of squared
   distances to later terms by a quantity tending to zero. Comparing
   two terms through a sufficiently late third proves the Cauchy
   assertion. The growing finite list in the gluing schedule controls
   both the norm and every fixed test pairing. Replacing the previous
   retained prefix changes a fixed test pairing by at most its sup
   norm times $N_{\rm prev}/N$. Thus the glued $g$ has actual limiting
   squared norm and pairing with $f$ both equal to $e_*$, and its mean
   equals that of $f$. This also verifies orthogonality.
3. For fixed $q<x<r$, both $R^x(\log R)^{\pm1}$ are asymptotically
   larger than $R^q$ and smaller than $R^r$. For each approximation the
   vanishing boundary proportion includes the possible last point of
   $n+[H]$. At $n$ itself every forbidden frequency distance is in
   $(1/T_r,1/T_q]$ eventually. The difference of the two limiting
   threshold proportions tends to zero at the cut. The union over
   integer vectors is finite for each real $C$. At $H'=H^-$, removing
   the two ends of each window costs $O(T_q/H')$ for fixed $q<x$.
   Replacing the fine residual costs at most the limiting root-mean-square
   norm of the difference, since each site occurs at most $H'$ times
   and $N-H'+1\sim N$. Taking $m$ large, then $q$ near the cut from
   below, then $j$ large controls that cost by (1). This proves (iii)
   for a genuine smaller scale. No further subsequence depending on
   $H$ is needed.

## II. Application

I checked (1.1)–(1.2) and (4.1)–(4.2) of hexagon:2611.00773v1 and
the five passages in `335-scales.md` against the hypotheses in
`../../assets/scale_theorem/subject.md`. Actual residue supports commute with
addition at each
modulus. Neither attainment of the infimum nor the subsequent
classification is used.

- Ordinary density gives uniform $o(N)$ prefix errors on each fixed
  enlargement by splitting off a finite initial range. A rational mesh
  and the lattice increment bound give locally uniform profile limits.
  Their residue mean is $td(E)$, so differentiation gives the asserted
  mean and bounds. The increasing compact cutoff yields $e=o(N)$.
  Then $\lceil\sqrt{N(1+e)}\rceil$ dominates $e$ and is $o(N)$.
  The nested ratios and increasing indices ensure a diagonal choice
  extendible to every earlier stage by geometric means. Restriction
  preserves the entire decomposition and auxiliary scale for each
  fixed ambient multiple. Prefix subtraction controls both endpoints.
- Theorem 9.1 alone leaves the possible dependence of exceptional starts
  on the external subset. Theorem 9.9 and (9.5) put the good starts and
  modulus first. With $Q=H$, deleting the possible endpoint $Q$ costs
  one input and only shrinks the actual target. Theorem 4.7 is uniform
  in the group and both sets. Choosing $\delta(\eta_k)\ge\delta_k$
  slowly makes the popular set for removal a subset of that in (9.5).
  The two error bounds add, as in §9.5. Trims can depend on the
  external window. The shifted target lies in $C-(a+n)$. For prefix
  augmentation every new nonactual modular sum lies below $J_k=o(H_k)$.
  Fixed representatives through a slowly growing cutoff restore exactly
  the actual supports, and each fixed modulus eventually divides $Q$.
  The two orientations need common starts, with possibly different moduli.
- Charging the previous prefix and intersecting both orientations still
  costs $o(N_k)$ for each fixed $L$. The summable thinning includes the
  zero floor cell. It gives eventual goodness almost everywhere, and
  translation and Fubini give the result at $t,u,t+u$. Exact subtraction
  at $(p-1)/N_k$ and $(p+Q-1)/N_k$ costs at most twice the scaled
  profile error divided by $Q$. A symmetric enclosing interval has
  bounded length ratio for each fixed offset allowance, giving the
  derivative at common Lebesgue points with normalization $M/Q$.
  This does not transfer goodness to shifted starts.

The cyclic statements on printed pp. 16–17, 62 and 70–73 remain
external premises, including the uniform exceptional-set conclusion of
9.9. The report checks the use in §9.5 without certifying the underlying
convolution or removal theorems. This grade covers the supplied written
material only. It does not verify extraction against external editions,
ordinary-clone availability, formal proofs, profile classification or
the full characterization in Problem 335.
