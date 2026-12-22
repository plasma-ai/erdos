---
name: integer_sequences/umaru_2026_elementary_proof_erdos_problem_1101_part_2/evidence/verify/statement_fidelity/report
title: "Problem 1101, part (ii) — statement fidelity"
desc: |
  Review for Problem 1101. The check covers the subexponential bound only.
created: 2026-12-22T03:18:45Z
updated: 2026-12-22T03:18:45Z
---

# Problem 1101, part (ii) — statement fidelity

***

## Subject and independence

An independent mathematical reviewer (GPT-6) examined the text on
2026-12-22 at 02:52 UTC. The subject was frozen at 02:51:25 UTC that day.
The target is `Erdos1101.erdos_1101.parts.ii` (lines 71–72) and its four
definitions `ASet`, `A`, `t` and `IsGood` (lines 44–68) in `Challenge.lean`
from `hhmm-umr/erdos-1101-part2`, registry PALOMAR-2026-12-05-000020-v1.
I tested whether a witness of this type must actually give the required
sequence and the asserted bound on the largest gap.

The allowed and actual inputs were the frozen challenge, the mathematical
extract and the verification rules. The extract supplied these passages:

- `wiki/problems/integer_sequences/E1101/_index.md`, lines 25–42.
- `wiki/problems/integer_sequences/E1101/claims/2026_12_04_umaru.md`,
  lines 31–33.
- `library/integer_sequences/umaru_2026_elementary_proof_erdos_problem_1101_part_2/erdos_1101_parts_ii.md`,
  lines 12–27.

I had no role in constructing the subject. I read the fixed text in a fresh
context, with no revisions, author explanations, prior judgments, solution
proofs or outside searches. I checked the complete type and definitions
supplied in the challenge. I did not inspect the implementation files named
in the result excerpt.

## Restatement

There exists one strictly increasing $u:\mathbb N\to\mathbb N$ with coprime
values at distinct indices and a summable real reciprocal sequence.
For this same $u$, $\log(u_n)=o(n)$ at infinity. With indices starting
at zero, put

$$
P_r=\prod_{i<r}u_i,\qquad
t_x=\sup\{r:P_r\le x\},\qquad
\delta=\prod_{i\ge0}(1-1/u_i).
$$

Let $A_k$ be the $k$th natural number divisible by none of the $u_i$.
For each real $\epsilon>0$ there is a threshold $X$ such that for every
natural $x\ge X$ and every natural $k$ with $A_k<x$,

$$
A_{k+1}-A_k < (1+\epsilon)t_x\,\delta^{-1}.
$$

The intended integers being enumerated are positive, as in the result
excerpt's natural-number formulation. The set of all signed integers
avoiding the divisors would have no first term once the positive set is
infinite. The positivity and existence implicit in this restatement need
checking because the displayed definitions use total operations.

## Strongest attack

I tried to satisfy the type using a zero divisor, a divisor equal to one
or an exhausted enumeration. These cases could otherwise exploit values of
division by zero, inversion of zero or an out-of-range `Nat.nth`.

- If some $u_i=0$, coprimality forces $u_j=1$ at every other index since
  $\gcd(0,m)=m$. Strict increase rules this out.
- If some $u_i=1$, the product defining $\delta$ has a zero factor and its
  inverse in the reals is zero under the formal convention. Fix
  $\epsilon=1$. For each $k$, choose a natural $x$ above the eventual
  threshold and above the returned natural value $A_k$. The inequality
  forces $A_{k+1}<A_k$. This would give an infinite strictly decreasing
  sequence of naturals, independently of how an empty enumeration is filled.

Thus every candidate has $u_i\ge2$. The remaining attack, that only finitely
many integers survive the divisibility conditions, fails by the count below.

## Weakest steps

1. **Product and enumeration.** Write $v_i=1/u_i\in(0,1/2]$. Since
   $0\le-\log(1-v_i)\le2v_i$ by integration of $1/(1-s)$, summability
   yields a finite sum of negative logarithms. Exponentiating its negative
   gives $\delta>0$, also the limit over finite subsets. Products of the
   inverses therefore converge to $\delta^{-1}$ as required in the question.

   Choose $r$ so $\sum_{i\ge r}v_i<\delta/2$. In each complete block of
   length $P_r$, the Chinese remainder theorem gives precisely
   $\prod_{i<r}(u_i-1)$ admissible residues for the first $r$ divisors,
   since each coordinate can be any nonzero residue. Thus in $[1,M]$ for
   any positive multiple $M$ of $P_r$, at least $M\delta$ survive. Later
   divisors exclude at most $\sum_{i\ge r}\lfloor M/u_i\rfloor<M\delta/2$.
   Arbitrarily large such $M$ give infinitely many survivors. Zero is
   divisible by every $u_i$ and one survives. Hence `Nat.nth` enumerates
   exactly the increasing positive sequence, with no missing successor.

2. **Supremum and maximum.** For $x\ge1$, the empty product qualifies.
   Since $P_r\ge2^r$ and the prefix products strictly increase, the set
   defining `t` is nonempty and finite. Its supremum is its greatest
   element and $P_{t_x}\le x<P_{t_x+1}$, including equality on the left.
   Counting factors from zero shifts the labels of the $u_i$ by one
   without changing their count. For $x>1$ there are finitely many and at
   least one $k$ with $A_k<x$. The strict bound on every such real
   difference is equivalent to the strict bound on their maximum. Gaps
   crossing $x$ are included because only the lower endpoint is tested.

3. **Natural versus real cutoffs.** If the question allows real $x$, set
   $y=\lceil x\rceil$. Then $A_k<x$ exactly when $A_k<y$. Rounding can
   increase $t$ when $y$ is a prefix product, but by at most one since
   prefix products are distinct integers. Apply the natural bound at $y$
   with tolerance $\epsilon/2$. As $t_x\to\infty$, eventually
   $(1+\epsilon/2)(t_x+1)\le(1+\epsilon)t_x$. This gives the real bound,
   including the difficult case just below a prefix product. Restriction
   back to natural cutoffs is immediate.

## Checklist

- **Quantifiers and scope.** Match. The witness precedes all tolerances.
  The eventual threshold precedes the universal gap index. There are no
  exceptions among eligible gaps or among sufficiently large cutoffs.
- **Circularity.** Absent in the type. The good-sequence conditions are
  conjuncts to be met, with no such sequence assumed. The checks of the
  enumeration and the product use only conditions on a candidate and no
  induction that assumes termination.
- **Model and conventions.** Match under the positive-integer convention.
  Strict increase, pairwise coprimality, real reciprocals and avoidance of
  every divisor are literal. Subtraction occurs in the reals. The indexing
  and cutoff transfers are justified above.
- **Finite and statistical overreach.** Absent. The periodic count is
  exact for every multiple of the prefix product. The summable tail
  controls all other divisors without an independence assumption.
- **Uniformity.** Match. The threshold may depend on $u$ and $\epsilon$,
  never on $k$. Rounding uses one tolerance and threshold for all gaps.
- **Extremal conclusions.** Match. The supremum and the maximum are
  attained in their stated units for large $x$. There is no replacement
  of a worst gap by a mean gap.
- **Consequences and composition.** Since $u_n\ge2$, taking
  $h(n)=\log u_n$ gives $u_n=\exp h(n)$ with $h(n)=o(n)$. Conversely
  $u_n\le\exp h(n)$ with $h(n)=o(n)$ gives $0\le\log u_n\le h(n)$
  eventually. Relabeling index $n$ as $n+1$ preserves little-oh because
  $n/(n+1)\to1$. The growth assertion supplies no polynomial bound.
- **Computation.** Inapplicable. All comparisons are exact. There are no
  numerical enclosures, iteration caps or finite searches.
- **Reproduction.** Inapplicable. There is no executable certificate,
  cached run or test coverage claim.
- **Source and verdict fidelity.** The claim and result excerpt agree
  with the registered type. No prior verdict was used.

## Premises and limits

This comparison uses standard real arithmetic, finite Chinese remainder
counting for pairwise coprime moduli and the usual interpretations of
summability, infinite products and increasing enumeration. It consumes no
other research claim. I did not check imports, provenance, proof terms,
builds or replay. The challenge contains a proof placeholder. The analysis
tests what any proposed witness must satisfy, without constructing one.

## Verdict

**refutation-failed** for the statement fidelity of
`Erdos1101.erdos_1101.parts.ii`. It gives the entire claimed affirmative
answer to the subexponential question. Coverage of Problem 1101 is partial
because the polynomial-growth question is separate.
