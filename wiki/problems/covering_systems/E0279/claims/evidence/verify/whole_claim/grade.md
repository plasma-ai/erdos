---
name: problems/covering_systems/E0279/claims/evidence/verify/whole_claim/grade
title: "Problem 279 | Written proof review grade"
desc: |
  Grade for the review of Wanfang Chen's written proof that one
  least residue per prime covers a whole tail for each fixed level.
created: 2026-12-22T05:33:45Z
updated: 2026-12-22T05:33:45Z
---

# Problem 279 | Written proof review grade

***

**PASS.** I accept the **refutation-failed** verdict in [report.md](report.md)
for the whole least-residue claim and Chen's written proof through Theorem 1.1
on p. 10. Graded 2026-12-22 at 05:04:52 UTC by an independent grader (GPT-6).
The independent adversarial reviewer was also GPT-6, in a separate context.

## Subject and independence

The subject frozen 2026-12-22 at 04:56:43 UTC comprises the Statement and
Formulation in `wiki/problems/covering_systems/E0279/_index.md`, lines 26–39,
the Claim in `wiki/problems/covering_systems/E0279/claims/2026_07_28_chen.md`,
lines 31–35, and the pinned Chen manuscript and external sources identified
in the report. For every fixed integer $k\ge3$ one function on all primes,
with $0\le r_p<p$, and one threshold must work for every integer on the
tail. Only the prime and quotient witnesses may vary with the target.

I had no role in the proof or the review. I read only the assigned frozen
extracts, grading rules, report and supplied literature in a fresh context.
The reviewer records a fresh refutation assignment, no authorship or prior
use, unchanged inputs, actual reading and exclusions. The extracts contain
the mathematical question and argument without prior standing or verdicts.
I found no evidence of excluded exposure or reliance on outside information.

## Contract

The report preserves the quantifier order and representative convention.
It answers all ten whole-claim items, the seven canonical modes and all
twelve named patterns, explaining inapplicability where relevant. Its three
derivations test the weakest steps. The strongest attack tests the absolute
sieve constant before the choice of $h$. Additional attacks test a forbidden
modulus, accumulation of errors and loss of coverage at an endpoint.
The report gives its premises, reading depths, verdict and limits. I found
no native claim in the proof or consequences that requires a standing check.
There is no batch dependency, computational evidence or rerun obligation.

## Independent checks

- Fouvry–Tenenbaum v4, Definition 1.1 and Theorem 1.8, give the required
  maximum of the absolute discrepancy for $D=h$, $K=1$. Each translated
  class is a unit modulo its squarefree $G$-supported modulus $d$ and
  lifts to $1\bmod h$. Thus (1.16) applies, and the common level fits
  both endpoints. Taking $d=h$ would break the ordinary discrepancy bound.
  Chen explicitly restricts the sum before (2.6).
- Koukoulopoulos, Theorems 12.1 and 3.4(c), supply the fixed-class counts
  and product. Partial summation gives the prime log sum with error
  $O_h(x/\log^2 x)$. The prime-power condition in de la Bretèche–Tenenbaum
  v8, Theorem 2.1, is summable at $3/4$. Its positive Euler factor product
  $K_h$ cancels against the restricted Mertens product. Inversion only
  uses arguments at least $\sqrt Y$. Summing absolute divisor errors costs
  at most $O((\log\log(3Y))^3)$ before division by $\log Y$.
- Kurlberg–Lester–Rosenzweig v3, §2.1 and Theorem 2.2, support the upper
  weights with $\beta=5$ and $s\ge6$. I checked the report's comparison
  by expanding the normalized sum. For $d\mid P$ the coefficient is
  $1/(d\prod_{p\mid P}(1-1/p))$. Nonnegative divisor sums therefore let
  one remove primes without increasing the normalized bound. This secures
  an absolute constant. Taking the strict cutoff $\lfloor z\rfloor+1$
  includes a prime equal to $z$. For $v>28$ the level suffices uniformly
  on $Y\ge\sqrt X$ in the layer range. The local relative error vanishes
  since $2\delta\le1/2$. The normalized layer bounds are dominated by
  a constant times $h^{-e}$, and the discarded range contributes at most
  $O_{h,\rho}(\sqrt X+\log X)$ targets.
- The gamma inequality permits choosing $h$ after the absolute constants.
  The finite congruence construction realizes the strict density interval,
  giving $kp_i<q_i$ eventually. For the disjoint remaining supply the
  leading demand-to-capacity ratio is below
  $2C_{\rm sv}A_\delta v^\delta\sqrt{kh}<1$ independently of earlier
  assignments. The open lower endpoint gives $hp>X_{j+1}$, excluding
  divisibility of paired hard targets and keeping every possible lost
  multiple below the frontier within the backup argument. All witnesses
  used for hard targets are permanent. An outside prime above $m/k$ has
  cofactor below $k$, so a composite such target has a small outside
  divisor once $m>k^2$. This leaves only the handled prime targets and
  smooth cases. The shift back gives $t=\lfloor n/p\rfloor\ge k$ even
  at $n=kp$. The finite exceptions fit one threshold.

## Limits

I checked the stated literature interfaces and their use. I did not verify
the external theorems' proofs or read *Opera de Cribro* separately.
The grade excludes Section 5, historical attribution, formal verification
and later changes. It concerns the supplied copies. I could not check
repository retention. If the preliminary book is not held there, the
unpinned URL needs its retrieval date in the durable source record.
