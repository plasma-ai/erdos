---
name: diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/evidence/verify/statement_fidelity/report
title: "Problem 943 · Fidelity of the powerful-number sum bound"
desc: |
  Review for Problem 943. The bound covers sums. The assessment excludes the
  additional difference and fixed-dimension claims.
created: 2026-12-22T03:02:16Z
updated: 2026-12-22T03:02:16Z
---

# Problem 943 · Fidelity of the powerful-number sum bound

***

## Subject and independence

**Verdict on statement fidelity — refutation-failed.**
`Erdos943.erdos_943` gives the full affirmative answer under the problem's
upper-bound convention and matches the supplied result page for the Lean
statement. It covers only the sum part of the broader manuscript claim.
The uniform difference estimate and the fixed-dimension radical estimate
are absent from the registered statement.

I examined registration `PALOMAR-2026-12-18-000012-v1` on 2026-12-22 at
02:52 UTC. The subject was frozen at 02:51:16 UTC that day. I read archive
member `Erdos943Challenge.lean`, supplied as `Challenge.lean`, including
the definitions on lines 47–83 and the statement on lines 92–93. The
comparison texts were the following extracts.

- `wiki/problems/diophantine_problems/E0943/_index.md`, lines 25–32 and 50–53.
- `wiki/problems/diophantine_problems/E0943/claims/2026_12_13_van_rijn.md`,
  lines 38–42.
- `library/diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/erdos_943.md`,
  lines 13–23.
- `library/diophantine_problems/van_rijn_2026_erdos_problem_943_asymptotics_square_full_triples/theorem_1_1.md`,
  lines 13–31.

I was the independent mathematical statement reviewer (GPT-6). I had no
role in authorship or development and worked in a fresh context isolated
from the authors. The allowed and actual reading consisted of
`verification.md`, `subject.md` and the challenge text in each of the three
frozen packets for Problems 689, 742 and 943. Only the 943 material
underlies this comparison. I used the frozen text unchanged. I saw no proof,
private reasoning, other review, outside search result or excluded
communication.

## Restatement

For each natural $n$, let $C(n)$ count ordered pairs $(a,b)$ of natural
numbers with $a+b=n$ in which every prime divisor of either entry has
its square dividing that entry. Both zero and one qualify. There exists
one function $e:\mathbb N\to\mathbb R$ with $e(n)\to0$ and a threshold
$N_0$ such that $C(n)\le n^{e(n)}$ for every $n\ge N_0$. The power has
real base and exponent. There is no lower bound or assertion that a
representation exists.

## Points most at risk

1. **Object counted.** `Nat.Powerful` specializes `Nat.Full` at $k=2$.
   For positive inputs the prime factors are precisely the prime divisors.
   The factor sets for zero and one are empty. At zero this agrees even
   with direct divisibility, since every prime square divides zero.
   `Set.indicatorOne` contributes one on the set and zero outside.
   `sumRep` specializes `sumConv` to natural-valued indicators. Its
   antidiagonal contains $(a,n-a)$ once for each $0\le a\le n$. Thus a
   qualifying diagonal pair counts once and an unequal pair counts in
   both orders. The multiplication is of the two indicators.
2. **Zero endpoints.** Let $P(n)$ denote the positive sum count. At $n>0$
   the only extra candidates are $(0,n)$ and $(n,0)$, so
   $C(n)=P(n)+2\mathbf 1_A(n)$. At $n=0$ only $(0,0)$ occurs. At $n=1$
   the counts are $2$ and $0$ respectively. Thus a literal all-$n$ bound
   $C(n)\le n^{e(n)}$ would already fail at one. At $n=2$ only $(1,1)$
   contributes, and at $n=3$ there is no representation. These cases
   distinguish the stated upper-bound convention from pointwise equality.
3. **Asymptotic quantifiers.** Little-oh of the constant function one at
   infinity means that for every $\delta>0$, eventually $|e(n)|\le\delta$.
   Thus for each $\varepsilon>0$ the displayed bound implies
   $C(n)\le n^\varepsilon$ throughout a final interval. In particular
   $P(n)\ll_\varepsilon n^\varepsilon$ for every positive $n$, absorbing
   the finite initial segment in the constant. Conversely, suppose the
   latter estimates hold. For $n\ge2$ define
   $e(n)=\log(\max\{1,C(n)\})/\log n$ and use zero below two.
   For each $\delta>0$, the estimate for $P$ at exponent $\delta/2$
   gives $\max\{1,C(n)\}\le(K_{\delta/2}+2)n^{\delta/2}$ with
   $K_{\delta/2}\ge0$. Hence $0\le e(n)\le\delta$ eventually, and
   $n^{e(n)}$ bounds $C(n)$ even when the count vanishes. This constructs
   one exponent function for all precisions. The bounded endpoint
   correction and the implicit constants therefore do not change the
   problem.

## Strongest attempted refutation

I tested whether the claim's second sign could be hidden in the convolution.
For $X\ge2$ and $1\le N\le2X$, the positive truncated sum count satisfies
$R_+(N;X)\le P(N)\ll_\varepsilon (2X)^\varepsilon$. This gives the
uniform sum estimate. Going the other way, the manuscript's joint bound
would imply the problem by discarding the nonnegative difference count and
taking $X=N\ge2$. Every positive summand is then within the cutoff.

For a difference the second argument would have to be negative to encode
it as the same sum. In particular $9-8=1$ contributes at $X=9$ although
$1$ has no positive sum representation. The statement in the extract
about no positive representation at $N=1$ is correct for sums only.

There is also a structural obstruction to inferring the difference estimate
from a sum estimate alone. Start a sequence of positive integers at $1$
and keep all unordered pair sums, repetitions allowed, distinct. After
$k$ terms choose the least larger integer $t$ such that no $t+s_i$ equals
an old sum. At most $k^3$ values are forbidden, the new mixed sums are
distinct, and $2t$ exceeds them all. Thus $s_k=O(k^4)$. For the set
$B=\{2s_i,2s_i+1:i\ge1\}$ each ordered sum count is at most eight,
since each of the four choices of added bits gives at most two orders of
the underlying summands. Yet at $X=2s_k+1$ at least $k$ ordered differences
equal one.
This violates an $O(X^{1/8})$ difference bound. The example concerns the
logical transfer for arbitrary sets. It supplies no counterexample among
powerful numbers. Any inference for those numbers would need further
input about them.

## Checklist

- **Quantifiers and scope.** Match under the supplied upper-bound
  convention. Every sufficiently large integer is covered, including any
  sparse exceptional sequence. No bound at zero or lower estimate is owed.
- **Circularity and induction.** No estimate or representation is assumed
  by the target. The two directions above compare formulations. Neither
  relies on the truth of the manuscript claim or an induction premise.
- **Model and conventions.** Match for ordered additive convolution and
  the prime-square condition. The explicit endpoint correction handles
  the positive versus natural domain.
- **Finite and statistical overreach.** Absent. Small examples separate
  interpretations. There is no average, heuristic, sampling inference or
  density exception.
- **Uniformity.** The recovered sum constant depends only on
  $\varepsilon$. The threshold for each precision applies to every larger
  index. No uniform estimate on differences is supplied.
- **Extremal content.** Inapplicable. The bound asserts no sharp constant,
  extremizer or prescribed growth from below.
- **Consequences and composition.** The full question follows in its
  stated convention. The joint estimate is a sufficient premise for it.
  The target contains no difference count, dimension $m$, joint radical
  hypothesis or $\operatorname{rad}(N)^{2/m}$ factor. It cannot serve as
  a statement of either full manuscript estimate.
- **Computation and reproduction.** Inapplicable. The checks use direct
  reasoning without numerical enclosures, executable tests, cached outputs
  or rerun claims.
- **Source and verdict fidelity.** The result extract for the registered
  target matches. The manuscript extract has the additional scope described
  above. No earlier verdict was used or checked.

## Premises and limits

The comparison uses the ordinary meanings of prime factors, indicators,
the natural antidiagonal, little-oh, eventual truth and real powers. It
requires no result from another problem or external proof. I checked the
challenge type and the supplied extracts only. The challenge contains a
proof placeholder. I did not inspect library source, a solution, the full
manuscript, a build or a kernel replay. The fidelity verdict concerns the
registered upper bound alone.
