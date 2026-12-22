---
name: problems/integer_sequences/E0768/claims/evidence/verify/whole_claim/grade
title: "Problem 768 — grade of the independent written-proof review"
desc: |
  PASS on 22 December 2026 for the refutation-failed verdict on Li's written
  proof. The grade excludes stronger intermediate assertions.
created: 2026-12-22T04:34:10Z
updated: 2026-12-22T04:34:10Z
---

# Problem 768 — grade of the independent written-proof review

***

**PASS** for `report.md`. I accept its verdict **refutation-failed** for Li's
Theorem 1.1 and the full mathematical answer in the frozen Claim. The report
establishes both inequalities at the same constant. The stronger intermediate
assertions identified below are excluded. No change to the target statement
or extra hypothesis on its integers is needed.

**Grader.** Independent GPT-6 mathematical grader, 2026-12-22 04:30:07 UTC. I
received a fresh grading assignment, separate from authorship and the
independent GPT-6 reviewer. I had no role in preparing the proof or review. I
read only `verification.md`, `subject.md`, `report.md` and the four PDFs
identified below in the same packet. I had no outside communication or search
exposure.

## Subject, independence and contract

The extraction in `subject.md` was frozen 2026-12-22 04:22:45 UTC. It
identifies the Statement of `wiki/problems/integer_sequences/E0768/_index.md`
and the Claim of
`wiki/problems/integer_sequences/E0768/claims/2026_06_23_li.md`. I compared
the review dated 2026-12-22 04:24–04:28 UTC to those extracts, `li.pdf`
(arXiv:2606.24872v2, 13 July 2026, Theorem 1.1, outline, §§2–8 through Remark
8.4) and the supplied premise excerpts. The proof uses no native claim,
pending standing row or conditional conjecture. This also holds for the
application to the question.

**Independence passes.** The reviewer records a fresh isolated refutation
assignment, no contribution to the subject, the allowed and actual readings,
unchanged frozen inputs and absence of excluded contacts or searches. The
packet contains public introductory context in Li's own paper, including a
historical description of the problem. It supplies no private advocacy or
review verdict on this proof. I found no evidence of contamination. The
attacks on unrestricted formal records, the two-sided size assertion and the
fixed-prime-count estimate have explicit witnesses derivable from the packet.
I rely on the declared isolation and the packet's source identifications and
freeze date. I cannot independently inspect activity outside that record.

**Coverage passes.** The subject and restatement preserve positive integers
(including 1), distinct prime tests, a witness allowed to vary with the
prime, arbitrary multiplicities and natural logarithms. The report checks
every sufficiently large real cutoff for each fixed tolerance. All ten
repository checklist items have verdicts, including termination, dependence
between subset events, exceptional sets, realizability of records,
uniformity, the extremum and the final implication. The three groups of
weakest deductions are rederived. The strongest attack both breaks an
auxiliary assertion and tests its actual use. The derivations are retained in
the report. There is no computational evidence, coverage claim, verifier
quotation, batch or second-cycle requirement to reproduce.

## Outside premises

- `johnston-yang.pdf`, arXiv:2204.01980v2, pp. 1–2, Corollary 1.3 (1.6),
  gives the stated $9.59y(\log y)^{0.515}e^{-0.8274\sqrt{\log y}}$ error for
  $y\ge2$. Absorbing the logarithm permits $c=1/2$. Subtracting at
  $e^{u-\delta}$ and $e^u$ gives relative endpoint error
  $O(u^3e^{-\sqrt u/2})$ even for $\delta=u^{-2}$. The integral has relative
  error $O(1/u)$ uniformly up to $\delta=1$. This supplies precisely the
  half-open layer counts in Lemma 2.7.
- `bombieri-davenport.pdf`, 1969, p. 223 (1)–(3), gives the additive bound
  $(\sqrt N+\Delta^{-1/2})^2$ under circular separation. The reviewer proves
  the character conversion. For a primitive character the transform vanishes
  on nonunits by the kernel of reduction to $q/(n,q)$, and additive
  orthogonality gives squared Gauss sum $q$. Extending the transformed sum of
  squares to all characters then costs exactly the normalization
  $q/\varphi(q)$ on the primitive side. Distinct reduced fractions, including
  zero at modulus one, have spacing at least $Q^{-2}$. Capping $\Delta$ at
  $1/2$ respects (2) and gives the absolute $O(N+Q^2)$ bound. The independent
  arc argument also suffices at this precision.
- `sieve.pdf`, 24 September 2026, p. 6, Theorem 2.3, agrees at interval
  length $H$ since at most $H+1$ consecutive integers occur. It is a
  cross-check only. I checked the supplied statements and their use. The
  proofs behind the excerpts, Li's [7] and [10], and the first edition were
  not assessed.

## Checks on the lower count

With $\alpha=\log 2$, each $\log M_j=\alpha r+o(r)$ uniformly. Ordered prime
pairs have squared coefficient sum $2M_j^2-M_j$, including repeated primes.
The fourth-moment estimate gives $|\mathcal B_j|\ll r^4 e^{2v}/M_j^2$. Thus
even the union over all layers has relative size at most
$\exp(-\alpha r+o(r))$ in each one. This controls the denominator after
deletion as well as the change to the sum. Lemma 4.2 needs only a
subexponential upper bound, with no nonemptiness assertion.

After conditioning on one target, disjoint layers leave independent
unit-valued sources. The centered character calculation bounds the second
moment about $\Lambda$ by $e\Lambda+e^3$, with equal-character terms
separated. Failure means the empty subset alone succeeds, so $Z=1$. Since
$\Lambda\ge r^{10}$, summing over all targets costs $O(r^{-9})$. Every
successful tuple gives the required divisors and a distinct integer. No
independence of subsets or target failures is used.

The loss in the logarithm is $r\log r+r\log\log r+O(r)$. Uniform layer errors
add to $o(r)$ in logarithms. The exact formula for $L_r$ gives
$L_r\sim\alpha r^2$ and $L_{r+1}-L_r=2\alpha r+o(r)$. Therefore the cost of
moving to any intervening $\log x$ is $o(\sqrt{\log x}\log\log x)$. This
proves the upper limit bound on the normalized log ratio, including the
factor $1/(2\sqrt\alpha)$.

## Checks on compression and local defects

The larger retained class has at least $\lfloor N/2\rfloor$ elements, enough
for $1+\lfloor\log_2 r\rfloor$ selections. Each deleted slot removes only one
copy. A witness's gcd with the remainder misses at most one copy there, even
if the prime remains visible. An invisible zero row depends only on earlier
deleted slots, so recovery by the recorded prime index terminates. All
unknown suffix primes occur once in every positive-row witness. Pairing them
with larger visible positive-row primes places their product strictly below
the modulus product when there is a positive row. With no positive row the
suffix product is one. This proves uniqueness without requiring every formal
record to be realizable.

- **Lemma 6.3.** At $x=12$, $t=r=2$, varying the two visible coordinates and
  one divisor coordinate alone gives $(1+k)^2\tau(m)$ formal records when $m$
  has $k$ distinct prime factors. This refutes unrestricted (6.7). Formula
  (6.6) remains valid. In Proposition 6.9 a nonempty fiber forces $m\le x$,
  hence $\omega(m)\le\log_2 x$. For $m>x$ the fiber is empty. The report
  proves the bound needed for every $m$ by this division of cases. Equation
  (6.5) bounds a positive index only where (R5) uses it. At $n=12$, $r=2$,
  the positive row indeed has index zero. The record count allows zero. The
  schematic five slots in Remark 6.8 are only a prefix for $h=3$.
- **One-prime branch and §7.** The largest prime requires $n>1$ and its
  witness divides $m$ even with multiplicity. The score maximum bounds
  $\log Q$ from below and $W=\log\operatorname{rad}(n)$ from above after
  multiplication by $1+\sum 1/h_r\sim2\alpha t/\log t$. The error depends
  only on $t$. A uniform upper comparison for $\log Q$ after (7.2) fails. The
  reviewer's large prime $p$ and power $2^{p-1}$ give valid witnesses and
  $\log Q\ge\log p>2W/3$ for arbitrarily large $t$. Only (7.2) is consumed.
- **Lemma 8.2.** The small term from (8.6) is $\log E=O((\log\log x)^2)$ in
  the ranges used. At $t=\lfloor\delta\sqrt{\log x}\rfloor$ the factor $E$
  itself exceeds the scale $S$ eventually. The fixed-$t$ estimate is an upper
  bound only. For $t=2$ and $p>q$, the witness $q^j>p$ implies $j\ge2$ and
  radical defect at least $q^{j-1}>\sqrt p>\operatorname{rad}(n)^{1/4}$,
  incompatible with regularity eventually. The displayed one-prime bound
  already suffices.

These restrictions follow from the actual domains and estimates in the
argument. No essential deduction uses the false stronger readings.

## Upper count and conclusion

The weak-composition injection and the factor $K/J\ge z$ at each prime give
the moment bound uniformly, including $H=0$. With $K=\lceil zJ\rceil$,
$K-1\le zJ$ eliminates any rounding loss in Lemma 2.3. The radical-defect
estimate has summable local tails $O(p^{-3/2})$. Removing its exceptional set
and small integers costs $O(xe^{-K_0S/2})$.

Put $L=\log x$, $S=\sqrt L\log L$. For $t=\lambda\sqrt L$ in the fixed
compact range, $H_t=O(\log L)$, $J_t\asymp L^{1/4}$ and
$u=t-H_t>J_t\log(1+\log X)$ eventually for $X=xe^{-M_{t,\eta}}$. The two
normalized rates are $\lambda/2$ and $\lambda/4+(1-\eta)^2/(4\alpha\lambda)$
up to uniform $o(1)$. The second has minimum $(1-\eta)/(2\sqrt\alpha)$ where
it equals the first. This gives the infimum of the maximum in the claimed
units.

The reviewer fixes the tolerance and $\eta$ before the cutoffs, then takes
$x$ large. Above $C\sqrt L$ the unrestricted tail is counted once. Below
$\delta\sqrt L$ the decreasing $(\log t)/t$ gives the necessary saving for
$t\ge T$, and the unrestricted moment adds only $O(L^{1/4}\log L)$ to the
logarithm. The finitely many smaller $t$ are covered separately. The critical
union costs $O(\log L)=o(S)$, within the specified tolerance. The exceptional
set and both tails fit the remaining margin. Thus the lower limit is at least
$1/(2\sqrt\alpha)$. Together with the lower count this gives the limit, and
$A(x)\ge1$ permits exponentiation at every sufficiently large integer $N$ as
claimed.

This grade covers the frozen written solution and its application. It does
not certify every isolated sentence in the paper, a formalization, historical
claims, or ordinary-clone retention. No repository standing or publication
action is part of this grade.
