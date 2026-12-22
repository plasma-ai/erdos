---
name: problems/diophantine_problems/E0124/claims/evidence/verify/whole_claim/report
title: "Problem 124 — independent review of the two written arguments"
desc: |
  Review of the two written arguments for Problem 124.
created: 2026-12-22T05:43:40Z
updated: 2026-12-22T05:43:40Z
---

# Problem 124 — independent review of the two written arguments

***

## Subject and independence

I reviewed the complete written claims as an independent mathematical reviewer (GPT-6). I was given a fresh context with a refutation charge. I did not construct, collaborate on, use in prior work or grade either argument. I examined the supplied text on 2026-12-22 through 05:09 UTC. The local freeze is **2026-12-22 04:52:30 UTC**.

The frozen extraction `subject.md` identifies these repository paths and sections.

- `wiki/problems/diophantine_problems/E0124/_index.md`, Statement and Statement (modified), including both questions.
- `wiki/problems/diophantine_problems/E0124/claims/2025_11_29_alexeev.md`, Claim, with the extraction's written deduction under Cutoff zero. The attribution to the 29 November 2025 formal source identifies the subject. The proof I assess is the written one.
- `wiki/problems/diophantine_problems/E0124/claims/2026_12_12_howe_huffman_kohlmeyer_kruer.md`, Claim, with Theorem 1, proof and Appendix A of *Sums of distinct powers after finite deletion*, 12 December 2026. I used `124.pdf` pp. 1–85, the edition identified in the extraction by [the external source snapshot](https://github.com/Ghuffy1/erdos-124/tree/aed32fe1e1c16954c178fa384f08855624f92984). Numbers of sections in this review refer to that paper unless specified.

The two questions use the modified denominator and independent row labels. I also tested what the literal denominator would mean. My derivations are below. My exact finite checks, all transcribed inputs, rerun instructions and failure tests are in the appendix to this review.

**Reading boundary.** The allowed set comprised the frozen extraction, `verification.md`, and the accompanying frozen source and table files. I read those two Markdown files, all designated pages of `124.pdf`, all the specified extracts of `corso.pdf`, `bugeaud.pdf`, `evertse.pdf`, `shmerkin.pdf` and `wu.pdf` (original page ranges below), and the two optional scripts `check-finite.py.txt` and `check-compare.py.txt` as text. I inspected the section structure, the transfer, slice and appendix tables and selected equation and proof passages of `tables.tex.txt` (the supplied Powers.tex through Appendix A). I used these passages to cross-check the PDF. The mathematical checks depend only on the PDF and the premises listed below. These source basenames designate the supplied copies. The extraction does not specify repository locations for the retained source files or a permanent copy of the combined written deduction. I have not assumed any such locations.

I read the frozen files in place, made no changes to them and saw no change to the subject. I did not access a live checkout, earlier reviews, private motivation, other approaches, external links or communications about the mathematics. I received no excluded content. I did not run third-party source code, build formal files or check any formal target. The alternate Elias route, introductory comparisons with other completeness results, source posting history and formal verification claims are excluded. The sole computation used in the verdict is my own checker. This is a mathematical review, with grading and any filing decisions left to a separate reviewer.

## Formulation and order

For a nonempty increasing list beginning at least at 3, induction gives \(d_i\ge i+2\). Hence \(r/(d_r-1)\le r/(r+1)<1\). Both literal questions are vacuous. The substantive questions use \(\sigma=\sum_i1/(d_i-1)\). An occurrence is a pair of row and exponent. Each occurrence is optional, and each sum uses finitely many occurrences. For example, \(3^2\) and \(9^1\) may both occur. Permitting an empty row is equivalent to allowing the coefficient of that row to vanish. Even under a nonempty definition of \(P\), choose \(d_i^k\) as an unused placeholder and give it coefficient zero.

I check the two written results independently, then their applications. Neither consumes the other or a native L-claim. There is no pending standing or circular acceptance order.

## A. Cutoff zero

### Restatement

For every finite list of integers \(d_i\ge2\), including repetitions, with \(\sigma\ge1\), **each** integer \(n\ge0\) is a sum of numbers, one for each row, with base-\(d_i\) digits only zero or one, possibly all zero. The first modified question restricts the bases and asks for less.

### Weakest steps and strongest attack

Let \(h_i\) count the labels offered so far in row \(i\). Exactly its first \(h_i\) exponents have been offered. The maximum possible sum from these labels is \(\sum_i(d_i^{h_i}-1)/(d_i-1)\). Before offering the smallest next value \(m\), the maximum is at least \((m-1)\sigma\). The old attainable interval and the one translated by \(m\) are adjacent or overlap as integer intervals. Their union reaches the new maximum. This starts at the empty word.

I tried to force a missing endpoint by equality, tied minima and exhaustion of the small labels. Two rows of base 3 have total \(3^h-1\) after both have reached exponent \(h\). The next interval starts exactly one past the old endpoint. Removing a repeated label here would change the proof. With separate labels the first offered copy suffices, and the invariant is stronger for the second. With one binary row equality works at every step. There is always a smallest next label among the finite rows and every step raises the maximum by at least one. At most \(n\) offers suffice for a target \(n\), including zero offers for zero. Grouping a chosen subset by row leaves distinct exponents within each row. No carrying across rows or uniqueness of the overall representation is required.

### Checklist verdicts

- **Quantifiers and scope — passes.** All \(n\ge0\), all permitted finite lists, including equality, ties, repetitions and base 2. No exceptional set.
- **Circularity — passes.** The induction is on the number of offers. Its continued availability and progress follow from the infinite geometric rows. It assumes neither termination of a search nor the conclusion.
- **Model and convention changes — passes.** The offered labels are actual powers. Grouping and omitting rows gives exactly the requested form. No classification by syntactic analogy, relaxation or averaged system is involved.
- **Finite and statistical overreach — passes.** No empirical or probabilistic inference. The finite examples above are attacks on the boundary.
- **Uniformity and inventories — passes.** The bound of \(n\) steps uses only finiteness of the list and positive integer weights. No infinite-list assertion.
- **Extrema — passes.** Taking every offered label attains the maximum. The minimum is taken over finitely many actual next labels. There is no sharpness claim.
- **Consequences and composition — passes.** Each subset yields allowed row digits. The stronger conclusion implies eventual coverage for distinct bases at least 3 without a gcd hypothesis.
- **Computation — inapplicable.** There is no numerical premise, finite certificate, bracket routine or test harness.
- **Reproduction — inapplicable.** No generator, cached result or rerun claim occurs in the written proof.
- **Source and verdict fidelity — passes for the written subject.** I checked the extracted claim against the proof and both formulations. No formal statement, source attribution beyond the extraction, or prior verifier ruling is certified.

### Premises and verdict

There are no external theorem dependencies beyond the finite geometric sum and integer interval arithmetic, and no native standing to check. The row definition is meaningful independently of either claim. **Verdict for the written cutoff-zero result and its application — refutation-failed.**

## B. Arbitrary finite deletion and positive cutoff

### Restatement

For each finite set \(D\subset\mathbb Z_{\ge3}\) with joint gcd one and \(\sum_{d\in D}(d-1)^{-1}\ge1\), and **each** finite set \(F\subset D\times\mathbb Z_{\ge0}\), there is a threshold \(N(D,F)\) such that every integer \(n\ge N(D,F)\) is the sum of a finite subset of the remaining labelled powers. This implies the second modified question for every fixed integer \(k\ge1\), with the threshold allowed to depend on \(k\). Conversely, use a cutoff greater than all exponents of the finite deletion, or 1 when it is empty. There is no simultaneous threshold over all deletions.

### Premises and external interfaces

I derived the dependencies from the proof including its final transfer. No native L-claim is consumed. None of the recurrences below assumes either completeness result. The external statements are ordinary literature premises. I checked the following interfaces against the supplied extracts, without assuming a full independent proof of the external papers.

- **Corso–Shmerkin, arXiv:2409.04608v1, pp. 1–7, 20–24, 37–39 — claims checked.** Definitions 1.1, 1.4 and 1.6–1.8 and Theorem 1.9 (pp. 2–5) concern a compact uniquely ergodic continuous system with contraction \(0<\lambda<1\) and an almost everywhere continuous Borel digit law of uniformly bounded support and cardinality. For \(Q>1\), exponential separation of words with multiplicity at \(\lambda^{Rn}\) along a subsequence almost everywhere and \(D<1+D_\pi\) for every hyperplane give integrated dimension \(\int\log\|\Delta\|_Q^Q/((Q-1)\log\lambda)\) and uniform finite-scale convergence. Proposition 3.2 (pp. 21–23) gives, also without unsaturation, a lower bound on the normalized negative log of the dyadic \(Q\)-sum by the spectrum at a fixed positive proper-rank projection minus arbitrary loss, uniformly over environments and nearby projections of that rank. Divide by \(Q-1\) for dimension. Section 3 verifies the hypotheses on the actual projected model, with inactive coordinates removed at the digit level. Theorem 5.4 (pp. 37–39) gives a minimum formula for the product setup there under (P1), (P2) and \(Z(\pi)\le k-1\) in rank \(k\). It is a model for the argument only. I do not use its separation lemma or infer joint rational independence. The rank notation inside the proof of Proposition 3.2 specializes to hyperplanes in places. A direct uniformity check for the ranks needed here appears below.
- **Bugeaud–Mignotte–Siksek, arXiv:math/0403046v1 as identified in the extraction, pp. 15–16, Theorem 9.4 — claim checked.** For nonzero \(\Lambda=\prod\alpha_i^{b_i}-1\) in a real field of degree \(D\), integer exponents of maximum absolute value \(B\), the stated lower bound on \(\log|\Lambda|\) is \(-1.4\,30^{l+3}l^{4.5}D^2(1+\log D)(1+\log B)\prod A_i\) for \(l\) entries, \(A_i\ge\max(Dh(\alpha_i),|\log\alpha_i|,0.16)\). All uses here have \(D=1\), at most three positive rationals, two fixed and the third of logarithmic height \(h\). Thus the loss is \(O((1+h)\log(2+B))\), including division by the varying rational. For \(0<|u|\le1\), \(0<|e^u-1|\le e|u|\) transfers the bound to a real log difference. This covers §§4–7, 9, 11–12, 20, 24–25 and 27. Equality must be ruled out separately when a third rational occurs. I checked those exclusions below. This extract starts at p. 15, so the edition identifier comes from the supplied manifest.
- **Evertse–Ferretti, arXiv:1008.2340v1, pp. 1–9, (1.3), (1.5)–(1.7), Theorem 1.2 — claims checked.** For \(n\ge2\), at each place in finite \(S\) take \(n\) independent forms from the coordinates and their sum, weights of local sum zero with \(\sum_v\max_i c_{iv}\le1\), and \(0<\delta\le1\). A vector outside the proper exceptional subspace with twisted height \(\le Q^{-\delta}\) requires \(1\le Q<n^{1/\delta}\) or membership in one of at most \(\lceil10^5 2^{2n}n^{10}\delta^{-2}\log(6n/\delta)\rceil\) intervals \([Q_i,Q_i^\omega)\), \(\omega=\delta^{-1}\log(6n)\). The exceptional subspace is given by disjoint zero subsums. In §§8–9 rational entries are integral outside \(S\), and the retained vector has no nonempty zero subsum. The theorem is applied separately to fixed rounded arrays.
- **Shmerkin, arXiv:2308.09846v3, pp. 1–4, Definition 1.1 and Theorem 1.2 — claim checked.** For discrete dyadic probabilities on the level-\(m\) grid in \([0,1)^l\), \(m=SL\), fix \(Q>1,\delta>0\), then large \(L\), sufficiently small positive tolerance \(\varepsilon\), then large \(S\). If \(\|\mu*\rho\|_Q\ge2^{-\varepsilon m}\|\mu\|_Q\), (A1)–(A4) give a uniform tree \(A\) retaining at least \(2^{-\delta m}\) of the norm, masses comparable within two, and projections to \((l-k_s)\)-planes meeting at most \(R_s2^{(\delta-k_s)L}\) child cells per parent. (B1), (B3), (B4) give a second set of mass at least \(2^{-\delta m}\) supported per parent on child cells meeting a \(k_s\)-plane. Section 13 uses exactly this order, with the moving tail first, no centering conclusion and no hypothesis of a uniquely ergodic tally process.
- **Wu, arXiv:2503.21923v2, pp. 1–5 and 15–19, Theorem 1.5, Definitions 4.1–4.3, Proposition 4.4 — claims checked.** A planar distribution of a probability on the unit square and a sampled point must be invariant and ergodic for the dyadic child restriction and rescaling map and adapted, i.e. conditional on the measure the point has that measure. All but countably many orthogonal line projections then have projected dimension \(\min(1,\dim Q)\). For each **fixed** line almost every measure and its projection are exact dimensional with the corresponding dimensions. Section 21 needs this fixed-line assertion after the component and root have been chosen. It does not use an assertion for all lines on one common full-measure set.
- **Affine degree and curve facts — statements checked as given in §§4.3 and 5.1, pp. 12 and 15.** For degree at most \(H\), intersecting an irreducible component properly with a hypersurface gives total resulting degree at most \(H\) times the old degree. Weight degree by \(H^{\dim}\) to obtain at most \(H^d\) components in affine dimension \(d\). Removing the zero last-coordinate locus cannot split an irreducible component. On the smooth complete model of a complex irreducible curve a nonconstant coordinate function has zero and pole divisors each of degree the degree of the corresponding function-field extension. A function with zero divisor is constant. A coordinate of a curve of degree \(\le2k\) gives extension degree \(\le2k\) when nonconstant. These applications need neither smoothness of the original affine model nor a claim that zeros counted only in the affine piece suffice. I did not inspect the underlying books.
- I use ordinary background results in their usual forms, including integer and ideal factorization, field norms, elementary divisors for integer lattices, compact group Haar measure and closed subgroups of a torus, ergodic decomposition, the pointwise and subadditive ergodic theorems, Borel–Cantelli, entropy identities, disintegration and weak compactness for tight probability laws on Polish spaces, and Fourier inversion and convolution. I did not treat introductory citations, the motivating versions of other estimates in §13 or the optional scripts as additional theorem premises.

### Deduction audit

#### Sections 2–3 and Appendix A

Each base has a unique primitive root by dividing its prime valuations by their gcd. A row of exponent \(e\) contributes at exactly the multiples of \(e\) in an LCM period. Keeping just some rows and adjoining the rest independently gives a modulus at most the kept one, on exactly the same terminal mesh after concatenation. The digit sums 0 and 1 have positive probability. In the special radix-9 law the weights \(1,1,3\) give all six sums, and the extra 27-row bits are at offsets 0 and 3 in the six base-3 steps. The prescribed zeros follow from symmetry or the finite geometric sum. Full support concerns individual bit assignments, including collisions. Comparing digits 0 and 1 in the square of the modulus gives the quadratic damping used later.

Splitting an expansion into two words bounds the longer sum of suprema by the product of the two shorter ones. For a single step the child index \(t\) has preimage cell \(\lfloor t/d\rfloor\) and output cell \(t\bmod N\). Hence the forward action in my checker is the matrix in §2.2, with the first step applied first. A terminal variable can be in any of the \(N\) cells. Summing over them instead of maximizing costs only a fixed factor independent of the number of periods. The positive vector bound yields the strict rate by the exact integer comparison in Appendix A. I checked the cosine envelopes and all finite inputs below.

For a minimum \(d\ge17\) move the negative-real-part vectors through angle \(-\pi\) to make a contiguous progression. The sum of their real parts is bounded by the length \(1/\sin(\pi/(2d))\). The cell supremum error tends to zero with the mesh for fixed \(d\). Also the mass from that primitive class is bounded by \(b/((b-1)(d-1))\) by the geometric tail. The monotone ratio \(\ln d/(d-1)\) and the three lower endpoints 32, 27, 17 give the stated factor 0.52. Below rate 0.085 the minimum is at least 128 and the factor 0.18 works. These inequalities cover arbitrarily many large roots, including absent small-root choices whose first selected powers are large. The finite mass estimate includes the entire omitted tail above 256. Failure of the strict rate entails a **strictly positive** remaining budget by strict lower bounds on every nonempty class. The exact six possibilities all contain one of the two triples. A retained triple has gcd one, satisfies the mass condition (respectively \(31/30\) and 1), and additional rows may be omitted. For the ordinary case the finite-sum power inequality gives \(1-s_b(p)\ge p(1-s_b(1))\) when \(p<1\). For the triples the worst higher-power sum is \(4125+3477+2403=10005\), strictly above 10000. A prime dividing all block radices would divide all original rows.

For §3 the least expansion base \(B_1\) gives rotation by \(\log B_1/\log B_i\) on the orbit closure and contraction \(1/B_1\). Every coordinate has uniform marginal, and the number of digits read is \(n\) or \(\lfloor n\beta_i+x_i\rfloor\). The digit map has only null cuts, is bounded and has finite support. Test separation for a fixed projection by a linear form nonzero on every active column. A distinct active word difference has at least one coefficient of magnitude \(\gg B_1^{-n}\) before the phase factors. The rational tangent subspace projects nontrivially to each circle, since its component has finite index and the circle marginal is full. Take a rational direction nonzero in every coordinate. Its exponential slopes and 0 are distinct by pairwise independence. On pieces between wraps a normalized difference has one of the first \(m\) derivatives, counting order zero, bounded away from zero by the inverse Vandermonde matrix. Bounded next derivatives give a bounded subdivision. Divided differences bound the sublevel length by \(O(\delta^{1/(m-1)})\). Haar averaging over translates of that segment and a union bound over exponentially many lists give summable failure probabilities for a sufficiently small exponential threshold. This includes repeated projected atoms by testing words **before** merging active images. Constant inactive digits have already been removed.

If the dimension were below the minimum in §3(5), projection down by one rank could reduce that minimum by at most one. Induction starting at rank zero then supplies strict unsaturation. Theorem 1.9 forces the sum of the active digit dimensions, since activity probabilities cancel the log-base conversion. The minimum is no larger by taking just the inactive columns in \(J\). For the normal to a line with no zero coordinate, every proper column subset stays independent. For a scalar projection with no zero coordinate all nonempty column subsets have rank one. These give the two different minima used in §§3.2 and 3.4.

I also checked finite-scale uniformity independently. Smooth the dyadic \(Q\)-sum as in §13.1, changing its normalized negative log only by \(O(1)\) before division by the level. At levels \(\lfloor n\log_2 B_1\rfloor\) the convolution split gives superadditivity up to a fixed constant by bounded overlap and Jensen. For a fixed projection choose one block length whose integrated quotient minus this constant per block is above the target with slack. The smoothed fixed-block quantity is uniformly continuous in the projection on the common support box, and continuous in the environment off a Haar-null set. Empirical averages of this bounded function converge uniformly in the initial phase, since any subsequential empirical limit is invariant and thus Haar, and its discontinuities are Haar-null. Average the superadditive bound over starting residues. This gives the same lower bound at all large levels, including bounded gaps, on a neighborhood of the projection. A finite subcover suffices. This avoids a global choice of smoothly varying dyadic coordinates.

A ball then costs a factor \(1-1/Q\) in converting the dimension bound to a mass exponent. Take \(Q\) arbitrarily large but fixed before passing to small scales. In §3.3 normalized block suprema define positive digit probabilities with maximum \(1/U_i\). Their product-cylinder mass times \(\prod U_i^{l_i}\) majorizes the Fourier product. The traversed cylinders lie within \(O(e^{-L})\) of boundedly many line segments, each meeting only boundedly many terminal cells in the preimage by one nonzero coordinate. The tube exponent cancels \(\sum t_i\) since that sum is below \(m-1\). For the triple spatial estimate the rank-one exponent reaches one, and the missing lower extension costs only \(O(a/b)\) in normalized length.

#### Sections 4–8

I checked the two different arithmetic horizons separately. In §4 write \(Z=\ln N\), \(U=mZ/\ln m\). Clearing each row of the determinant by a denominator to the \(B\) power and taking the field norm gives a nonzero determinant loss \(O(r(\ln r+LZ+Bm))\) in log units, with polynomial dependence on field degree and height constant. Substitution of \(z\) for \(q\) costs \(O(rL)\). The rank of the truncated array is at most \((L+1)(\lfloor LB/8\rfloor+1)<r/2\) for large \(A\). The tail starts at order at least \(LB/16\) for bounded \(z\), so the factorial beats \(\exp(-cLB\ln L)\). Since \(LB\ln L\gg A^2 U\) and \(LZ+Bm=O(AU)\), at least half the columns in each surviving determinant term incur more loss than the norm bound permits. The collinear reduction costs \(O(rLZ)\) instead because the slope is bounded below by a negative power of \(N\) from the two-log estimate. This is still within the same comparison. Translation by one actual point preserves the needed approximation after division, and the added identity is now genuine.

Vanishing on triple sums gives four nested nonempty zero sets of dimensions starting at most two, so one consecutive pair has equal dimension. Translates of a maximal component are components, with at most \((L+B)^3\) choices. The differences mapping to one component stabilize it. Distinct approximants have distinct moduli by polynomial separation and the much smaller error. For a nontrivial difference \((v,c)\), vanishing at \((jv,c^j)\) forces each coefficient polynomial to vanish by removing successive largest-modulus terms. Two independent directions would stabilize the whole group. The surviving line therefore has enough points for the two-dimensional version, which loses only \((L+B)^2\) more and precludes even one nontrivial stabilizer difference. This yields the explicit fifth-power component bound needed again in §25.

Equal carry records force initial error differences to shrink by the reciprocal of a product of radices. In §§5–6 this makes equal exponent sums give small integer polynomials at a common offset. The substitution \(U=t,V=t^{2k+1}\) separates monomials of the relevant degrees. Two coprime selected factors yield small nonzero resultants by the adjugate identity, or an impossible nonzero small constant. Nearby roots for the two coordinates need only approximate the offsets for §4. For one selected curve, intersect along a line where the leading homogeneous part is nonzero to obtain a nearby complex point. The same slope has nonzero leading part on each component. Avoid finitely many intersections with the forbidden coordinate lines by an integer intercept of size \(O(k(N+1))\). The common point used to evaluate all constant quotients is algebraic of bounded degree with controlled height. This argument never requires the nearby point itself to be algebraic.

On that curve, divisors of the ratios have \(O(k)\) support and coefficients. Equal exponent sums imply equal divisor sums. After fixing the frequent coordinates at most \(h\eta |D|^2\) ordered pairs have intersecting supports. Coloring the remaining coordinates and applying Chebyshev simultaneously with the stated \(\eta\) gives growth of the \(k\)-fold sumset. Restriction to colors is injective on the chosen products even with a zero vector. Thus at most \(\exp(2Z/k+O(k^2\ln k))\) distinct divisors occur. Equal divisors force constant quotients. If all polynomial identities are formal, the two axis-parallel restrictions force equal initial integers in turn. The loss is incurred at most twice. In the varying-\(k\) use, factor and resultant degrees, log heights divided by \(m\), inverse accuracy losses and norms each grow polynomially in \(k\), including inversion by the bounded-degree norm. The determinant can take \(A\) and then the precision constant to be fixed powers of \(k\). For \(k=\lceil Z^\alpha\rceil\) with small fixed \(\alpha\), \(k^2\ln k=o(Z/k)\), \(\ln(L+B)=o(Z/k)\) over the prescribed range, and the retained \(\exp(10Z/k)\) points suffice. There is no need for a hidden exponent growing with \(1/\alpha\).

Disjoint windows convert these multiplicity bounds to cost bounds because a nonzero transition uses one of two neighboring errors of definite size. Writing \(x_s=\ln m_s\), a step is at most \(\ln(C k^{C_2} Z/x_s)\). Integrating its reciprocal divided by \(x_s\) gives a lower bound for \(\sum1/x_s\) diverging in §5, and tending at least to \(\ln((1+C_2\alpha)/((C_2+4)\alpha))\) in §6. Thus any required fixed tolerance can be met by reducing \(\alpha\). The ordered placement cost per recorded nonzero is \(O(x_s)\) uniformly for small \(\alpha\). The union over \(O(Z)\) windows fits the extra \(Z/k\). On the shorter \(O(Z)\) horizon the complete record including bounded initial states determines the ratio to polynomially adequate precision, losing only \(O(Z^{1-2\alpha}\ln Z)=o(Z/k)\).

Section 7 needs an actual common zero, a stronger conclusion. For two resultants, increasing root precision after fixing the degree and height bounds forces every small algebraic polynomial value to vanish by its norm. For a shared factor one rationally perturbs the base point before the line intersection. This gives a common bounded-degree field for all approximants. For products of its numbers with polynomial heights, small prime ideal valuations can be fixed at \(N^{o(1)}\) cost. There are \(O(\log N/\log\log N)\) remaining occurrences per number. A choice of signs on those primes loses only \(N^{o(1)}\) and prevents cancellation. Distributing occurrences among fixed \(k\) factors costs \(N^{o(1)}\). Given one ideal, grouping the logs of embedding sizes into unit bins costs at most polylogarithmically many choices, then each quotient is a unit with all conjugates bounded by two. Bounded degree bounds the possible monic polynomials independently of the field. Consequently \(O_k(N^2)\) exponent-sum pairs permit at most \(N^{2/k+o(1)}\) records of the prescribed common type. For rational approximants the denominator product alone forces the identities if \(K_1>2k+3\). Binomial placement on windows growing by \(K_1\) with thresholds \(\lambda\log N/(i+1)\) costs \(O(\lambda(1+\log K_1+\log(1/\lambda))\log N)\). The harmonic sum can then exceed any fixed cost. The number of windows is fixed before \(N\) grows. Ratios between starts cancel the original multipliers.

For §§8–9 I tried forcing the expanded total to vanish exactly, which would invalidate the approximate-subsum use of the height theorem. Relative exponent differences give
\(\rho=a^{\Delta_a}b^{-\Delta_b}\) with height \(\gg r\) by a nonzero prime-valuation slope. In the two products the two leading terms have size \(\asymp e^{2m}\), the remainder \(O(e^m)\), and the total \(O(e^{2m-3r})\). A zero subsum cannot contain just one leading term. The total log norm on \(S\) of any subcollection is at most \(2(K+1)^2(2m+O(1))\le\gamma r\), while the ratio of the leaders has height at least \(3\gamma r\). In the approximate case remove all zero subsums and replace the first form at infinity by the total. In the exact case take a minimal vanishing subcollection containing the leaders. It has at least three terms by their ratio height. Remove one term as a coordinate and express it as minus the total. At each place omit the largest term from the forms, subtracting at least \(3\gamma r\) across the places by projective height. The remaining forms are independent, and the coordinate vector has no zero subsum in both cases.

Rounding the log bounds upward loses at most \(\beta/2\) in their sum. After subtracting their local means and dividing by \(M=4(B+1)|S|\), the local weight sums vanish and the sum of maxima is at most one. At \(Q=e^{Mr}\) the twisted height is at most \(Q^{-\beta/(2nM)}\). The exceptional subspace cannot contain the vector. Counting rounded arrays and taking logarithms of the theorem's intervals costs at most \(\exp(O(n\log(2n)))\) dyadic distance levels. Grouping each short cluster by its last denominator changes its coefficient to an integer \(O(e^{\eta r})\), the same allowed size as the initial state. This is why the bound still works for arbitrarily many transitions in each of at most \(K\) short intervals.

#### Sections 9–12

An alleged failure of the single-child rule for two non-dense pairs of paths would supply two differences separated in starting time by \(r\in[L/4,L)\). Each difference carry forces a constituent mark on one of its neighboring sites. Extending each marked cell to the right by one maximum log radix gives intervals of length at most \(\eta r\), fewer than \(K\) per difference. Both tested windows fit within the fivefold extension. Excluding both relevant distance levels in §9.1.1 rules this out, leaving diameter at most \(L/4\), which fits a half-open child of length \(L/2\). The child is determined from admissible starts, without transmitting the actual path. For light grid cells the two paths give difference cost at most \(4c_2 A/\log A\). A carry-free pair of relative windows \([m,Bm]\) would approximate the quotient of row ratios to \(O(e^{-Bm})\) by height \(\exp(O(m))\). Equality fails by the linear height in the distance, and the nonzero case fails for \(B=C\log(2+R)\) by the varying-height bound. Counting disjoint windows gives \(\min(r,D)\le\exp(C(q+1)\log\log(3+R))\). Thus within the \(2^{8A}\) parent, light possibilities lie in at most two adjacent \(2^A\) grid cells, shared over all negative nodes.

At most \(O(1+T\log A/A)\) heavy cells occur by bounded overlap. Each meets at most two disjoint retained leaves of length at least the cell size, even after shifts. The next list has size at most twice the parent count plus four times the heavy count. Across bands of ratio eight this gives the cube-root term. Dense decisions at level \(n\) cost at most \(O((m_{n-d_K}-m_n)/K)\) by disjointness and bounded overlap of enlarged nodes. A fixed decrement is used at \(O(\log\log j)\) nearby levels. Even including the extra \(\log\log A\) coding factor, its coefficient tends to zero. The binary forest needs only its branching ends, compressed lengths and exceptional unary choices. A departure from the boundary default leaves a nondecreasing physical gap, so only boundedly many such departures occur on a chain. The product code for dense positions of probability \((\log A)^{-4}\) costs a summable \(T/(\log A)^3\) term. Exceptional levels number \(A^{o(1)}\) for the chosen \(K\), and a retained nonboundary decision requires a genuine heavy payment. This bounds the constant overhead at large bands. These counts justify §9(1)–(2) without sending a list of all marked locations.

For §10, condition first on cost ceiling and the scale code. Between listed intervals, equal starting bins imply at most boundedly many final bins because differences cannot begin there. On the listed intervals use the crude entropy bound obtained at one fixed code parameter. Its overhead at the varying parameter is \(O((1+A^{2/5})\log A/A)\) per unit of cost. This gives (2)–(3) with the retained cost coefficient independent of the varying parameter. One terminal bin has boundedly many rounding patterns since every threshold in a row belongs to the half-reciprocal lattice of the last weight. The delicate random-support extraction is rederived under Weakest steps below.

For §11, in a starting arc the angles below one quarter of the annular minimum cost fit in a single shorter arc by taking a difference. The other angles pay from the spare exponent, and summing over intermediate cells costs the shorter-window \(V_b\). The single low-cost arc retains coefficient one. Using §7 first at length \(C\ln N\) makes \(\ln M_a=O(1+N^\delta)\) for arbitrary fixed \(\delta>0\). On the next pass use intermediate exponents and \(\delta=1/3\). At the good short starts the ratio increment is \(\le\exp(-c Z^{1-2\alpha})\) above one. This is summable even across \(h=\lfloor\exp(Z^{1-3\alpha})\rfloor\) steps. Windows hitting a short exception, including end effects, cost at most \(\exp(2Z/k)\) exceptional starts. Group the longer tests by unit cost and use the §6 count with \(\eta<c/4\). This yields the preliminary \(F(N)=C\exp((\ln(2+N))^{1-c_1})\), not yet the final logarithmic estimate.

To remove the larger loss, the reference prefix uses boundaries at a rational zero \(\zeta\), so each fine bin sees a bounded number of prefixes. A string of \(m_0\) future zero carries puts the current phase within \(A^{-m_0}/2\) of its nearest integer. Thus shifted transitions are deterministic off a fixed enlargement of the support. The log-sum inequality on a conditioned starting prefix gives the bound by expected loss plus \(F\). The running-maximum increment measure \(\xi\) is supported there and dominated by a constant times the site count. In a source block of length \(L=2^m\) with \(m\) near \(\sqrt n\), a failed contraction on equal prefix and future carries would give a difference between \(e^{-s-2L}\) and \(O(e^{-s})\). At future time \(s+5L\) both initial integers are positive, of size at most \(O(e^{5L})\), known to error \(O(e^{5L-C_2nL})\). Two failures further than \(C_5L\) apart contradict height in the equality case or the varying-height logarithm bound with log height \(O(L)\) and exponent size \(O(2^n)\). Only one bounded cluster is lost. On a good fiber, differing prefixes force a crossing of a rational zero, with modulus \(O(e^{-L})\) throughout the fiber. The \(O(1)\) entropy there is paid by \(O(1/L)\) times the loss. This gives \(\xi(I)\le C_3 S(W_I)\) with **no additive constant per block**.

Writing \(\mu=\xi+S\), blocks with \(\xi(I)<\delta\mu(I^*)\) cost at most \(3\delta\mu(J)\) per scale. Otherwise the outer ball has an additional disjoint \(S\)-mass at least \((\delta/C_3)\) times the inner mass, and the inner mass lies between 1 and \(\delta^{-1}F(L)\). Separating the scales by \(O(\log n)\) levels makes these gains telescope. Dividing the maximum visit count \(O(1+\delta^{-1}(n^{(1-c)/2}+\log(1/\delta)))\) by \(\gg\sqrt n/\log n\) gives \(O(n^{-c/5})\) with \(\delta=n^{-c/5}\). Each recursion retains at most two pieces of length \(2^{3\sqrt n}\). Disjointness within each generation and geometric growth of the discarded fractions towards the stopping level give any desired total \(\epsilon|S|\). At most \(O(1+(\ln\ln(10+N))^2)\) final pieces remain. Applying §10 first at small tolerance and only then choosing the fixed-list tolerance absorbs its list-size constant. Entropy minus expected loss on weights proportional to cell suprema leaves a geometric tail in the cost and \(\ln V_q=O(1+(\ln(2+N))^{2/5})\).

For §12, deleting or trimming finitely many boundary blocks loses a bounded amount in the phase cost and a bounded arc-cover factor. The spare \(1-q\) power gives exponential damping. For a short length \(h\), low-cost records determine the first weight ratio to \(O(e^{-h})\). In an interval of \(e^{\beta h}\) starts the pairwise separation is larger for small \(\beta\). Binomial placement then gives exponentially small relative frequency when the cost coefficient is small. Averaging by \(\lfloor v-j\rfloor\) costs at most unit length per start. This proves a summable tail to \(h_0=\lfloor\ln N/(2\beta)\rfloor\), and the same test beats the count to \(h_1=\lceil\exp(Z^{1-\alpha/2})\rceil\). For longer intervals a carry-free window in **all** rows would give positive rational approximants of log numerator height \(O(m)\) and denominators powers of the respective radices. Two different approximants contradict the logarithm bound with exponent size \(O(N)\) at expansion factor \(C Z\). Equal approximants have denominator dividing the joint gcd of those powers, hence are integers, impossible in the annulus with \(|\theta|\le1/2\). The resulting minimum cost \(\gg\ln h_1/\ln Z\) dominates both \(Z^{1-\alpha}\) and \(Z^{2/5}\). Summing §6's count against the remaining damping proves the absolute tail without assuming pairwise coprimality.

#### Sections 13–16

In §13, grouping prefix masses in level-\(n\) cells gives \(a_{n+m}\ge a_n+a_m\circ T^n-O(1)\) by Jensen for translates within each cell and bounded overlap across cells. This works for projections with a uniform additive constant. The subadditive theorem applied to \(C-a_n\) gives the limits. Smoothing by a continuous neighborhood kernel changes the log sum by \(O(1)\) by bounded overlap and Hölder. Integrals of fixed-block quotients with the additive constant subtracted thus give lower semicontinuity in projection. A compact subcover and Birkhoff averaged over starting residues give simultaneous lower bounds for large lengths. No power of the environment transformation is assumed ergodic. A bad length-\(L\) block forces bad stronger tests throughout a short positive fraction of its initial positions by superadditivity. The disjoint short pieces and Birkhoff on \([n,Rn)\) therefore bound the fraction of irregular sampled blocks. The moving-segment limit follows from the upper bound by splitting at \(n\) and the lower bound by fixed-block averaging.

To test the flattening step, suppose a convolution with \(a_m(\rho)\ge\sigma m\) gains arbitrarily little. Rounding \(m\) down to a multiple of \(L\) and discretizing after a fixed similarity cost \(O(L)\). Choose \(b\) after the inverse theorem's tolerance so that a violating ratio qualifies. Hölder on its second set yields \(\log_2|B|\ge(\sigma-Q'\delta)m-O(L)\). Covering the child planes gives \(\log_2 |B|\le L\sum k_s+O(S)\). At least \(\sigma S/(4l)\) levels are both regular and have \(k_s\ge1\). Extending the projected plane by \(k_s-1\) dimensions on one parent costs at most \(O(2^{(k_s-1)L})\). Thus the projected cover has \(O(2^{(\delta-1)L}R_s)\) cells. Enlarged prefix cubes nest in the required sense because the tail beyond the fixed extra \(c\) positions moves by less than a quarter parent width. At regular levels the projected mass bound for occupied children sums to at most
\[
 C w(I) R_s^{1-1/Q} 2^{-(1-1/Q)(D+3a-\delta)L}.
\]
Taking the smaller half of child weights cancels \(R_s\) upon summing \(Q\)-powers. The gain \(2a\) in the exponent on these levels beats the \(O_l(\delta)\) irregular loss, the inverse theorem norm loss and the \(O(1/L)\) pruning cost. Indeed at least \(2^{-S}|A|\) terminal points survive by uniform branching, with masses comparable within two. The resulting contradiction proves (8). Splitting the full prefix into coarse cells now shows that cells with conditional fine entropy at least \(\sigma m\) contribute exponentially too little to the full \(Q\)-sum. The other cells must carry coarse \(Q\)-mass at least \(2^{-(Q-1)Dn-o(n)}\), giving the lower bound on the fine \(Q\)-sum with \(\sigma m\) loss. The opposite bound is monotonicity. A countable \(\sigma\downarrow0\) suffices.

In §14 conditioning on deleted columns preserves the normalized tally bound, since summing over the target tally just shifts the remaining tally. Pivot bits give the factor \(r+2\). With \(r+2\) distinct spanning columns the four end tallies have multiplicity one and the others at most two. With \(r+3\) in ranks 3 and 4 the pair and complementary pair tallies are at most \(\lfloor n/2\rfloor\) by disjointness, giving \(14/4\) and \(18/4\). With exactly \(r+2\), absence of a pair collision saves two units. Otherwise four distinct columns give the unique relation, including in characteristic two, and one column has three copies since \(14>2(r+2)\). My binary convolutions below check that case and every independent multiplicity partition. Section 15's two reserved columns give the convolution majorant with \(c_r=2^{-1-r}C_r\). For \(r=14,15\) the mass list with endpoint weights 4 has total 21 and its convolution with the two-bit law is at least one before normalization. The numerical comparison is in the checker.

For the sixteen-copy law I attacked the possibility that orientations are chosen after the phases, including the limiting base-4 endpoint. The compact parity and fixed-\(\xi\) representation keeps the one-sided limit without an ambiguous activation cut. The other circles have irrational translation and null cuts. For each candidate matrix tuple use its tilted tally law. A uniform block mixture dominates the best likelihood by \(1/|\mathcal A|\). Geometric averaging over block residues and mixing over all lengths costs \((n/\ell)\log_2|\mathcal A|+\log_2 n\) in the log ratio, with one common independent two-bit convolution. A subsequential empirical limit of nearly extremal paths is invariant and valid almost surely. Fixed-length likelihood sums and smoothed entropies pass to it by continuity away from null cuts and uniformly bounded tails. Taking block lengths to infinity gives the averaged best ergodic likelihood and a lower bound on the normalized negative log of ball mass of \((1-1/Q)\) times the averaged projected exponent.

A lowest-rank violation of \(b(\rho)+D_\rho(P)\ge r\) forces the strict hyperplane inequalities in §13. The fine-cell bound then gives \(D_\rho(P)\) at least the minimum mean negative log of the conditional digit bound over a finite matrix list. For a minimizing tuple, adding its likelihood term pays at least \(-\log_2 c_r\) per active site. The mean number of active sites is \(\log_3 2+1/2+\log_{d_*}2>1.4871\) by the two circle marginals and flipping parity. This contradicts the violation. The \(15/Q\) loss can be sent to zero after taking the limsup. The underlying fine-cell separation and lattice step are detailed below.

In §16 the homogeneous capacity before any weight is at least that weight. Starting with a small real pad, propagating by interval overlaps, then sending the pad to zero by compactness gives the whole interval of sums. Every finite prescription has positive probability, so this is the support even with dependent bits inside a block. In the ordinary case §3 bounds the integral of the \(p\)-th power on a dyadic frequency range by \(R^{o(1)}\). Large modulus would leave only \(O(\kappa\ln R)\) nonzero carries. At most \(O(R^{1/2})\) records then specify the top two starts' ratio to \(O(R^{-1})\). Pairwise Haar uniformity gives a bounded density and summable exceptional probabilities over dyadic \(R\). The spare power \(1-p\) gives an integrable transform.

For the triples, I tried making all candidate windows resonant. In §16.4, equal carries give state-difference pairs with determinant \(O(2^{(2-k)s})<1\), hence one primitive direction. In a good window its height is at least \(2^{s-\eta h}\), giving \(O(2^{\eta h})\) multiples. Low cost yields a short record on one of the finite list of windows by the harmonic threshold argument. If the first list has a bad rational of small height at \(s\), transport it by \(3^i/4^j\) to each start \(t\) on the second list. Cancellation divides the original numerator times denominator by coprimality. The reduced height is at least \(2^{t-3s-O(1)}\), larger than the bad threshold for the new \(h=\lceil10s/\eta\rceil\). A distinct bad rational would be \(\gg2^{-2t+\eta h}\) away, contradicting the transported and new errors \(O(2^{-2t})\) by the chosen \(k_*\). This bounds the low-cost cover by \(O(2^{2\eta h})\) intervals. The \(q\)-bound on remaining factors and damping on the high-cost part give the two-copy interval bound \(X^\epsilon/Y\).

Complementing negative words makes the signed scalar constraint a tally constraint. The projection costs \((X/Y)^{15}2^{o(h)}\) and the two independent words supply \(X^{\epsilon/2}/Y\), giving §16(5). The squared-sinc majorant and conditioning on upper words introduce \(B^{16}\) in (6). Spatial truncation leaves a Schwartz tail. Hölder at \(16/15,16\) cancels the \(X\) powers since \(X^{-15/16}X^{-1/16}(X/Y)=1/Y\). Typical Haar phases give positive linear cost on all \(h\in[\delta L,L]\) after translation by \(2^L\) by the same pairwise record estimate and a union over lengths. Choosing \(\epsilon\) before \(C,R,\delta\) leaves exponential decay dominating the uniform \(2^{o(L)}\) upper-word loss. The telescoping smooth frequency decomposition thus converges uniformly to a continuous density. Applying the same estimate to the differentiated test and splitting at the reciprocal distance gives the stated weaker Hölder exponents.


#### Sections 17–21

The continuous densities can be chosen measurably by taking uniform limits of smooth approximants on a common compact domain. A cut can split at most one block per class. Over finitely many splits of each finite block, the ratio of a joint bit marginal to the product of the corresponding marginals has a strictly positive minimum. Multiplication gives the comparison of §17(1) as measures and hence pointwise by continuity, simultaneously for countably many dyadic cuts on a full-measure set. This is essential when the digit law does not factor over individual labels.

Without ergodicity of the dyadic map, apply Birkhoff to the increasing sets of phases with a positive interval of length \(1/l\). Conditional expectations tend to one, so almost every phase has some fixed such length recurring at positive density. Each representation then puts a gap of that relative size near a given zero using the upper word. A maximal \(3Br\)-separated subset gives disjoint \(Br\)-neighborhoods and a \(4Br\) cover, so the neighborhood measure shrinks by at least a fixed fraction \(c_u/(16B)\) at each suitably spaced good scale. Linearly many contractions give upper box dimension strictly less than one, hence Hausdorff dimension strictly less than one. At equality the event \(F_u(y)<e^n/n^2\) somewhere in \([e^n,e^{n+1}]\) forces next powers of two independent classes within relative \(O(n^{-2})\). There are boundedly many candidates per row, with bounded joint phase density. Summability, absence of exact cross-class ties and finite minima on compact ranges give \(m(u)>0\). For strict mass the deterministic linear bound suffices.

For \(1<\sigma<2\) a positive rational tangent direction exists because the flow vector is strictly positive in a rational subspace. Pairwise irrational log ratios give distinct class rates. At alignment, exchange the two extreme-rate unit bits. After centering rates at their midrange the derivative difference from the units is at least the rate range, and any opposite lower contribution is at most half that range times \(S<2\). The available target width is at least \(\sigma-\rho-2\delta>1+\rho\), so adding the other unit bits gives the full interval with edge \(E\). For a subsequent aligned frontier \(z>1\), the preceding nonnegative-exponent capacity \(C(z)\) is an integer greater than \(z-1\). Only \(C(z)=z\) can leave a gap. Then \(2L_0+M_0>1\). A composite with at least two prime factors and not a proper power violates this at 6 directly or by \(2/9+3/4<1\). For a proper power with at least two prime factors the root is at least 6. Residues rule out a power of 2 or 3 immediately after such a square. For odd prime exponent the quotient by \(b+1\) is odd and can be a power of three only for exponent three, when its 3-adic valuation is one and its size exceeds three. The remaining mass bound \(2(6/25)+5/16<1\) excludes this case too.

Thus such a frontier is a prime power. Equality of derivatives of the whole preceding integer word and the new single label would, after clearing rational denominators and exponentiating, express a product of positive powers of every class radix as a power of that prime. A second primitive class prevents this. The gap endpoints are strictly inside the strip with offset between \((\sigma-1)/2\) and \((\sigma+1)/2\). A common lower word chosen through a small tie-free cut leaves a fixed interior margin by the strict linear surplus. Its derivative cancels and the remaining derivative tails can be made smaller than the separation. Only a finite horizon needs perturbation stability. For larger mass a subtuple first exceeding one has mass at most \(3/2\) and at least two classes by the single-root bound. Rescaling phase coordinates by the respective integer period ratios preserves the flow, Haar pushforward and rates. The interior of the subtuple has width greater than one, so successive optional remaining bits of size below one cover the full open interior.

At equality I checked the small-surplus classification independently. The integer \(F_0(x)>0\) can be 1 only if
\[
 2L+M\ge1,\qquad 3L+2M+N\ge2,\qquad 4L+3M+2N+P\ge3
\]
by truncating the nonnegative integer offsets at 2, 3 and 4. Two adjacent proper powers with roots at least 5 violate the first inequality. If one root is 2 or 3, writing the other as a square gives either a residue impossibility or two powers of the same prime differing by two, with only \(2,4\) relevant. For an odd prime exponent the quotient after removing \(a\pm1\) is odd, and a power of three requires exponent three and quotient exactly three modulo the valuation test. This leaves only 8 and 9. At 3, three distinct denominators summing reciprocally to one must be 2, 3 and 6. For 4 through 8 the first bound fails even with the additional mass \(1/8\) at 9 and the row of base 3 there. A nonperfect power from 10 on has \(2L+M\le2/9+3/4\). Larger-root powers give \(8/9+1/16\) or less once adjacency is excluded. At 16 the mass is at most \(1/3+1/15\). At larger powers of two the offset 2 has 2-adic order one, giving \(3L+2M+N\le13/7+2/32+1/33<2\). For powers of three with odd exponent at least five the missing exponent two gives \(L\le29/52\), with \(N\le5/16\), and 27 works directly. For even exponent at least four, \(x+2\) is coprime to 2, 3, 5 and 7 by residues, and \(x+3\) has 3-adic order one. The tight bound \(71/26+3/81+22/100+1/83<3\) is included in the checker. At 9, missing 3 fails the first inequality. With 3 present it contributes 4 to the required integer capacity 9. Base 4 would fill the remainder with insufficient mass. Bases 5 through 8 exceed it. The five remaining distinct denominators at least 8 would have to begin \(8,9,10,11\), leaving \(289/3960\), not a unit fraction. Thus the sole surplus-one case is \(z=3\) for \(\{3,4,7\}\).

For the perturbed equality list, the common flow permits centering rates. In three classes a rational relation vanishing on the whole tangent space would put a vector of rational multiples of the three logarithms in a rational annihilator of dimension at most one, impossible by pairwise independence and nonzero coordinate projections. In larger rank at most one centered coordinate can vanish identically since any two rates can be distinguished. Choose the sign to give two negative rates when possible. For two classes choose the repeated class as the negative one. Removing one minimum-rate unit still leaves two rates. Exchanging these and adding the minimum-rate unit gives the interlacing slopes needed across the unit cluster.

More explicitly, near an integer the two lower-end choices begin at \(L_1<L_2\) in units of perturbation size, and the two upper-end choices end at \(H_1>H_2\). If \(H_1>L_2,\ H_2>L_1\), the two upper choices work below \(H_2\), the two lower above \(L_2\), and the extreme pair overlaps between with slack. The derivative of a completion near either endpoint is small by centering and complementation. Away from integers use a common finite lower word and a much smaller tail. At a surplus-two frontier subtract the new slope \(K\). The two endpoint slope sets contain \(A=\{d\}\cup\{\lambda_i\}\) and \(d-A\), \(d=U-K\). For the first two distinct values \(a_1<a_2\), it suffices that \(d>a_1+a_2\). If \(d\ne\mu\) this follows from \(\mu<0\). At equality it follows from a second negative rate, or for two classes the integer coefficients of sum one would have to be 1 and 0, impossible from the capacities of the other and repeated classes. For the special triple avoid finitely many rational linear equalities by generic choice. At its surplus-one frontier \(d\ne0\), orient first with middle rate \(\eta<0\) and reverse if \(d\le\mu\). Then \(d-\mu>\max(d,0)\) and \(d-\eta>\min(d,0)\), so aligned totals 3 and 2 suffice near 3, and complementation covers 4. The two total-3 words cover the intervening interior. This handles the case missed by ordinary overlap alone.

The aligned lower bound \(F_0(z)\gg z/(1+\ln z)^C\) follows from two distinct next powers and the fixed-height log estimate. It makes the near-alignment perturbation loss \(O(\tau z)\) harmless up to \(\tau^{-3}\) beyond the finite horizon. For still higher scales failure forces two candidate powers within \(O(1)\). Their log ratio varies linearly with nonzero slope in the chosen direction, costing relative measure \(O(1/(c\tau Y))\) per dyadic range \([Y,2Y]\) on the phase ball. The total is \(O(\tau^2/c)\), leaving positive measure. At a phase without cross-class ties, interior residuals can be continued through finitely many labels with both used and omitted bits by taking remaining capacity smaller than the two endpoint distances and propagating a sufficiently small positive margin. This continuation needs only a positive margin for that choice. Recurrence of the good region at arbitrarily small scales holds almost everywhere for the continuous flow on its closure. Every interior target at such a phase therefore admits a binary tree of choices. Vanishing capacity tails give exact values, and separation valid for arbitrary completions at the first differing split gives uncountably many derivatives. Section 21's use of this fact is rederived below.

#### Sections 22–26

I tested whether a normalization loss in the first term would recur at every ordinary step. In §22 let \(D_\sigma\) change the signs of the last eight coordinates and \(U=\mathbf1^\perp\). Then \(P_U D_\sigma=D_\sigma P_{\sigma^\perp}\). The Fourier transform of the Gaussian on the Euclidean space \(U\) supplies exactly \(X^{-15}\) and the projection in the physical form. Thus at normal frequency zero the single-step product equals \(|\widehat p|^{16}\) with coefficient **one**. The difference elsewhere costs \(O(\min(1,X\|\xi\|)e^{-cX^2\|\xi\|^2})\) by the capacity of that step. The usual full Gaussian has the extra factor \(\exp(-\pi(\sigma\cdot s)^2/(16X^2))\le1\). Nonnegative Fourier coefficients therefore control translations and any coefficientwise smaller test.

The degree cutoff bounds the signed sum, so when an upper argument is omitted beyond \(RY\), the projected norm controls at least half the upper distance vector. For \(Y/X\ge8\) the omitted Gaussian is bounded by a full width-\(Y\) Gaussian times \(\exp(-c(Y/X)^2)\). Averaging coefficients against the words produces the test with \(W^{16}\) on the whole interval. Its integral is bounded by that with \(U_{[t,b)}\) because \(W^{16}\le U_{[t,b)}\) pointwise. The comparison uses pointwise domination inside the **integral**. For bounded widths a wider Gaussian is an average of translated ones, and Minkowski gives the bounded-step comparisons. Fourier inversion of the compact cutoff times the reciprocal Gaussian bounds the central part by a rapidly weighted integral of translated transforms.

In a normal band two coordinates differ by between \(2^{-j}/8\) and \(4\cdot2^{-j}\). Half the excess \(\zeta=1-15q_0/16\) gives the difference cost, losing only \(O(1+(-r)_+)\) missing labels. The rest gives \(U^{1/16}\) since \(4\zeta>10^{-3}\). Smoothing the degree-bounded nonnegative test gives a common majorant at each coordinate with loss \(O(D_r^4)\). The \(16/15\) powers on each box use the local \(q_0\)-bound. Summing the sixteen remaining factors by Hölder over the first box index costs \(O(D_r)\), and the shift of the full smoothed test is allowed by the Fourier coefficient inequality. There are \(O(D_r^{15})\) relative index choices. The powers \(Y^{16}Y^{-15}Y^{-1}\) cancel. Gaussian decay absorbs the polynomial for negative \(r\), while the linear small-frequency factor supplies decay for positive \(r\). This proves the additive recurrence error. The terminal point mass gives \(2^{16v-15n}\int g\le2^n\int g\), including a partial last slot.

In §22.5 the Fejér test has its normalizing factor **inside** the square, is bounded below on the required band, and has a summable inverse-square envelope over consecutive starting arcs. For the spatial tail the restricted transform on a small central arc sees at least a constant times the mass of a width-\(Y\) interval divided by \(Y\), after rotating its phase. The positive form thus bounds this mass by \(O(Y B^{1/16})\). Smooth cutoff coefficients then give arbitrary powers of \(2^s/Y\) for the omitted tail, enough since the minimum cost is \(O(H+1)\). The initial damping in (15) lies outside the sixteenth root.

In §23 the long comparison is used above all deletions. Complementing the negative eight word vectors makes the aggregate a function of the tallies. Conditional on them, Gaussian shells in the 15-dimensional normal space cost at most a constant times the fine concentration probability by polynomial covering and Gaussian summation. The independent two-bit reserve then supplies \(W^2\), the residual tally factor having modulus at most one. The scale is \(X^{-15}2^{-15n}=W^{-15}\), and a width-\(2W\) Gaussian costs only a fixed factor by the translated comparison. The resulting \(\exp(o(l))\) cost is uniform over incoming masses and tests of the fixed degree bound.

For \(h\asymp\log m\), first truncate shifted errors at \(D\log_2 m\), then apply §7 for each shift allowing margin in \(h\). Failure of a recovery window would give a ratio approximant of height \(O(2^{d_i})\) within \(O(2^{-(K-1)d_i})\). The first differences cannot vanish because \(d_i\ge4h\). The rational variant of §7 leaves at most \(m^{2/k+o(1)}\) failures per window. There are at most \(m^{2\nu}\) exceptional starts in total. Elsewhere each weak choice followed immediately by its recovery segment costs \(m^{-6}\exp(o(\log m))\le m^{-5}\). The predetermined move prevents window reuse. A path with \(a\) such choices has at most \(2a+1\) merged strong intervals. The binomial sum, including the fixed charges, is bounded by \(\exp(m^\rho)\) since \(2\nu<\rho\).

Section 24's shift restriction \(|r|\le Z^2\) leaves a negligible tail even over \(O(M)\) positions. Noninitial uses have \(t\ge H\), so their larger angular tests lie within the half-circle for these shifts, and \([j,j+H/2)\) fits. The initial test includes the half-circle restriction. Deletions cost only a constant. For \(Z\ge(\ln\ln N)^D\), the two coprime rows force minimum cost \(\gg Z^a/\ln\ln N\) by the all-equal exclusion in §12. With \(a-1/D>1-\alpha\), this dominates the §6 counting loss and the analytic prefactors. For smaller \(Z\), use the §12 short record estimate at \(\min(\lfloor H/2\rfloor,\lfloor c_1\ln N\rfloor)\) for each offset and shift, allowing the \(O(M(1+Z^2))\) union. Integer endpoints each cost at most one unit of real cap measure. The \(\ln N\) branch beats \(N^{o(1)}\) choices, and the other branch has summable dyadic tail. This gives one common exceptional set, without an independence assumption about caps.

In §25 an absolute test failure approximates the ratio of the two first weights by integers of size \(O(2^{4m})\) to \(O(2^{-(K-4)m})\). For \(M^{10}\ge N\) equality would make the common approximate angle an integer by coprimality, impossible for the stated nonzero difference up to \(1/2\). Otherwise use Matveev with height loss \(O(m)\) and log exponent loss \(O(\ln M)\). For \(M^{10}<N\), compare failures in an interval of \(M^{10}\) starts. The height of the ratio of true ratios grows at least as a constant times \(2^{|j-j'|}\), so equality confines failures to \(O(m)\) successive positions and inequality is again excluded. Summing over offsets and \(m\le\sqrt M\) costs \(O(M^{-8})\) of the caps. In the relative test dividing by one fixed failure leaves bounded true ratios, exponent differences \(O(R)\) and logarithmic height \(O(m)\). The fifth-power degree bound from §4, with \(L+B=O(m)\), absorbs constant multiplicities into \(m^7\).

For the entropy iteration let \(\xi\) count conditional increments only on selected intervals. Given the starting bin and one recovery list the terminal value has at most two bins, so \(\xi(I)\le C(1+S(\text{window}))\). Local sparsity gives \(\xi(I)\le |I|^{2\delta}\) for \(|I|\ge H^{3/\delta}\). With \(\nu\) enlarged by the support and \(Z^{1/4}\) at each selected start, low-ratio blocks lose at most \(3\rho\nu(J)\). Small-mass blocks lose \(O(Z^{-1/4}\nu(J)+1)\), including at most one interval entering from the left. On remaining blocks, disjointness of the tested window from the inner ball gives multiplicative growth \(1+c\rho\) in the outer ball. A violation of the desired bound gives bounded \(\nu/\xi\). The absolute scales between \(M^{1/4}\) and \(\sqrt M\) then force \(\ln \xi(J_M)\gg Z/\ln Z\). The terminal strip is empty of positive mass there.

At relative scales \(m\in[\mu^{d_0},\mu^{2d_0}]\), \(u=\ln\mu/\ln R,\ \rho=u^{1/4}\), the failed blocks and strip cost at most \(m^8+O(Km)=o(\rho\mu)\). On at least \(1-O(\rho)\) of the mass, growth at half the scales gives mass \(\ge\exp(c\rho k)\) in radius \(\lceil\mu^{2d_0}\rceil+1\). Averaging translated grids of length \(\lceil\mu^{3d_0}\rceil\) loses another \(o(\rho)\) fraction. A whole retained interval has ratio loss at most \((1-C\rho)^{-1}\) and \(u'\gg u^{1/4}/(1+\ln(1/u))\ge\sqrt u\). While \(u\le2\delta\), backwards squaring makes \(\sum u_i^{1/4}\le2(2\delta)^{1/4}\) and \(\prod u_i\ge u_0^2\). Thus the ratio stays bounded and the log length remains at least \(Z/(\ln Z)^{10}\), still above the sparsity scale since \(a<1\). Growth must eventually violate \(u\le2\delta\), proving the estimate uniformly for all permitted paths.

In §26 every step advances. For a fixed cohort take the last selected start in a short interval and round its length up dyadically. The stop rule would preclude that selection if there were too many previous starts. The compulsory initial start has no predecessors. Covering the cohort by boundedly many larger pieces handles the longer intervals. At fixed stop length \(d\), preceding intervals of that length are disjoint since each stop advances by \(d\). Splitting the log expense \(d^{\delta/2}\) among \(d^\delta\) prior selected starts costs the summable \(d^{-\delta/2}\) per start. The following ordinary run's square-root log cost also fits because \(d\ge H(t)^{2/\delta}\).

For the terminal integral, the full original phase cost differs by boundedly many omissions from the test cost. On strong intervals spare power and on weak intervals the sine bound give \(-\kappa P_{\rm all}\) in addition to the strong \(q\)-loss. The entropy of successive dyadic bins telescopes. Strong terms cancel that \(q\)-loss, auxiliary recovery costs at most \(C_{10}|S|/J_0\) plus constants per auxiliary interval, and selected costs at most \(4\epsilon_0|S|\) plus their \(Z^{1/4}\) expenses by bounded overlap. The order of choices in §26(3) makes this support cost and the log number of classes together use at most half of \(\kappa p\), up to \(O(B_*)\), leaving a convergent sum in \(p\). The normalized Fejér envelope sums over the arcs. A fixed selected set determines all stop locations. The uniform internal bounds can be multiplied from the last stop backwards even with varying incoming tests. Dropping feasibility restrictions only increases the sum of nonnegative terms. The resulting product is bounded by the exponential of a sum with dyadic terms \(O(\exp(C\sqrt Z-Z^{\gamma_1}))\), summable since \(\gamma_1>1/2\). After taking the root the initial factor is still \(A_s\), to which §24 applies directly. First fix the bottom threshold to control excluded measure, then send the initial remaining-length cutoff to infinity. This keeps the possibly large final-step constant fixed.

### Weakest steps — independent rederivations

**1. From a few marked scales to a common support (§10).** A partition by small cost alone could still have exponentially many support patterns. Assume that for \(T/B\to\infty\) even lists of size \(D_nT,\ D_n\to\infty\), cannot capture fraction \(e^{-\delta T}\). On any surviving fraction at least \(e^{-\delta T/2}\), query only positions with current conditional nonzero probability \(\le\tau\). At termination there are at most \(C_*T/\tau\) unqueried sites by conditional expectation. A transcript therefore fixes a support list of size \(O_\tau(T)\), and has probability below \(e^{-\delta T/2}\). Its entropy is at least \(\delta T/2\) but the expected number of queried nonzeros is \(O(T/\ln(1/\tau))\) since each costs that much surprisal and the full record entropy is \(O(T)\).

Take \(l\) independent copies and random signs. Given the final bin of the signed sum, mark the large adjacent errors of the sum, the boundedly many terminal sites, and sites where one copy has mark probability \(p_j>\rho\). The list has size \(O_{l,\rho}(T+1)\). A nonzero query missed by this list requires marks from at least two copies, since the unmarked errors together cannot cancel a full carry-sized error. Off the list the expected coding cost for exceptions is \(O_l(\sum_{p_j\le\rho}p_j^2\ln(2/p_j))=O_l(\sqrt\rho T)\). On the list, conditional masks padded to a fixed length cost \(o_\tau(T)\) by concavity, using the unconditional expected nonzero count. The decoder knows which queries to make from previous answers. Thus by choosing \(\rho\) and then \(\tau\) small, the signed sum's terminal bin has entropy at least \(\delta lT/4\). This avoids conditioning on a sample-dependent list as if the copies remained independent.

Random signs give expected total cost at most \(lT\). The low-entropy label in §10(3) must retain expected cost at least \(\lambda lT\). A previously fixed list of size \(D_0T\) takes at most \(D_0 T/4\), so choose \(l\) large. At each site the signed error square \(U\) and the sum \(V\) of individual error squares satisfy \(\mathbb E_\sigma U^2\le3V^2\). Sum \(\mathbb E_\sigma(U-CV)_+\le3V/C\) **before** restricting to the random list. Hence the individual payments off the previous list have expectation at least \(blT\). Discard labels with surprisal greater than \(8\eta_A lT/b\). A remaining label yields a fixed list with probability at least \((b/4)e^{-8\eta_A lT/b}\) of aggregate payment at least \(blT/4\). At least \(bl/8\) copies must pay \(bT/8\) each. Independence for this now fixed list and a union over at most \(2^l\) subsets give a single-copy cost in log probability at most \(64\eta_A T/b^2+O_b(1)\). Choose more than \(8/b\) rounds, then \(A\) large. All list constants and copy counts can be fixed before passing to large \(n\). The surviving fraction is still at least \(e^{-\delta T/2}\), but its members spend more than \(T\) at disjoint sites. This contradiction proves extraction. Greedy extraction from one representative per record costs at most \(1+e^{\delta T}(1+O(T+B))\) steps. The small-\(T\) case uses the crude record count.

**2. From an arbitrary real projection to finite-field tally bounds (§15.5).** A projection with extremely good rational approximations might invalidate a direct separation claim. Instead, on an ergodic phase component the base-4 parameter is fixed and the remaining phases and parity are Haar on a coset of the orbit closure. Along a rational tangent direction the two irrational coordinates have nonzero distinct slopes, and base 4 has slope zero. A projected row difference of size \(>e^{-Hn}\) gives a scalar coefficient \(\gg2^{-n}e^{-Hn}\) since the smallest row weight is comparable to \(2^{-n}\). Normalized sublevel lengths are \(O((2^{-(R-1)n}e^{Hn})^{1/2})\) by the order-two Vandermonde estimate. There are exponentially many integer vectors and only boundedly many exponent offsets. Choosing \(R\) large makes the union summable even if the tally process depends on phase. Hence all within-cell row differences have projection of size at most the prescribed exponential threshold.

Those vectors are integral in the sum-zero space and have size \(O(e^{Cn})\). If \(16-r\) were independent, their exterior product would have a nonzero integer minor. Its component entirely in the kernel vanishes by dimension, and every remaining term is \(O(e^{(15C-H)n})\). This is impossible for \(H>16C+1\). The rational span therefore has annihilator lattice of rank at least \(r+1\), saturated because integer multiples annihilate exactly the same subspace. Its primitive ones vector extends to a basis, whose first \(r+1\) vectors stay independent modulo every prime. Within a cell the integer images under this matrix are identical. Fix the previous actual digits, subtract their integer contributions, divide by the entire radix power, then reduce modulo a prime dividing that radix. This determines the present digit image and gives the multiplicative probability bound \(G_A(t)\) for each digit. The primes are \(3,2,2\) or \(3,2,7\). Independence across rows conditional on tallies bounds the cell by a product over rows, even when the cell imposes simultaneous constraints. Only finitely many residue matrices remain. This supplies exactly the fine-scale premise used with §13, without an arithmetic hypothesis on the projection itself.

**3. From zeros of limiting densities to one fixed projection (§21).** An uncountable set of slopes varying with the sampled tangent would not contradict a theorem for each fixed direction. Restrict a hypothetical positive-measure set of bad phases to a compact chart, choose an interior zero in a fixed rational interval by measurable minimization, and slice along the derivative direction. Conditional on the transverse coordinates, the graph law has a bounded first marginal density, with bound depending on the slice. Translate the nested dyadic grid once by a uniform vector. In the Cesàro limit of magnifications, keep the original phase and graph point. Replacing them at each scale by the cell corner and corresponding phase costs \(O(2^{-i})\) in coordinates. Conditional sampling in the square then proves adaptation even with this retained root. The translated point marginal is Lebesgue, so boundaries have zero mass and magnification passes to the limit. Entropy telescopes to the final grid entropy minus a bounded initial one. Each level-\(n\) square has mass at most \(C_v2^{-n}\), so Fatou gives mean one-step entropy at least one.

Components fix the root. For a centered test of the current measure and the next \(l\) digits of the point, the conditional mean given the initial measure, root and already read digits is zero. Bounded martingale differences on each residue modulo \(l\) have mean tending to zero. A countable determining family and the ergodic theorem give adaptation on almost every component. In such a component the dyadic information sums to the negative log of the nested cell mass and has integrable mean equal to the child entropy. For each rational \(\eta>0\), the ambient Lebesgue point marginal gives summable probabilities of lying within \(2^{-(1+\eta)j}\) of the level-\(j\) boundary. This property passes to almost every component. The interior ball of that radius and the enclosing ball of radius \(2^{1-j}\) squeeze the Euclidean dimension to the dyadic value as \(\eta\downarrow0\). Thus a positive fraction of components have dimension at least one.

There is a further possible failure if lower densities are discontinuous in phase. For both root and sampled neighbor the translated phase laws are uniformly dominated by a fixed multiple of Haar measure. Their marked laws are therefore dominated by the same multiple of a **fixed graph measure** for the density and, for the root, the margin. Domination passes to a weak limit by bounded continuous tests. Tightness of the random neighbor probability follows from tightness of its mean using a sequence of compact sets and summable Markov bounds. Since the two phases are \(O(2^{-i})\) apart, their limits agree and so do their densities in the uniform norm. This argument needs no continuity in the phase variable. Disintegrate this extension over the unmarked components, with no invariance claim for the marks.

Choose a good component of dimension at least one, then a derivative \(\lambda\) of its **fixed** root outside Wu's countable exceptional set. At almost every marked tangent use a sequence of actual squares approaching it. The positive future margin propagates a central interval at scale \(Y_j\) through every label above it. Fix successively longer prefixes of the chosen root representation through cuts avoiding weights. Each leaves a strictly interior residual, hence still does so at sufficiently close roots. A diagonal extension to \(Y_j\) has central normalized residual converging along a subsequence to \(\xi\) in the interior and derivative tending to \(\lambda\) by the \(O(b)\) tail below a prefix cutoff \(b\). Both cutoffs are stable for nearby neighbors because the root and limiting rescaled phase avoid a label at 1. The word has bounded second derivative. Its normalized residual at any support point \(q\) of the tangent law tends to
\[
 \xi+(q_x-p_x)-\lambda(q_t-p_t).
\]
Actual good neighbors approaching that point exist by convergence of their marked probabilities. Section 17's pointwise comparison forces zero lower density at those residuals. Uniform convergence of the marks gives zero in the limit. Near the typical point \(p\) this is an interior zero. A positive mass thus projects into a translate of a set of Hausdorff dimension below one. The linear functional is a nonzero scaling of an orthogonal line projection. Exact dimensionality of dimension one for this fixed direction forbids positive mass on any such set, by restricting to points with a local power bound of exponent between the two dimensions. The contradiction proves strict positivity on the entire interior for almost every phase.

### Strongest attack and final composition (§27)

I tried to separate the almost-everywhere real-phase conclusion from the actual integer orbit. Even a full Haar set could miss that orbit completely, and a positive density on a compact interior interval by itself does not ensure that future translations overlap at reciprocal equality.

The tail input for the triples is §26's sum of spatial suprema. For the ordinary tuples bounded overlap of the smooth annuli puts their sum below a fixed multiple of the absolute tail at \(|t|\ge c2^M\) after \(t=Y\theta\). Rescaling log time preserves the average and Markov gives §27(1). The change of Fourier sign is harmless for the real even tests. The signed estimate is sufficient since the supremum is already over integer locations.

Choose a fixed margin \(\delta\), density bound \(4b\) and positive measure \(p\) by the almost-sure margins and positivity on compact interiors. Smooth inversion of the real law converges uniformly in space at each good phase by the approximate identity. Thus for every sufficiently large fixed \(M\) both the future margin \(>12\delta\) and the smoothed bound \(>3b\) uniformly over the indicated factor-two range of \(R\) hold on measure \(>p/2\). Only impose the future condition on \([1,2^L]\) at first. Uniformly small lower tails, stable finite frontier order and persistent dependent coincidences make both tests open off finitely many null cuts and cross-class ties. Integrating each character of the closed flow group along \([N,2N]\) gives equidistribution and the required lower frequency for these open tests.

For \(y\in[2^l,2^{l+1}]\) a later failure of \(8\delta\) makes two independent next powers at absolute size \(\asymp2^{v+l}\) differ in log by \(O(2^{-l})\). Matveev with fixed heights and exponents \(O(N+l)\) restricts \(l\) to \(O(1+\ln N)\). Subtract two candidate relations at the same \(l\). For large \(l\) a first exponent determines the second uniquely. Otherwise the new nonzero form has exponent size \(O(1+|\Delta i|)\), forcing spacing \(\gg2^{l/C}\) in first exponents. There are \(O(1+N2^{-l/C})\) pairs, each allowing bounded \(v\)-length. The total relative loss is \(O(2^{-L/C})+o(1)\). This separate orbit argument defeats the attack. Choosing \(L\) first and then \(M\) leaves positive frequency even after excluding the lattice-tail failures. No independence of the tests is needed.

At such a large cap the residual cutoff is \(\chi(2^{n-M+1}\theta)\) with \(R_v=2^{v-n+M-1}\in[2^{M-2},2^{M-1}]\). Coupling with the full homogeneous bits before taking marginals loses only a bounded total unscaled weight from the negative powers and fixed deletion. The transform discrepancy is \(O_M(Y^{-1})\) on this fixed frequency range, uniformly after modulation by each integer. Thus \(Y P_Y(m)>3b-b-o(1)>0\) simultaneously on the stated interior interval. The attained prefix covers \([E,S(Y)-E]\) in integers for \(E=\lceil2\delta Y\rceil\), since \(S(Y)=YT_z+O(1)\). Every later label has preceding retained capacity minus its weight at least \(8\delta Y-O(1)>2E\), already at the first member of any tie. The current integer interval and its translate therefore overlap with the same two edge deficits. The capacity tends to infinity, giving every integer at least \(E\) by a finite word. For tuples reduced to a triple restrict the deletion to that triple and leave all other rows unused. Removing exactly the labels below \(k\) proves the requested cutoff statement.

### Checklist verdicts

- **Quantifiers and scope — passes.** Each set and deletion is fixed before limits. The proof includes reciprocal equality, both exceptional triples, ties, a partial final slot and every fixed cutoff. The threshold is neither effective nor uniform over these data. Almost-everywhere phase results are used only through the finite tests and the separate future estimate.
- **Circularity — passes.** No completeness premise is used. The real support initially comes from arbitrarily small pads, not lattice coverage. Rank inductions decrease rank, interval recursions decrease log length, and every path step advances its time. The exponent iteration proves termination by growth while the lower bound on remaining scale still holds.
- **Model and convention changes — passes.** Block laws have full support and the marginal comparison handles split blocks. The transferred estimates concern actual labelled bits, full joint gcd and integer inversion. The projected, conditioned and homogeneous models are linked by explicit estimates. No axiom-system classification or unproved transport by similar formula shape occurs.
- **Finite and statistical overreach — passes.** The finite tables are exhaustive for their reductions only. Geometric tails and the rank and collision arguments cover what they omit. Probability enters by inequalities, ergodic arguments or independent auxiliary choices. Union bounds require no independence of nearby scales or tests. No sampling inference.
- **Uniformity and inventories — passes.** Rotation arguments use pairwise independence only. Fixed data may enter constants. The coefficient, height and component losses with varying \(k\), the compactness of projection families, the finite residue matrix inventory and the common exceptional sets for the caps were checked above. All entropy uses are on actual finite laws or justified limiting probabilities.
- **Extremal conclusions — passes.** Mesh suprema admit approximating points. Infinite-phase optimization in §15 uses a limsup sequence. Compact minima of continuous densities are taken only on strict interiors. The future infimum is controlled by positive finite minima and a separate unbounded-range bound. The checker recomputes normalized slice maxima and the transfer ratios themselves. No optimal threshold is asserted.
- **Consequences and composition — passes.** The two Fourier regimes give exactly the needed tail input, and the continuous, orbit and integer arguments close in that order. A full interval then propagates to all larger integers. Finite deletion and fixed cutoffs imply each other with the stated quantifier order. No assumed unproved local clause.
- **Computation — passes for the independent finite comparisons.** All arithmetic is integral or rational, with explicit ranges and outward rounding. There is no iteration cap returned as a certified root. The complete period and every phase position in the period are included. The checker has genuine negative controls below.
- **Reproduction — passes for the independent leg.** I ran the retained calculation from its embedded data and tested five altered inputs. It reconstructs vectors, options and counts each run, with no result-cache input. The source scripts were optional text only. Their execution environment, rerun instructions and printed success messages are outside the verdict.
- **Source and verdict fidelity — passes within the stated reading limits.** I checked Theorem 1 and each consumed external statement against the supplied versions. No claim of independently proving the literature itself, no attribution of a prior review ruling and no formal verification claim. Earlier verifier quotations and their grading are inapplicable to the supplied subject.

### Verdict and limits

**Verdict for Theorem 1, its finite-deletion form and its application to the modified positive-cutoff question — refutation-failed.** The proof survived the attacks above with the listed literature premises at statement depth. I found no remaining essential gap or counterexample. This assessment is confined to the frozen written arguments and the independent arithmetic below. I make no grading decision.


## Appendix — independent finite reproduction for B

All inputs for this computation are embedded here. The 41 rows are my transcription of pp. 4, 7 and 85. Negative roots in the input mark the four higher-power rows. I compared the rate menu, slice table and appendix with the corresponding TeX passages. The script requires only Python 3.9 or later and its standard library. From the directory holding this report run

```sh
nice -n 19 /usr/bin/python3 -I -B -S -c 'from pathlib import Path; code=Path("report.md").read_text().split("```python\n")[1].split("\n```")[0]; exec(code)'
```

The command reads the single Python block below. The calculation rebuilds all comparison data in memory. For the cosine midpoint, reduce to a quadrant, evaluate the degree-12 polynomial by descending Horner steps with a common exact denominator and remove its final term for the degree-10 lower polynomial. The alternating remainder bounds apply on the reduced interval. The lower endpoint loses an additional 300 units of \(10^{-8}\) for the \(\pi\) approximation. I used the upper \(\pi\) endpoint in the derivative allowance. At frequency zero the resulting pair is \((S-300,S)\), enclosing the exact value \(S\). Raising a bound for the higher exponent uses integer binary digits and verifies both sides of the rounding inequality, including separate zero and unit checks.

The source's transfer step sums over inverse branches per output coordinate. My calculation pushes every input cell through all its subcells on the full grid, without reflecting an uncomputed half, and checks reflection afterward. This catches indexing or reflection errors without assuming the source matrix loop is correct. It regenerates the prescribed positive vector and checks the exact maximum of the rounded ratios and the strict period-power inequality. The source uses a recursive traversal of small-root choices. I derived the roots and exponent ranges, swept bitmasks in reversed root order and formed a truncated product of cost and mass lists retaining actual base masks. In §14 the source groups binomial coefficients of count vectors. I instead convolved one bit at a time over the integer tally and the finite image group, generating multiplicities implicitly and verifying total mass \(2^n\) each time. This does not reuse the source's partition generator, binomial weights, or grouping by count vector. The common mathematical inputs are the laws, constants and column relation in the paper.

**Observed results.** The 41 positive vector and strict rate comparisons passed. The 251,221 cost-admissible options have precisely six possible survivors of §2(2), namely \(\{3,4,6\}\cup S\) for \(S\subseteq\{216,256\}\) and \(\{3,4,7\}\cup S\) for \(S\subseteq\{256\}\). For ranks 1 through 6 the independent case counts were \(21,48,69,69,60,45\), with respective maxima \(2477/1024,743/256,1717/512,127/32,571/128,169/32\). The 15 and 18 relation cases had maxima \(7/2\) and \(17/4\). The remaining exact inequalities passed.

**Failure checks.** In separate runs I changed the first \(H\) to 629287672, the expected count to 251222, the first independent maximum to \(2476/1024\), the rank-three relation maximum to \(6/2\), and \(q\) to \(16/15\). Each alteration alone caused an assertion failure and exit status 1. These checks test rejection of incorrect numerical statements. The unaltered run exited 0.

```python
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import factorial, lcm

if not __debug__:
    raise RuntimeError("assertions required")

# Each triple gives an exponent word, rate numerator and printed H.
data = """
2 2 3333 629287673
2 23 5316 108957913
2 24 4279 304102954
2 25 4547 42341672
2 26 3962 191249504
2 27 4199 16749802
2 3 2174 635065522
2 34 3729 44383128
2 35 3418 28152833
2 4 1621 636267426
2 234 6200 5620953
2 235 6281 2072
2 236 6403 69400366
2 237 5982 27
2 245 5363 579716
2 246 4959 15991210
2 247 5050 53965
2 248 4859 67110206
3 1 3934 648557293
3 12 6120 259524081
3 13 5043 188749055
3 14 4760 122582149
3 15 4593 79517254
3 2 2035 638086840
3 123 6750 11441193
5 1 2753 641163398
5 12 3609 311109913
6 1 2536 633719815
6 12 3358 298116595
7 1 2292 638999998
7 12 3012 307307719
10 1 1958 635655361
11 1 1867 637617518
12 1 1811 635966314
13 1 1746 637344562
14 1 1704 636150043
15 1 1654 637171703
-3 1 4125 635583974
-4 1 3477 617480880
-6 1 2593 621656789
-7 1 2403 626418553
"""
rows = [tuple(map(int,line.split())) for line in data.strip().splitlines()]
assert len(rows) == len(set(t[:2] for t in rows)) == 41
assert sum(t[0] > 0 for t in rows) == 37
N = 2048
S = 10**8
def up(x,d):
    return -(-x//d)

def partial(x,n):
    return sum(F((-1)**j,(2*j+1)*x**(2*j+1)) for j in range(n))

assert F(314159,100000) < 16*partial(5,8)-4*partial(239,9)
assert 16*partial(5,9)-4*partial(239,8) < F(3141593,1000000)

@lru_cache(None)
def trig(a,m):
    # cos(pi*a/(2m)), 0 <= a <= m
    x = (314159*a)**2
    y = (200000*m)**2
    p,den = 1,1
    for k in range(6,0,-1):
        v = (2*k)*(2*k-1)*y
        p,den = v*den-x*p,v*den
    low = max(0, (p-x**6)*S//den-300)
    high = min(S, up(p*S,den))
    assert 0 <= low <= high <= S
    return low,high

def mid(m,t,k):
    q,r = divmod(abs(k)*(2*t+1),m)
    a,b = trig(m-r if q%2 else r,m)
    return (-b,-a) if q%4 in (1,2) else (a,b)

def raised(w):
    # integers z < ((w^213)/S^13)^(1/200) violate the required inequality
    target = up(w**213,S**13)
    if not target:
        return 0
    z = 0
    for j in reversed(range(S.bit_length())):
        if (z+2**j)**200 < target:
            z += 2**j
    assert z**200 < target <= (z+1)**200 <= S**200
    return z+1

@lru_cache(None)
def cells(d,harmonics,star=False):
    m = d*N
    count = sum(harmonics)
    lip = up(3141593*S*sum(i*c for i,c in enumerate(harmonics)),2000000*m)
    out = []
    for t in range(m):
        a = b = 0
        for k,c in enumerate(harmonics):
            if c:
                l,u = mid(m,t,k)
                a += l*c
                b += u*c
        w = min(S, up(max(abs(a),abs(b))+lip,count))
        out.append(raised(w) if star else w)
    assert out == out[::-1]
    return out

def forward(x,d,w):
    # Push each source cell to all d subcells of its image.
    y = [0]*N
    for i,xi in enumerate(x):
        for t in range(i*d,i*d+d):
            y[t%N] += xi*w[t]
    return y

def certificate(b,word,r,H):
    exps = tuple(map(int,str(word)))
    base = abs(b)**lcm(*exps)
    if len(exps) == 1:
        d = base
        steps = [cells(d,(0,1),b<0)]
    elif (b,word) == (3,12):
        d = 9
        steps = [cells(d,(0,23,0,17,0,10))]
    elif (b,word) == (3,123):
        d = 9
        a = cells(d,(0,22,0,16,0,10))
        steps = [[up(x*y,S) for x,y in zip(a,cells(d,c))]
                 for c in [(0,1),(0,0,0,1)]] + [a]
    else:
        d = b
        steps = []
        for j in range(lcm(*exps)):
            m = sum(j%e == 0 for e in exps)
            steps.append(cells(d,tuple((2 if k else 1)*int((m-k)%2 == 0)
                                   for k in range(m+1))))
    assert d**len(steps) == base
    v = [10**50]*N
    for w in steps*up(15,len(steps)):
        u = forward(v,d,w)
        peak = max(u)
        v = [up(z*10**50,peak) for z in u]
    assert min(v)>0
    u = v
    for w in steps:
        u = [up(z,d*S) for z in forward(u,d,w)]
    assert max(up(10**9*y,x) for x,y in zip(v,u)) == H, (b,word)
    assert H**10000*base**r < 10**90000

assert mid(2048,0,0) == (S-300,S)
assert trig(2048,2048)[0] == 0
assert raised(S) == S and raised(0) == 0
for row in rows:
    certificate(*row)
assert all(sum(r for b,_,r,_ in rows if -b in {3,4,d}) > 10000 for d in (6,7))
print("41 certificates")

# Positive series checks for the tail classes and the two-digit cutoff.
def exp12(x):
    return sum(x**i/factorial(i) for i in range(13))
for b,L in [(2,F('0.694')),(3,F('1.1')),(17,F('2.84'))]:
    assert exp12(L)>b
x = F('0.44')
assert F('3.14159')/2-F('3.141593')**3/(48*17**2) > F('1.56')
assert exp12(x)+x**13/factorial(13)/(1-x/14) < F('1.56')
for c,d,L in [(2,32,5*F('0.694')),(F(3,2),27,F('3.3')),(F(5,4),17,F('2.84'))]:
    assert c*L < F('0.52')*x*(d-1)
assert 7*F('0.694')*F('0.085') < x
assert 2*7*F('0.694') < F('0.18')*x*127

# Reverse root order, direct product in fixed integer mass units.
roots = set(range(2,17))-{i**j for i in range(2,5) for j in range(2,5)}
assert roots == set(b for b,_,_,_ in rows if b>0)
def choices(b):
    g = 0
    while b**(g+1) <= 256:
        g += 1
    laws = [(set(map(int,str(word))),r) for a,word,r,_ in rows if a==b]
    for mask in range(2**g):
        E = {i+1 for i in range(g) if (mask>>i)&1}
        if not E:
            yield 0,F(0),0
        elif 3 <= b**min(E) <= 16:
            cost = max(r for e,r in laws if e <= E)
            mass = sum(F(1,b**e-1) for e in E)+F(b,(b-1)*(b**(g+1)-1))
            yield cost, mass, sum(1<<(b**e) for e in E)
opts = [list(choices(b)) for b in sorted(roots,reverse=True)]
unit = lcm(10**6,*(mass.denominator for opt in opts for _,mass,_ in opt))
states = [(0,0,0)]
for opt in opts:
    states = [(c+r,s+int(unit*mass),m|mask)
              for r,mass,mask in opt for c,s,m in states if c+r < 10000]
survive = []
for c,s,mask in states:
    h = 10000-c
    if s + (18 if h<850 else 52)*h*(unit//10**6) >= unit:
        survive.append(tuple(i for i in range(3,257) if (mask>>i)&1))
assert len(states) == 251221
assert sorted(survive) == [(3,4,6),(3,4,6,216),(3,4,6,216,256),
                           (3,4,6,256),(3,4,7),(3,4,7,256)]
print(len(states), sorted(survive))

# Enumerate individual bit strings by successive binary convolutions, in basis coordinates.
def tally(cols,p,r):
    mass = Counter({(0,(0,)*(r+1)):1})
    for col in cols:
        new = mass.copy()
        for (t,a),v in mass.items():
            new[t+1, tuple((x+y)%p for x,y in zip(a,col))] += v
        mass = new
    best = [0]*(len(cols)+1)
    for (t,a),v in mass.items():
        best[t] = max(best[t],v)
    assert sum(mass.values()) == 2**len(cols)
    return F(sum(best),2**(len(cols)-1-r))

bound = [2,F(121,50),3,F(7,2),F(9,2),6,7,9,10,11,12,13,14,15,21,21]
table = [(21,F(2477,1024)),(48,F(743,256)),(69,F(1717,512)),
         (69,F(127,32)),(60,F(571,128)),(45,F(169,32))]
for r in range(1,7):
    basis = [tuple(int(i==j) for j in range(r+1)) for i in range(r+1)]
    vals = []
    for cuts in combinations(range(1,14),r):
        sizes = [b-a for a,b in zip((0,)+cuts,cuts+(14,))]
        if sizes == sorted(sizes):
            cols = [col for col,g in zip(basis,sizes) for _ in range(g)]
            vals.extend(tally(cols,p,r) for p in (2,3,7))
    assert (len(vals),max(vals)) == table[r-1] and max(vals)<=bound[r]
    print(r, len(vals), max(vals))
    if r in (3,4):
        cols = basis+[(1,1,-1)+(0,)*(r-2)]
        vals = [tally(cols+[col,col],p,r) for col in cols for p in (2,3,7)]
        assert (len(vals),max(vals)) == {3:(15,F(7,2)),4:(18,F(17,4))}[r]
        assert max(vals) <= bound[r]
        print("relation", len(vals), max(vals))

assert 3**63092 < 2**100000 and 7**35620 < 2**100000
assert 63092+50000+35620 > 148710
for r,c in enumerate(bound):
    y = F(2**(1+r))/c
    assert y.numerator**14871 >= y.denominator**14871 << (10000*r)
weights = [4]+[1]*13+[4]
assert sum(weights)==21
kernel = [0]*17
for i,w in enumerate(weights):
    for j,v in enumerate([1,2,1]):
        kernel[i+j] += w*v
assert min(kernel)>=4
q = F(2131,2000)
assert F(213,200) < q < F(16,15)
assert 1-F(15,16)*q == F(35,32000) and 4*(1-F(15,16)*q)>F(1,1000)
assert F(1,2)+F(1,3)+F(1,5) == F(31,30)
assert F(1,2)+F(1,3)+F(1,6) == 1

# The tightest reciprocal equality exclusions in section 19.
assert F(13,7)+F(2,32)+F(1,33)<2
assert F(87,52)+F(2,243)+F(5,16)<2
assert F(71,26)+F(3,81)+F(22,100)+F(1,83)<3
assert sum(F(1,i) for i in (8,9,10,12,13))<F(1,2)
assert F(1,2)-sum(F(1,i) for i in (8,9,10,11)) == F(289,3960)
print("finite comparisons passed")
```
