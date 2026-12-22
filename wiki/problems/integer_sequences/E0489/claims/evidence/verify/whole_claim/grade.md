---
name: problems/integer_sequences/E0489/claims/evidence/verify/whole_claim/grade
title: "Problem 489 · Grade of the written proof review"
desc: |
  Grade for Problem 489. The proof covers every admissible sieve and the
  strict real cutoff.
created: 2026-12-22T05:33:53Z
updated: 2026-12-22T05:33:53Z
---

# Problem 489 · Grade of the written proof review

***

**PASS.** I accept the independent reviewer's **refutation-failed** verdict
for the entire written argument, including infinitude when $1\notin A$
and the transfer to strict real cutoffs.

## Record and scope

**Independent grader (GPT-6), 2026-12-22 05:30:47 UTC.** I graded
`report.md` beside this record in a fresh context, separate from
authorship and review. I read only the supplied report, verification rules,
frozen statement and premise extracts, and reconstruction. The independent
reviewer (GPT-6) records an isolated examination on 2026-12-22 at 05:26 UTC,
no prior role in constructing or using the subject, unchanged inputs,
and no excluded exposure. The assignment asks for refutation and supplies
the proof and its mathematical context. I find no sign of advocacy,
another verdict, or reliance on outside information in the review.

The freeze of 2026-12-22 05:25:22 UTC identifies these texts.

- `wiki/problems/integer_sequences/E0489/_index.md`, Statement.
- `wiki/problems/integer_sequences/E0489/claims/2026_07_15_snyder.md`, Claim
  and both consequences.
- `wiki/problems/integer_sequences/E0489/claims/evidence/assets/whole_claim/derivation.md`,
  the proposed snapshot, all 213 lines.

The report preserves the quantifiers, positive-integer convention, whole
forward gaps and normalization. It gives explicit findings on all ten
checklist items. Its three rederivations, attempted counterexample, final
limit argument and premise analysis address the full proof. The argument
uses no numerical certificate, program, sample, or cached result requiring
reproduction.

## Independent checks

1. **Survivors and summability.** Zero has no effect. With $1$ present
   the sieve is empty. Otherwise a finite sieve has a survivor in every
   period, including period one for the empty sieve. The forward costs
   repeat and are bounded. For infinite $A$, $r^2/a_r\to0$ gives a bound
   $D$ and the summable majorant $D/r^2$ for $1/a_r$. Since $a_r\ge2$,
   the logarithmic loss in the product is at most $2\sum_r1/a_r$.
   For integral $h\ge1$, splitting at $s=r$ bounds the double tail by
   $2D^2\sum_{r\ge h}r^{-1}(r^{-2}+r^{-1})\le8D^2/h$.
   This also checks the report's alternative expansion by layers of
   $\min(r,s)$.

2. **Uniform lower count.** The supplied Chinese remainder theorem
   applies to the exact prime powers of the period. Uniform residues
   therefore give independent truncated valuations. For decreasing
   functions the one-coordinate covariance is half the expected product
   of differences on independent copies. Conditional means preserve the
   order by independence, so induction gives nonnegative covariance.
   Products of avoidance indicators are decreasing. This handles shared
   prime factors, even nested moduli. On $1\bmod Q$ the surviving
   restrictions have least common multiple $P'$ coprime to $Q$.
   A block of length $L$ contains at least
   $\lfloor L/(QP')\rfloor\delta P'$ qualifying points.
   With $Q=1$ the omitted multiples cost at most $2X\tau_M$ in
   $(X,2X]$. Thus $(\delta-2\tau_M)X-P'>0$ eventually for the chosen
   prefix. This supplies infinitude and a common upper bound $2X$ on
   every required successor.

3. **Selection.** The stated lower bound for $L=G-1$ reaches $4\eta G$
   when $G\ge2+2Q^2P'/\delta$. Repetitions of tail labels cost at most
   $G\tau_M\le\eta G$, and deleting low labels costs at most $\eta G$
   more. For $\eta G\ge1$ the remaining representatives give at least
   $2\eta^2G^2$ ordered distinct pairs. Common primes exceed $Y$ and
   force spacing $Qp$. Thus the loss is at most
   $2G^2/(Q^2Y)\le\delta^2G^2/(128Q^2)=\eta^2G^2/2$.
   This calculation is uniform over all choices of representatives.

4. **Counting across gaps.** In the report's attack the second point
   scales the first by $Q+1$. Its difference is $Q(Q+1)\le W$, while
   $8XW/[c(c+Q)]=8(Q+1)W/c<1$. This genuinely breaks the bound
   without primitivity. The argument requires coprimality of the
   coordinates, so even repeated labels in different gaps cannot
   produce this duplication. Disjoint interiors exclude exact repeats.
   For $R=2X$ the strip inside the square has area
   $R^2-\max(R-W,0)^2\le2RW$. Consecutive distinct rays enclose
   nonoverlapping triangles of area at least $a_ra_s/2$ by divisibility
   of the determinant. Hence $t-1\le8XW/(a_ra_s)$ for $t\ge1$.
   The report's second calculation also works on the negative outer
   interval, where $1/q_i-1/q_{i+1}>0$ and the sum is at most $R/W$
   before multiplication by $W^2$.

5. **Application.** Each ordered rank pair pays the additive one once
   across all gaps. Each rank lies between $\eta H$ and $A(2X)$.
   After division by $\eta^2 X$ the additive error is $o(1)$, and the
   remaining error is at most $64D^2/(\eta^3\lceil\eta H\rceil)$.
   Thus one fixed large $H$ controls the tail eventually. At that $H$
   the truncated costs use windows of length $H$ even across the cutoff.
   At most $(X+H)\tau_M$ discrepancies affect at most $H$ windows each,
   with cost change at most $H^2$ per window. For $X\ge H$ this gives
   average error at most $2H^3\tau_M$ with a freely chosen prefix.
   Periodic convergence and the two Cauchy comparisons therefore apply.
   The full gap at an integer start $b$ is included exactly when
   $b<\lceil x\rceil$. The ratio $\lceil x\rceil/x$ tends to one.
   This gives the requested finite limit for every infinite enumeration.

## Premises and limits

No native claim, pending dependency or batch order enters any deduction
or consequence. The Chinese remainder theorem is used at the supplied
statement depth. The other elementary facts need no further external
result. The review directly checks the correlation, sieve, geometry and
limit arguments. The affirmative answer applies under the problem's
enumeration convention. If $1\in A$, an empty sum would be zero and
there is no infinite enumeration. This grade covers only the supplied
mathematical text. It does not verify provenance, the linked materials,
formal statement fidelity, kernel replay, or subsequent repository filing.
