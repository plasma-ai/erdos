---
name: additive_combinatorics/left_to_solve_2026_erdos_790_lean/evidence/verify/statement_fidelity/report
title: "Problem 790 statement fidelity"
desc: |
  Review of statement fidelity for Problem 790.
created: 2026-12-22T04:48:26Z
updated: 2026-12-22T04:48:26Z
---

# Problem 790 statement fidelity

***

## Subject and independence

**Reviewer.** Independent mathematical statement reviewer, GPT-6, in a fresh
isolated context. I did not write the comparison, page or proofs, collaborate on
them, or build on the subject before this assignment. I tried to refute the
correspondence of each selected type, including its definitions, to the proposed
page and the supplied problem and claim texts.

**Examination.** 2026-12-22T04:38:21Z. The supplied extraction dates the corpus
freeze to 2026-12-22T04:26:24Z. The proposed page in that extraction carries
2026-12-22T04:37:10Z. I assessed that proposal as supplied, without assuming it
was already in the corpus at the earlier time.

**Read set.** I read exactly the six permitted files, unchanged as supplied.
The following paths identify the mathematical material in them.

- The card root is
  `library/additive_combinatorics/left_to_solve_2026_erdos_790_lean/`.
  I read module `Challenge` in `evidence/assets/comparator/Challenge.lean`
  and the selection in `evidence/assets/comparator/comparator.json` relative
  to that root, supplied as `Challenge.lean` and `comparator.json`.
- `subject.md` supplies the proposed `erdos_790.md` under that root, including
  its description, Statement, Source and Bears on, and the source locators.
  It supplies the following excerpts under
  `wiki/problems/additive_combinatorics/E0790/` in the integer-set convention.
  I read `_index.md` lines 25–64 (Statement and Formulation),
  `claims/2026_09_13_korsky.md` lines 38–52 and
  `claims/1975_01_01_choi_komlos_szemeredi.md` lines 31–42 (Claim).
- `verification.md` supplies `docs/verification.md`, including “A separate
  Lean formalization” items 5 and 7. I also read the supplied `LICENSE` and `NOTICE`.

I received no author deliberations, other reviews, standing assessments or
excluded communications. I used no other search or source. The basis is the
frozen extraction itself. I did not check its provenance against the originals.
All independent work below is mathematical. There is no computational check to
rerun.

## Restatement and clause verdicts

### Common objects and convention

**Faithful.** Lines 28–30 of `Challenge.lean` quantify over each member $a$ of
a finite integer set $B$ and each finite integer set $S$. Only $S$ contained
in $B$ after deleting $a$, of size at least two, is tested. Its integer sum
must differ from $a$. A forbidden tuple of length $r\ge3$ gives such an $S$
by taking its last $r-1$ entries. Conversely, enumerate $S$ in any order after
$a$. Distinctness holds across the whole tuple, and order cannot change the
sum. At $r=2$ equality contradicts distinctness. The Formulation excludes
empty sums. There is no positivity restriction or bound on the number of
summands beyond membership and distinctness.

I tried to separate the definitions with $7=1+2+4$ in $\{1,2,4,7\}$, where
no pair sums to another member. Both definitions reject it. Both also reject
$\{-1,0,1\}$ because $0=(-1)+1$. They allow $\{0\}$, $\{1,2\}$ and
$\{-1,1,3\}$ respectively despite the possible empty sum, $2=1+1$, and
$3=3+1-1$. These test the exclusions of empty sums, repetition and reuse of
the target. Neither the two-summand problem nor the real-set variant is the
subject of these declarations.

**Faithful.** Lines 32–38 ask, for every $n$-element integer set $A$, for
some $B\subseteq A$ satisfying that predicate and $|B|\ge k$. The witness
may depend on $A$. The returned natural number $l(n)$ is the greatest such
$k$ in $[0,n]$. The existence and extremal interpretation are derived below.
All five declarations use this same $l$.

### Selected types

1. **`Erdos790Short.lower`, lines 44–46. Faithful.** For every natural $n\ge2$,
   $l(n)\ge n/(1024(\log n)^2)$. The explicit real fraction prevents integer
   truncation. Exponentiation squares the natural logarithm, and the comparison
   casts $l(n)$ to a real. This is exactly the page's lower bound and suffices
   for the uniform implied constant in the Korsky claim. The unspecified
   asymptotic constant alone would not recover this numerical bound or cutoff.
2. **`OMA.disproof`, lines 48–51. Faithful.** There is no fixed real $c>0$
   and natural $N$ such that every natural $n\ge N$ satisfies
   $l(n)<n^{1-c}$. The negation has scope over existence and eventuality.
   Equivalently, for every $c>0$ and every $N$ there is some $n\ge N$ with
   $l(n)\ge n^{1-c}$. This fully answers the second question in its stated
   eventual convention. The stronger assertion of eventual failure in the
   claim needs a separate argument.
3. **`OMA.E790.main`, lines 53–54. Faithful.** There exist a real $C>0$ and
   natural $N$ such that every natural $n\ge N$ satisfies
   $l(n)\le C n/\log n$. The equivalence with the norm bound and the obstructing
   sequence in the upper half of the 1975 claim is derived below.
4. **`OMA.ratio`, lines 56–58. Faithful.** For every real $M$ there is a
   natural $N$ such that every natural $n\ge N$ satisfies
   $l(n)/\sqrt n\ge M$. The input filter is at infinity on naturals and the
   output filter is at positive infinity on reals. Replacing $M$ by $M+1$
   gives strict exceedance. For $n>0$ the ratio equals $l(n)n^{-1/2}$. This is
   the full limit asked for in the first question.
5. **`OMA.near_linear`, lines 60–63. Faithful.** For each real $\varepsilon>0$
   there exists a natural $N(\varepsilon)$ such that for every natural
   $n\ge N(\varepsilon)$, $n^{1-\varepsilon}\le l(n)$. The powers in
   `OMA.disproof` and `OMA.near_linear` have real base and real exponent. Subtraction
   can give zero or negative exponents. Values $\varepsilon\ge1$ are included
   and give a bound at most one for $n\ge1$, where a singleton always works.

At $n=0,1,2$ one may take $B=A$, so $l(n)=n$. Totalized real operations at
zero and division by $\log 1$ play no role. We can increase each eventual cutoff
$N$ to $\max(N,2)$. The explicit lower bound starts at two. At $n=2$,
$\log 2>1/2$ gives a lower bound smaller than $1/128$, consistent with $l(2)=2$.
Using $n=1,2$ to disprove an all-orders strict inequality would miss the
question's actual quantifier.

## Weakest steps

1. **Extremum and attainment.** For each $A$, write $m(A)$ for the maximum
   cardinality of an admissible subset. The empty set works, and there are
   finitely many subsets. For every $n$ there exists an $A$ of that size,
   for instance the integers in $[0,n)$. Thus the values $m(A)$ form a
   nonempty subset of $\{0,\ldots,n\}$, even though the family of sets may be
   infinite. Its minimum $d$ is attained. `Guarantees n k` holds exactly when
   $k\le d$. In particular zero works and `Nat.findGreatest` with inclusive
   bound $n$ returns $d$. No fallback or larger unbounded maximum is possible.
   This also gives, for any real threshold $t$, the equivalence between
   $l(n)\ge t$ and every $A$ having a witness of size at least $t$, with
   rounding automatic. Dually $l(n)\le t$ means some $A$ has every admissible
   subset of size at most $t$. Ordering that $A$ arbitrarily gives a sequence
   of distinct entries. Each subset occurs as a subsequence in inherited
   order, and forgetting order recovers a set of the same size. Thus the
   upper estimate really does yield the existential sequence for each large
   $n$. No single sequence for all $n$ is required.
2. **Big O and comparison of estimates.** The norm inequality is eventually
   $|l(n)|\le C_0 |n/\log n|$ for a single real constant. On $n\ge2$ the left
   argument is nonnegative and the right argument positive. Taking
   $C=\max(1,C_0)$ gives the page's positive constant. Conversely the page's
   estimate gives the norm bound there. Dividing the two bounding expressions
   in the order upper over lower gives exactly $1024 C\log n$ on their common
   tail. This checks the description and final sentence. It gives no matching
   order of growth for $l(n)$, no optimal constant and no claim that $l(n)$
   is separated from either bound by that factor. It also gives
   $l(n)/n\le C/\log n\to0$, excluding a uniform positive linear fraction.
3. **Power and limit consequences.** Put $t=\log n$. Dividing the explicit
   lower expression by $n^{1-\delta}$ for fixed $\delta>0$ gives
   $e^{\delta t}/(1024t^2)\ge\delta^3t/(6\cdot1024)$ by the exponential
   series. This tends to infinity. Taking $\delta=1/2$ gives the ratio
   limit. Taking any fixed $\delta=c>0$ yields eventual failure of the strict
   proposed upper bound, including equality as a failure. It also gives the
   near-linear estimate. For $n\ge2$, $1\le l(n)\le n$, so
   $u(n)=1-\log(l(n))/\log n\ge0$. For each $\varepsilon>0$, near-linearity
   gives $u(n)\le\varepsilon$ eventually, hence $u(n)\to0$ and
   $l(n)=n^{1-u(n)}$. Conversely any lower exponent $1-o(1)$ implies the
   stated eventual inequality for each fixed $\varepsilon>0$.

## Strongest attack

I tested whether denying an eventual strict inequality had been used to assert
its eventual failure. The distinction survives even if one retains the ratio
limit and upper estimate. For $n\ge3$ consider an auxiliary integer-valued
function equal to $\lfloor n/\log n\rfloor$ on even $n$ and
$\lfloor n^{2/3}\rfloor$ on odd $n$. Both branches divided by $\sqrt n$
tend to infinity and both are eventually at most $n/\log n$. For each fixed
$c>0$, the even branch reaches $n^{1-c}$ eventually along the evens since
$n^c/\log n\to\infty$ and flooring costs at most a factor of two there.
The odd branch stays below $n^{3/4}$. Thus the disproof's quantifiers alone,
even with those two estimates, would leave a gap for $c=1/4$.

The auxiliary function only tests the logical implication. The page gives
the weaker negation exactly its own scope. The separate
`OMA.near_linear` supplies the stronger tail assertion, also derived in step 3.
The cutoff may depend on $c$. A single cutoff for every $c>0$ would force
$l(n)\ge n$ there by letting $c$ decrease to zero at fixed $n>1$, contradicting
the upper estimate. No such uniform cutoff occurs.

## Checklist

These findings apply to each of the five statement comparisons above. They
concern the reviewed types and deductions, with proof bodies outside scope.

- **Quantifiers and scope.** Clear. All sets at each eligible size are covered
  for a lower guarantee. An upper obstruction exists at each sufficiently
  large size. No density exception or replacement of a limit by a limsup.
  The separate tail quantifiers and small sizes are checked above.
- **Circularity.** Clear. The extremum follows from finite cardinalities and
  nonemptiness. No induction, termination assumption or use of a target as
  its own justification enters the comparison.
- **Model and convention changes.** Clear. The tuple and subsequence transfers
  work in both directions. No averaged or relaxed objects, changed domain or
  axiom-system classification is used.
- **Finite and statistical overreach.** Clear. Small sets and the auxiliary
  function test possible misreadings. The general deductions use no sampling,
  averaging, correlation assumption or extrapolation from examples.
- **Uniformity.** Clear. The lower constant is absolute. The upper constant
  and its cutoff are independent of $n$. Ratio and power cutoffs can vary
  with the requested threshold or exponent. No exchange of limits is needed.
- **Extremal conclusions.** Clear. The minimum and maximum are attained in
  subset cardinalities. The logarithmic factor was calculated in the ratio
  of the displayed bounds. Sharpness is unclaimed.
- **Consequences and composition.** Clear. The three rederivations and
  separation test account for the hypotheses, order of quantifiers and
  individual conclusions. No unproved assertion from either claim excerpt
  was needed as a premise for fidelity.
- **Computation.** Inapplicable. No numeric routine, bracket, search cap,
  harness, exit status or computational certificate underlies this review.
- **Reproduction.** Inapplicable. The proposal gives no rerun or gate claim.
  I rely on no cached or live run. The examples and symbolic calculations
  are given directly.
- **Source and verdict fidelity.** Clear for the supplied mathematical texts.
  The names and source mapping agree with the supplied locators. The original
  papers and proof files were not in the read set. No verifier ruling was
  supplied or used. Verdict words below apply solely to statement fidelity.

## Premises and limits

There is no consumed local theorem or standing row, external literature
premise, or batch acceptance order. The problem and two claim excerpts are
comparison targets. I checked their stated mathematical content, without
inspecting the original papers or their proofs. The deductions about what
the bounds imply take the displayed bounds as hypotheses. I assume ordinary
Lean and Mathlib meanings for finite sets, `Nat.findGreatest`, coercions,
real arithmetic, filters and asymptotic notation.

For item 7, the supplied challenge imports only Mathlib. Its five theorem
names exactly match the configuration for `Challenge` and `Solution`. The
configuration lists no separate definitions, permits `propext`, `Quot.sound`
and `Classical.choice`, and disables `enable_nanoda`. The three definitions
were checked here as written. Configuration alone cannot establish equality
of definitions reached in `Solution`. All five challenge proofs are placeholders.

For traceability, the following locators are reported in the extraction and
were **not independently inspected**.

- Relative to the card, `evidence/assets/erdos_790_formalization.tar.gz`
  supplies files with prefix `proofs/Erdos790.erdos_790.`. The suffix
  `parts.iii.lean` supplies `l_lower_log_sq` at lines 271–272 and the
  disproof at 338. `variants.upper_bound.lean` gives the upper target at
  291. `parts.ii.lean` and `variants.near_linear.lean` each supply an
  `OMA.solution` at 338. `evidence/assets/assembly/LowerSuffix.lean`
  provides the lower alias and distinct comparison names.
- `evidence/assets/formal_conjectures.tar.gz` supplies
  `FormalConjectures/ErdosProblems/790.lean` (definitions at 44–54 and
  the ratio type at 74–75, the proposition negated by `OMA.disproof`
  at 81–83 and the near-linear type at 104–106), `lean-toolchain`
  (Lean 4.33.1), `lakefile.toml` and `lake-manifest.json`.

I did not establish elaboration, assembly, identity to the original sources,
proof correctness, comparison success, actual axiom use, kernel replay or
release conditions. No receipt or solution module was read.

## Verdict and grading

**Statement fidelity — refutation-failed** for each of the five selected types
against its page clause and for the shared definitions. The page fully covers
the supplied Korsky claim in the sense of implying its bound and all stated
consequences. Both subsidiary questions of Problem 790 are fully answered,
affirmatively then negatively. The open-ended estimate receives two-sided
bounds with a logarithmic gap. Exact asymptotic order is not established.

**1975 claim — partial direct coverage.** Only its upper estimate is a selected
type. The stronger explicit lower estimate does imply its lower order
asymptotically. With $t=\log n$, the ratio to the 1975 lower expression is
$e^{t/2}\sqrt{\log t}/(1024 t^{5/2})$, which tends to infinity by the same
cubic exponential bound. This implication is separate from the list of
declarations and does not certify the 1975 proof.

This is a statement review under items 5 and 7. A distinct grader must assess
the review and independence. No proof acceptance is asserted.
