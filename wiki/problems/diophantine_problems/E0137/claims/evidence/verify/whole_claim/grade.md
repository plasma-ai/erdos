---
name: problems/diophantine_problems/E0137/claims/evidence/verify/whole_claim/grade
title: "Problem 137 — grade of the written proof review"
desc: |
  PASS for the review of the written proof and all five independent
  computations on the stated literature premises.
created: 2026-12-22T05:52:07Z
updated: 2026-12-22T05:52:07Z
---

# Problem 137 — grade of the written proof review

***

**PASS** for `report.md` and its verdict **refutation-failed** on the written
argument. I accept that verdict for Theorem 2 and lengths 3–12, Corollary 4,
Theorem 5, and Theorem 1 with its application to the frozen question. The
external premises below are essential.

**Independent grader (GPT-6).** Examined on 2026-12-22 at 05:16:01 UTC. The
reviewer (GPT-6) and I worked in distinct fresh contexts. I neither authored
the argument nor participated in the review. My materials were the assignment
and contract, the frozen extracts and inputs, and the resulting review and its
computations. The review describes an adversarial charge, exclusions, actual
reading, unchanged subject and no exposure. I found no indication of
contamination or unresolved assignment defect.

## Scope and contract

The freeze in `subject.md` is 2026-12-22 at 04:52:30 UTC. I compared the
Statement and Claim extracts named there with the 15 December 2026 edition of
`137.pdf`, pp. 1–11, including §5, and the report. The quantifiers are all
integers $a\ge1,\ k\ge3$. One prime must have total valuation one in the
product. This is equivalent to a negative answer to the powerful-product
question. The example $8\cdot9$ verifies sharpness. There is no native claim
dependency or batch ordering.

The report covers the subject and independence, restatement, individual
checklist findings, three derivations, strongest attack, premises and limits,
and verdict required by `verification.md`. The strongest attack tests whether
any missing cost invalidates the narrow margin in the central cell. The
searches are exhaustive within proved cutoffs. No argument uses statistical
inference.

## Mathematical checks

* I checked the field, metric, wedge and local rows against `gaps.pdf` pp.
  10–15, 160–162 and 165–168. The two archimedean moduli are reciprocal and
  different from one. The twelfth-root flags are over $F=\mathbf Q(\sqrt3)$ and
  have height $(\log 2)/2$. The wedge bound uses only the first part of Lemma
  15.8. At 2 the exceptional square-root lift at $m=2$ uses a separable
  quadratic modulo 2. The factor $2(m-1)$ in differentiating the uniformizer
  power pays for the half-unit loss. For the refined inactive bounds the first
  unit binomial coefficient has degree 2 or 3.
* I checked `height.pdf` pp. 7–13, 73–74, 90–92, 188 and 193–199. Only the
  $e/2$ automorphisms fixing $F$ contribute. The tested point is $P$, while
  $g^{-1}P$ receives the mass. The two bands may share one class at each such
  automorphism, with $e/4$ selected edges per conjugation. The metric and
  envelope conditions hold. Subtracting half the contact change from the volume
  change in (10.8) leaves only the different of $F$ in (10.7). Clearing the
  degree of $F$ doubles the flag charge, and the different term in (1) is
  $(\log 12)\int a^2\,dR/8$. The shifted component has the same generator after
  Frobenius transport. The first pivot $r$ gives a second pivot at least
  $\min(r,d\log p-r)$. Other slots only restrict its domain. Full contact
  includes the ratio 8 on $3/25<t<1/8$.
* Integrating the two bands and charging each flag at its actual height gives
  the rates in the review. When $\log P(N)\le0.3\log N$, the wedge bound puts
  every flag below half the flag mass at $44\log 2$, with better bounds as
  height increases. The marks are uniform on an orbit of size at least two. For
  (3) the case $r_3=1$ already accounts for half the loss at 3 in the
  unrestricted simple factors. I checked the signs and tail bounds in the
  logarithm enclosures, all nine cells and the five added costs. The central
  cell gives approximately $52.9832$, with a certified upper bound below 53.
* The decomposition $N=cb^3x^2$ allows $b,x$ to overlap. For the coprime
  nonsquares the extra gain yields $Nb^{3/2}<2^{67.1}$, also true below the
  threshold by $b^3\le N$. For squares coprime to 6 the Gaussian factor $1+i$
  occurs once and a Gaussian prime dividing both conjugates must divide their
  sum 2. I checked the real short ray by conjugation, the mixed coefficient
  signs by expanding at $u\pm v$, and the cone norm bound and coordinate
  descent against `gaps.pdf` pp. 178–179. The restricted centers $2,3,49$ work
  in reverse. For lengths 3–12 there is an unmarked triple. The triple about 49
  has simple prime 3. Any strict extension in that range gives simple prime 47
  or 17. In either factorial case a prime in the upper half occurs once.
* For 13–17 the only primes at least 5 able to repeat are $5,7,11,13$. I
  checked the assignment of the center, the divisors of $\gcd(N,6s_j)$ with a
  factor above 3 and the fallback $2^{44}$. If $b\ge2^{21}$, then
  $b^3\ge2^{63}$ and $b/\gcd(b,6)>2^{18}$, contradicting both alternatives.
  Taking both minimum reaches separately keeps a subinterval of every possible
  block. The tests for the left and right multiples modulo $p^2$ therefore give
  valid rejections.
* For $k\ge18$, the statement in `sylv1.pdf` pp. 1–2 confirms the classical
  theorem cited in the paper. For $2k<X\le k^2$, the prime $p>k$ divides just
  one term and $p^2>X$. For $X\le2k$ the upper-half argument applies. Removing
  a single maximal power per prime leaves at most $\lfloor(k-1)/p^j\rfloor$
  occurrences at every level $j$, even with ties. This gives (4) with the extra
  $\theta(k-1)$ for exponent one.
* The rational choice satisfies the determinant and half-mass tests of Theorem
  2.1 under (5). Lemma 2.4 gives breaks at $4q/3,4q$. The integrated minimum is
  $2q(1+\log(3/(16q)))$ before the flag charge. Half the scalar contact
  includes the zero weights, and dropping the negative reflection is safe. For
  $k\ge512$, the binomial induction bounds $\theta$, the factorial bounds
  contact, and at $H=2\log k$ the lower bound exceeds $4.4\log k$ while the
  upper bound is smaller. The lower slope exceeds 2. For $18\le k\le511$, the
  positive slopes and endpoint gaps exclude every larger height, and stability
  persists. The two remaining searches cover all required starts since
  $a\le X$.

## Reproduction and limits

I compared the five files with the embedded programs and reran the appendix
commands with assertions active, including the two optional comparisons to
inert `inputs/` files. I inspected the supplied proof programs as text only.
The independent routes do not depend on cached candidates.

* `rates.py` reproduced all three slope and gap pairs in millionths, minimized
  at 18, 35 and 128. Its fixed-point log recurrence contracts the rounding
  error by at least a factor of nine before each new rounding. The 100-unit
  allowance covers 24 terms and the geometric tail.
* `centers.cjs` regenerated both neighbor tests from the lifted roots and
  direct remainders. I checked the event counts against the packed widths,
  integer correction of all root estimates, and the fifth-power stopping rule.
  A remaining cofactor with at most four prime factors counted with
  multiplicity is powerful precisely when it is a square or cube. Only centers
  2 and 3 survived these branches. `gaussian.py` gave 23 and 16 hits and 20
  distinct roots. Only $x=7$ passed the final test, giving center 49.
* `blocks.cjs` regenerated 9,742 rules in 35 groups. The 1,621,650,894 filtered
  candidates gave 38,535 records through 997. All 143 remaining after the later
  tests had left cofactors below $70000^5$ which were neither squares nor
  cubes. The rule and survivor rows agreed with the supplied sets, and the
  Gaussian rows agreed with multiplicities.
* `middle.py` reproduced 26,292,868 starts after primes 37 through 97 and 104
  after extending through 10,000. I checked that the repeated bit string
  preserves the phase modulo $p^2$ and that both start ranges are exact
  multiples of the chunk length. Direct products resolved the remainder. The
  tests include opposite outcomes on $8\cdot9$ and $8\cdot9\cdot10$. Each
  program has a failing condition for incorrect bounds, coverage or survivors.

The two preprints of 14 December 2026 remain external inputs at the reading
depth in the report. In particular the global height inequalities
(`height.pdf`, Theorems 2.1 and 10.2), coefficient comparison (Lemma 10.3) and
underlying relative Witt theory (`gaps.pdf`, Lemma 2.7) are used at their
stated strength. This grade establishes no publication or independent
acceptance of those works. The classical Sylvester theorem was checked through
its stated version in `sylv1.pdf`, without rechecking its original published
proof. I found no unresolved essential computation. The author's literal build
and shell replay and the later formal development are outside this grade.
