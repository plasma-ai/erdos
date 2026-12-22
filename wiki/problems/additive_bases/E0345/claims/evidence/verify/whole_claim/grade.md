---
name: problems/additive_bases/E0345/claims/evidence/verify/whole_claim/grade
title: "Problem 345 — grade of the written review"
desc: |
  PASS on 22 December 2026 for the whole-claim review, excluding the false
  radial identity and the numerical prefactor in (2.1).
created: 2026-12-22T04:48:11Z
updated: 2026-12-22T04:48:11Z
---

# Problem 345 — grade of the written review

***

**PASS** for the single whole-claim report in `report.md`. I accept its
**refutation-failed** verdict for Theorem 1.1 and its answer to Problem 345.
The radial identity on p. 2 of `345.pdf` is false. The report exhibits the
defect and supplies a complete deduction of the bound used in the proof.
The verdict excludes that identity and the numerical prefactor in (2.1).

## Subject, independence and contract

**Grader.** Independent mathematical grader, GPT-6. Examined this packet
on 2026-12-22 at 04:44:33 UTC. I worked in a fresh context separate from the
authors and the independent reviewer (GPT-6). I had no role in constructing
the proof or writing the report. I read only `verification.md`, `subject.md`,
`report.md` and the six local PDFs in the assigned ranges below. I received
no author deliberations, sibling judgments or outside mathematical material.

**Subject.** The extraction in `subject.md` was frozen on 2026-12-22 at
04:33:26 UTC. It identifies the Statement of
`wiki/problems/additive_bases/E0345/_index.md` and the Claim of
`wiki/problems/additive_bases/E0345/claims/2026_11_10_howe_et_al.md`.
I compared the review dated 2026-12-22, 04:37–04:41 UTC, against these
sections and the full argument in `345.pdf`, pp. 1–14, dated 8 November
2026. The proposition requires unbounded positive integer indices $k$
with $T_k>T_{k+1}$. Each $T_k$ is the least inclusive start of an integer
tail represented by finite subsets of distinct positive $k$th powers.
The empty sum counts. The theorem covers the entire question.

The review records its independent role, isolation, unchanged inputs,
allowed and actual reading, exclusions, scope and refutation charge.
The extraction contains no standing or other verdict. The specific
Belov–Konyagin instructions identify the allowed premise and scope.
I found no evidence of contamination. The restatement, ten explicit
checklist findings, three independent derivations, strongest attack,
dependency inventory and qualified verdict meet the whole-claim contract.
The attacks address cancellation, missing orders, dependence in sampling,
the grid near integers and endpoint conventions. The report explains why
numerical and reproduction checks do not apply. All witnesses are
mathematical. I found no native L-claim or pending premise consumed by
the proof or its consequence. No batch ordering or second cycle applies.

## Independent checks

1. **Premises and endpoints.** In `kim.pdf` pp. 1–2, Theorem 1 and
   Definitions 2–4, the reported bound and the largest-exception convention
   agree with the text. For $k>1$, two is missing, so adjoining zero leaves
   the largest exception unchanged and $T_k$ is one more. For $k=1$,
   $T_1=0$. In `fan.pdf` pp. 1–3, Theorem 1 (4) supplies the unconditional
   infinitely-often exponent $0.6736\log 2>9/20$. No density or conditional
   improvement enters.

2. **The disputed inequality.** In `belov.pdf` pp. 627–629, the decreasing
   $K$ on p. 628 imposes total positive-index mass $J$. Corollary 1 bounds
   it via the decreasing $M$ by $O(\log^3 J)$ for $J\ge3$. Monotonicity
   and integrality force support within $J$, hence finitely many vectors.
   Continuity on a period gives a least admissible constant for each.
   The small cases in the report work.

   With $a_1=a_2=1$, $a_0=9/8$, the cosine polynomial equals
   $2(\cos\theta+1/4)^2$. At $\rho=1/2,\theta=0$ the printed radial
   product has modulus $3/8$ and the exponential of the displayed series
   is $1/4$. The series equals
   $\log|\prod_h(1-\rho e^{ih\theta})^{a_h}|$ and is at most
   $a_0\log(1/(1-\rho))$, by absolute convergence and the cosine inequality.
   The next factorwise inequality compares exactly this product with the
   desired product on the circle. Its squared slack after clearing
   denominators is $2(1-\rho)^2(1+\cos t)$. Thus at $\rho=1-1/J$
   the log supremum costs at most $J/(2J-1)+a_0\log J$ for $J\ge2$.
   Parseval adds at most $\tfrac12\log(J^2+1)$ for the coefficient norm.
   This proves (2.2). The factorials of the level sizes multiply to
   $Q_J(1)$ and divide $J!$ by the multinomial formula. Disjoint blocks
   of $v$ indices prove (2.4). No subsequent inference uses radial
   evaluation. The correction is local to the label of the series.

3. **Recurrences and reduction.** Each bad residual consumes at least
   one unit of squared norm. The resulting zero run has log length
   $Z-O(K^6)$ or larger, sufficient for the Gram bound since each row
   has total error $O(D(J+1)^3H^2/L)$. Unit end coefficients extend the
   rounded sequence in both directions. Cancellation at a primitive pole
   is controlled over the entire conjugacy class by the algebraic norms
   of the remaining numerator and the regularized cancelled factor.
   For $t>1$ one can use the integral rounded sequence directly. The
   nonvanishing factors cost at most $(2J/t)\log t$ in log mean, and
   derivatives and the factorial cost $O((J/t)\log(2J))$. The power
   $2h_t-1\ge h_t$ for positive multiplicity eliminates any rounding
   allowance in (3.3). Scaling by $q$ at order one retains the required
   $\log q$ term.

   The complementary factor is invertible on polynomial sequences modulo
   $p^e$ by nilpotence of $\Delta$. The dilation eigenvector has a unit
   coordinate. For odd $p$, each primitive cycle contributes
   $a+v_p(k-j)$ per degree. At two, the two cycles from order eight
   onward and the fixed roots of orders one, two and four give the stated
   bound with an absolute constant. Counting multiples in the root-one
   residue class gives the divisor $p-1$ in (4.8). For $p\le T$,
   $\lfloor M/p\rfloor$ dominates the required valuation. For $p>T$
   only ordinary differences remain. The Newton coefficients above $M$
   therefore absorb every prime power simultaneously. The successive
   gcd ratios and unit tests justify (4.2)–(4.3) for the next step.

4. **Uniformity and arcs.** In `nair.pdf` pp. 1–2, the introductory Shiu
   estimate applies to $\tau$ with modulus one, $x=k-d-1$, $y=d$ and
   fixed exponent $1/200$. The interval has exactly the required inputs.
   The report checks both growth hypotheses and the prime reciprocal
   sum, giving (5.6). The growing moment estimate has no hidden
   dependence on the moment. The union over shifts still costs $o(Y)$.
   Each degree replacement preserves the whole prefix and modulus.
   The two strict contraction bounds terminate with $\log q=o(Z)$,
   contradicting the energy contribution from inputs $1\bmod q$.

   The zero run supplies $L+k+1$ values after applying $Q(E)$.
   Step $\lfloor L/(2k)\rfloor$ leaves at least $L/2$ differences.
   The common denominator divides $k!(k+1)!$. The arc count and choice
   of prefix constant allow the noninteger-center comparison even after
   256 deletions. Near integers the two ranges of $r$ give energy at
   least $K_*k\log k/1024$ eventually. The resulting exponent beats
   $k\log N$ uniformly since $10^{10}>2^{24}$.

5. **Actual subsets and the conclusion.** The Fourier calculation counts
   subset multiplicities. The elementary symmetric mean inequality,
   Cauchy–Schwarz and the variance bound transfer it to simultaneous
   support and span bounds without assuming independent groups.
   Total demand $S/4$ fits each good list of size at least $S/2$.
   Each newly allocated base gives a new sum in every occupied residue.
   The separate coprime pairs rule out proper progressions.
   In `lev.pdf` pp. 1–4, Corollary 1 permits distinct sets. The rounded
   requirement is at most $66$ groups eventually, and length $128(n-1)$
   gives $128(n-1)+1$ terms. The interval exceeds the next power in
   length. Its successive translates cover an unbounded tail with
   finite representations at every stage.

   In the lower bound $S'+1<Q$ eventually, so the omitted residue
   really is absent below $(H+1)^j$. The resulting exponent $9/20$
   exceeds $2/5$. A selected $k$ in $[j,4j)$ has $T_k<T_j$ for
   arbitrarily large such $j$, forcing a strict adjacent decrease
   at an unbounded set of indices.

## Limits

I found no unsupported essential implication within this scope. The five
external premises were checked at statement and application depth.
The grade does not independently prove those literature results, verify
the numerical constant in (2.1), or certify every printed equality.
It concerns only this written review. It makes no formalization,
public standing, durable filing or native tier assertion.
