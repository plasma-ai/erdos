---
name: problems/unit_fractions/E0306/claims/evidence/verify/whole_claim/grade
title: "Problem 306 — grade of the written proof review"
desc: |
  The grade of PASS accepts the refutation-failed verdict for Problem 306.
  The necessity of squarefreeness concerns the reduced denominator.
created: 2026-12-22T03:34:02Z
updated: 2026-12-22T03:34:02Z
---

# Problem 306 — grade of the written proof review

***

**PASS.** I accept the **refutation-failed** verdict in [report.md](report.md)
for the full written affirmative answer to Problem 306. I found no unresolved
mathematical gap or defect in the review under the Erdos-specific contract.

**Grader and independence.** Independent mathematical grader (GPT-6),
2026-12-22 03:30:47 UTC. I worked in a fresh, isolated context distinct from
the author and the mathematical reviewer. I had no role in constructing the
proof or writing the report. I read only the supplied report,
[subject.md](../../assets/whole_claim/subject.md),
[verification.md](../../../../../../../../docs/verification.md)
and the five figures named below. The
reviewer (GPT-6) records a separate fresh refutation assignment, no prior
construction or use, the allowed and actual reading, an unchanged frozen
subject and no excluded exposure. The record and the supplied material agree.
I found no sign of contamination. I grade this as one independent review.
There is no claim of complementary coverage with another cycle.

**Subject and contract.** The extraction frozen 2026-12-22 03:23:59 UTC
covers Statement and Formulation in
`wiki/problems/unit_fractions/E0306/_index.md`, Claim and Route in
`wiki/problems/unit_fractions/E0306/claims/2026_09_26_li.md`, and the specified
extract of Li, arXiv:2609.32140v1, `erdos306.tex` lines 17–19, 43–47,
52–63 and 107–424. The report preserves the quantifiers and conventions,
gives all ten checklist verdicts, independently derives three pivotal steps
and attacks the aggregate contribution of the remaining frequencies. Its
premise inventory, reading depth and limitations match the proof. There are
no native claim dependencies, conditional hypotheses, batch dependencies or
computations to reproduce.

## Grounds

- **Prime bounds.** I checked Erdős (1) and (3), Chvátal (7) and
  Ramanujan (14) and (17) with the supplied ranges and
  definitions. Erdős (3) omits the first four primes. The report correctly
  uses (1) with $d=\lceil m/2\rceil$ for $m\ge9$, where $2d-1\le m$.
  Its eight base products are correct. Chvátal (7) and flooring also give
  the full product bound. Ramanujan (14) and (17) justify the count on
  $(x/2,x]$ for $x\ge126^2$ since $x/42\ge3\sqrt x$. The separate
  binomial arguments suffice even for real endpoints. Every integer in
  $(\lfloor x/2\rfloor,2\lfloor x/2\rfloor]$ lies in $(x/2,x]$.
  The lower bound for the logarithmic weight divided by $x$ tends to
  $\log(4)/6>1/7$.
- **Construction.** The full dyadic blocks give limiting lower bound
  $\log(9/8)/(7\log2)>20/833>1/50$. The report checks both endpoints.
  With $C_b=3/2+\sum_{p\mid b}1/p$, $1/2\le H_V\le C_b$ even if $2\mid b$.
  The complete prefix has half-mass at least $1/200$, and each increment
  is eventually below $1/(2b)\le\tau/2$. The last prefix at or below
  $\tau$ is nonempty and has a successor even at equality. Thus
  $|U|\ge y^8/(bC_b)$ and $|\mu-\tau|<H_V/(2y^8)$ uniformly for the
  allowed numerators. Reduction preserves the bounds with the original $b$.
- **Exact count and signs.** Squarefreeness gives $b\mid L$. The geometric
  sum counts subsets with the required congruence exactly. The Chinese
  remainder theorem gives every label tuple once. The row product exceeds
  $e^{y^2/4}$, so the coherent integer is unique. When all columns match,
  $h=M$. The unpaired endpoint $L/2$ has a zero factor in row $2$.
  Using the actual fractions in the half-angle identity gives positive
  cosines and paired phase angle at most $\pi C_b/y$. The zero term alone
  supplies the lower bound $1/L$ for the major contribution.
- **Separation and coherence.** For distinct labels $u\nmid s$, so none of
  the integers $s+u\ell$ vanish. Each has magnitude at most $y^{11}$ and
  admits at most five distinct divisors from $W$. The bound
  $5(4\delta y^2+2)\le |W|/2$ holds uniformly. On the remaining rows the
  two squared distances sum to more than $\delta^2/2$, justifying the
  report's stronger pair bound $\varepsilon^4$. Lifts within $u/4$ of zero
  and congruent modulo $u$ coincide. Row $2$ then forces $|M|\le y^7/4$.
  The contrapositive applies to every label separately.
- **Total error.** The test $M=y^7+1$ exposes the need to sum over all
  labels. The report's second-moment bound independently controls that
  sum. With $z=1/(64y^4)$ the light labels cost at most
  $y^9\varepsilon=o(z)$ per column, while $e^{-z}-e^{-2z}\ge z/2$
  eventually. The incoherent total is bounded by
  $2b\,16^{y^2}\exp(-y^4/(64bC_b))$. Marking one mismatch safely
  overcounts coherent errors even when the matched product is tiny.
  Their bound $3y^{25}\varepsilon\exp(y^{18}\varepsilon)$ also vanishes.
  Each total is eventually at most $1/4$. The optional cutoffs and fixed
  exponents in the outline are covered too. The phase bound tends to zero
  for $\lambda<1$ and $2k-4>2$ for $k>3$.
- **Application.** The normalized count is at least $1/(2L)$. Total mass
  at most $1/2$ forces exact equality, and positivity excludes the empty
  set. The construction works for every sufficiently large integer $y$
  at fixed $b$. Choosing $q\nmid ab$ prime and sufficiently large makes
  $a/(bq)$ an eligible small target even for $b=1$. Disjoint intervals for
  the larger factors prevent all collisions across the $q$ representations.
  Unique factorization gives distinct denominators within each one.

**Qualification and scope.** Necessity of squarefreeness concerns the reduced
denominator, which divides the squarefree least common multiple. The report's
$4/24=1/6$ correctly rules out necessity for arbitrary displayed denominators.
The stated sufficient condition and Li's proof require no change. This grade
covers the extracted written mathematics only. It does not authenticate online
originals, certify external proofs, verify a formalization, assert a native
tier or attest to filing in a repository.
