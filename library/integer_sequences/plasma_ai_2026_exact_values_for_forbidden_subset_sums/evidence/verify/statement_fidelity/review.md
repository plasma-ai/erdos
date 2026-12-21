---
name: integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/statement_fidelity/review
title: "Statement-fidelity review of the Problem 361 targets"
desc: |
  The statement review of 2026-12-17 on the 14 Problem 361 targets.
  Its verdict is refutation-failed for statement fidelity.
created: 2026-12-17T10:32:55Z
updated: 2026-12-17T10:32:55Z
---

# Statement-fidelity review of the Problem 361 targets

***

## Subject and independence

**Reviewer.** An independent statement-fidelity reviewer working in a fresh
context. I was given only the assignment and operating instructions that say
where the material lies. I took no part in writing the claim, the problem page,
the result pages or the Lean development, and I have not seen the context in
which they were written. Model: Claude Opus 5.5. A distinct grader grades this
report.

**Date of examination.** 2026-12-17 (UTC).

**Corpus subject**, frozen 2026-12-17T09:47:27Z:

- `library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/assets/statement_fidelity/mathematical_subject.md`
- `library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/assets/statement_fidelity/Challenge.lean`

**External source.** The separate repository `plasma-ai/erdos-361` at commit
`8b694c97b1548c8f855ced9965060e7a826b15f6`, on Lean and Mathlib `v4.36.0`. Of
that tree I read `Challenge.lean` and nothing else.

**Claim scope and convention.** The claim is the Claim and Covers paragraphs of
the claim page, as the subject reproduces them. I read them against the
problem's Statement and Formulation and against the Statements of the four
result pages (`exact_counts`, `asymptotics`, `gcd_tables`, `reciprocals`), all
reproduced in the subject. The convention is as follows. $f_c(n)$ is the largest
size of a set $A\subseteq\{1,\dots,\lfloor cn\rfloor\}$ such that no subset of
$A$ sums to $n$. The empty subset counts, and an empty family has maximum $0$.
The second question is read as whether $f_c(n)/n$ fails to converge. The Lean
file fixes its own conventions, and this review decides whether they agree with
the claim's words.

**Material allowed.** The assignment; the two subject files; `Challenge.lean`
in the extracted external tree; the sources of Mathlib and of Lean's core
library at the pinned revisions, for the names that the statements reach;
`docs/verification.md` in full, `docs/anatomy.md` sections "Tiers" and "Problems
and claims", and `docs/lean_authoring.md` sections "Statement fidelity and data
discipline" and "Statement fidelity and validation", all at the corpus commit of
2026-12-17T09:47:27Z.

**Material actually read.** All of the above, the rule pages through
`git show` of the named commit and paths. The Mathlib and Lean files read are
listed under Premises.

**Frozen subject unchanged.** I read the two subject files at their paths in the
working tree. The corpus copy of `Challenge.lean` is byte-identical to
`Challenge.lean` in the extracted external tree; I checked this by byte
comparison. The assignment allows no git command on the subject paths, so I
could not compare them with the freeze commit myself. I rely on the assignment's
identification and on the subject's header, "Frozen 2026-12-17T09:47:27Z".

**Exclusions and exposure.** No excluded text about the subject reached me. I
disclose the following for the grader's ruling.

1. `git show` prints a whole rule page, and the tool displayed the opening of
   `docs/anatomy.md` and `docs/lean_authoring.md` outside the allowed sections:
   the front matter, the description, and the first paragraphs on repository
   layout and on the build loop. I also listed the section headings of both
   pages to find the allowed sections. This text is general rules and holds no
   text about this subject.
2. In the extracted tree, the package folder is a symbolic link to a folder
   outside the extracted tree. I listed the top of `.lake` and Mathlib's
   `Mathlib/Computability` folder. I did not read the tree's Lake manifest,
   which is outside the read set, so I take the Mathlib revision from the
   operating instructions.
3. The module documentation of `Challenge.lean`, an allowed file, carries author
   prose: a summary of the claim, a citation of an arXiv preprint, and mentions
   of a `formal-conjectures` statement, of `scripts/StatementCheck.lean`, of
   `Solution.lean` and of Comparator. I followed none of these, and nothing in
   the verdict rests on them.
4. I made no search, used no network and exchanged no messages.

**Computation.** None is retained or relied on. I wrote a script of exact
definition checks to keep in `util/` beside this report, and later in the
scratch directory. The environment refused both writes, so no code ran. It also
refused the write of this report to its path, and the report was delivered as
text. This is a purely mathematical source review, and the small cases below
are worked by hand.

## Restatement

### Definitions unfolded to imported names

In what follows, subtraction in ℕ truncates at 0 and division in ℕ floors. A
division by zero is 0 in ℕ, ℚ and ℝ. `⌊x⌋₊` is Mathlib's `Nat.floor`: the
greatest natural $m$ with $m\le x$ when $x\ge0$, and $0$ when $x\le0$
(`Nat.floor_of_nonpos`). The numbers $q$, $k$, $p$, $e$ are natural numbers.

- **`Avoids A n`**: every `B ∈ A.powerset` has `∑ b ∈ B, b ≠ n`. This includes
  the empty subset, so no `A` avoids `0`.
- **`maximumSize c n`** ($c\in\mathbb Q$) and **`maximumSizeReal c n`**
  ($c\in\mathbb R$): `Finset.sup` of `Finset.card` over the subsets `A` of
  `Finset.Icc 1 ⌊c * n⌋₊` with `Avoids A n`. `Finset.sup` folds `⊔` from `⊥`,
  which on ℕ is `max` from `0`. So the value is the largest size of
  $A\subseteq\{1,\dots,\lfloor cn\rfloor\}$ with no subset sum $n$, or $0$ if
  there is none. For $n\ge1$ the empty set qualifies. For $n=0$ nothing
  qualifies, and the value is $0$. For $c>0$ we have $cn\ge0$, so `⌊c n⌋₊` is
  the usual floor. At a rational $c$ the ℚ and ℝ floors are the same natural
  number, so the two maxima agree. The local lattice-instance attribute and
  `classical` only choose instances: a supremum in ℕ and the membership of a
  filter do not depend on that choice.
- **`strictMaximumSize k n`**: the same with endpoint `(n - 1) / k`, that is, the
  positive integers $m<n/k$ when $n,k\ge1$ (since $m<n/k\iff mk\le n-1$).
- **`leastNondivisor n`**: `Nat.find` for `2 ≤ d ∧ (n = 0 ∨ ¬ d ∣ n)`. This is
  the least $d\ge2$ not dividing $n$. Since $1\mid n$, it is the least positive
  non-divisor $q(n)$ when $n\ge1$. Its value at $n=0$ is $2$.
- **`reciprocalCoefficient k n`** $=1/(k\cdot\min(q(n),k+1))$ in ℚ.
- **`bandDensity k s`**
  $=\sum_{j=1}^{k}\max(0,\min(s,j/k)-j/(k+1))$ in ℝ.
  **`rampDensity p s`** $=\frac1p\sum_{j=0}^{p-1}\max(0,s-j/(p-1))$. Here the
  elaborator casts at the leaves, so the denominator is the real $p-1$, which is
  at least 1 for a prime $p$.
  **`constructionDensities s n`** is the union of
  $\{\text{bandDensity}(k,s):k\ge1\}$,
  $\{\text{rampDensity}(p,s):p\text{ prime},p\nmid n\}$ and
  $\{s/p^e:p\text{ prime},e\ge2,p^e\nmid n\}$.
  **`constructionCoefficient s n`** is `sSup` of that set in ℝ. In Mathlib
  (`Real.sSup_def`), this is the least upper bound when the set is nonempty and
  bounded above, and $0$ otherwise. Weakest step 1 shows that it is the least
  upper bound for every $s>0$.
- **`leadingCoefficient c n`**: if $c\le1/2$, `constructionCoefficient c n`; if
  $1/2<c<1$, $c-1/2+$`constructionCoefficient (1 - c) n`; otherwise $c-1/2$.
- **`intervalSlope c`** $=c-1/(\lfloor1/c\rfloor_+ +1)$.
  **`intervalRoot c n`** $=\sqrt{2(1-\lfloor1/c\rfloor_+c)n}$ with `Real.sqrt`.
  This function is `NNReal.sqrt` of `Real.toNNReal`, so it is $0$ on negatives.
  Here $k=\lfloor1/c\rfloor\le1/c$ gives $1-kc\ge0$, so the square root is never
  clipped. **`squareRootCorrection c n`** is `intervalRoot c n` if
  $c<1/2$ and `leadingCoefficient c n = intervalSlope c`, and $0$ otherwise.
- **Codes.** `NonnegRatCode` is ℕ × ℕ, and `decode (a, b)` $=a/(b+1)$ in ℚ.
  Every nonnegative rational has a code, and the decoded value is positive
  exactly when $a\ge1$. `computedTableAt t g` decodes entry `g` of the list `t`
  (indices from 0), or `(0, 0)`, that is $0$, beyond its end
  (`Option.getD`). The input type is a pair of codes, and the output type is
  ℕ × ℕ × `List NonnegRatCode`.
- **`Computable f`** (Mathlib) is `Partrec (f : α →. σ)`. That is,
  `Nat.Partrec` holds of the function taking $n$ to the encoding of $f(a)$
  whenever $n$ decodes to $a$, through the `Primcodable` instances of the
  types. For products and lists these are the standard `Primcodable.prod` and
  `Primcodable.list`. A total `f` with this property is a total computable
  function in the usual sense.
- **`Exact.extend n x S`** $=S\cup\{x+s:s\in S,\ x+s\le n\}$.
  **`Exact.search n m count S`** is defined by structural recursion on $m$. At
  $m=0$ it is $0$ if $n\in S$ and `count` otherwise. At $m+1$ it is $0$ if
  $n\in S$, and otherwise the larger of `search n m count S` and
  `search n m (count + 1) (extend n (m + 1) S)`.
  **`finiteMaximum m n`** $=$ `search n m 0 {0}`.
- **`Counts.directValue c n`** (the page's $D$). If $c<1/6$, it is
  `(outerDirectCounts c n).1`. Else, if $5/6<c<1$, it is
  `(outerDirectCounts (1 - c) n).2`. Otherwise it is `sixthValue c n`, which is
  `⌊c * n⌋₊ - (n + 1) / 2` if $c\ge1$, `(sixthCounts c n).1` if $c\le1/2$, and
  `(sixthCounts (1 - c) n).2` otherwise.

  These definitions reach the following: `outerDirectCounts`, `SmallTargets`,
  `outerModulus`, `smallCounts`, `outerValue`, `outerBandLow`, `outerBandHigh`,
  `outerRows`, `outerRowList`, `Row.Valid`, `Row.low` and `Row.high`, and
  `sixthCounts` with the tables below it (`middleDirectCounts`,
  `middleClosedCounts`, `fifthsBridgeCounts`, `middleCounts`,
  `finalSwitchCounts`, `centralCounts`, `eighthCounts`, `thirdRangeCounts`,
  `thirdSideCounts`, `thirdBridge`, `thirdTable`, `thirdCounts`, `thirdValue`,
  `twoThirdsValue`, `thirdOuterValue`, `tenSideRealLow` and `tenSideRealHigh`,
  `earlyCounts`, `earlyMultipleCounts`, `fourthCounts`, `fourthTableLow` and
  `fourthTableHigh`, `fifthCounts`, `fifthLow`, `fifthHigh`, `orderFiveCounts`,
  `residueValue`, `directOffThirty`, `tenthsValues`). They also reach the
  helpers in `Reciprocal` (`davisValue`, `intervalFloor`, `complementValue`,
  `complementBonus`, `triangularInverse`, the `outer*` counts, `sevenCount`,
  `sevenMoreCount`, `fifthEleven`, `fifthThirteen`, `finalRampCount`,
  `rampFiveCount`, `rampFiveMoreCount`), and `leastNondivisor`, `bandJoin`
  and `bandBaseline`.

  The imported operations they use are ℕ arithmetic and divisibility tests,
  `Nat.sqrt` (in `triangularInverse`), sums over ranges, `Finset.lcm`, and
  `Finset.sup` over explicit finite sets of row formulas. They also use
  `Nat.find` (through `leastNondivisor`), `Nat.floor` and `Nat.ceil` of real
  products and reciprocals, and comparisons of the real cutoff with rational
  constants. Searching the file shows that none of them names `maximumSize`,
  `maximumSizeReal`, `strictMaximumSize`, `sSup`, `leadingCoefficient`,
  `constructionCoefficient` or anything in `Exact`. `Exact` is declared after
  `Counts`, so Lean could not let `Counts` refer to it.
  `open scoped Classical` in `Counts` and the local `Nat.AtLeastTwo 2` instance
  select instances of decidability and of a `Prop`-valued class only
  (`Nat.AtLeastTwo` is a `Prop`). They change no value.

The result page `exact_counts` defines $D$ by reference to these functions of
the held file. For that reason I unfold the selection rule and every primitive
that $D$ reaches, but not the case formulas inside the tables. Those formulas
are $D$ by definition. Whether they equal $f_c$ is the theorem, which is not
under review.

### The fourteen targets in ordinary words

Write $f_c=$ `maximumSizeReal c` (equal to `maximumSize c` at rational $c$),
$L_c(n)=$ `leadingCoefficient c n`, $R_c(n)=$ `squareRootCorrection c n` and
$q=q(n)$.

1. `gcd_table_approximation`. For all rationals $c,\varepsilon>0$ there are
   integers $Q,N\ge1$ and $T:\mathbb N\to\mathbb Q$ such that
   $|f_c(n)/n-T(\gcd(n,Q))|\le\varepsilon$ for every $n\ge N$.
2. `real_gcd_table_approximation`. The same for all reals $c,\varepsilon>0$,
   with $T$ still rational-valued.
3. `limiting_profile`. For real $c>0$ there is exactly one
   $h:\mathbb N\to\mathbb R$ with two properties. (a) For every
   $\varepsilon>0$ there are $Q\ge1$ and $T:\mathbb N\to\mathbb Q$ with
   $|h(n)-T(\gcd(n,Q))|\le\varepsilon$ for every $n\ge0$. (b) For every
   $\varepsilon>0$ there is $N\in\mathbb N$ with
   $|f_c(n)/n-h(n)|\le\varepsilon$ for $n\ge N$, where $f_c(0)/0=0$.
4. `computed_gcd_table_approximation`. There is a total computable map from
   pairs of codes to triples (Q, N, list) with the following property. Whenever
   the codes decode to positive rationals $c,\varepsilon$, the output has
   $Q\ge1$, $N\ge1$ and list length $Q+1$, and
   $|f_c(n)/n-t(n)|\le\varepsilon$ for every $n\ge N$, where $t(n)$ is list
   entry $\gcd(n,Q)$, decoded.
5. `computed_real_gcd_table_approximation`. There is a total computable map of
   the same types with the following property. For every pair of codes that
   decode to positive $r,\varepsilon$, and every real $c>0$ with
   $|c-r|\le\varepsilon/3$, the output has $Q\ge1$, $N\ge1$ and length $Q+1$,
   and $|f_c(n)/n-t(n)|\le\varepsilon$ for $n\ge N$. The output depends on the
   codes only, so it serves every such $c$ at once.
6. `reciprocal_leading_term`. For an integer $k\ge1$ and a rational
   $\varepsilon>0$ there is $N\ge1$ such that, for every $n\ge N$, the maximum
   over $\{1,\dots,\lfloor n/k\rfloor\}$, divided by $n$, lies within
   $\varepsilon$ of $1/(k\min(q,k+1))$.
7. `strict_reciprocal_leading_term`. The same over
   $\{1,\dots,\lfloor(n-1)/k\rfloor\}$.
8. `leading_term`, which unfolds `LeadingTerm`. For all reals $c,\varepsilon>0$
   there is $N\ge1$ with $|f_c(n)/n-L_c(n)|\le\varepsilon$ for $n\ge N$.
9. `maximumSizeReal_no_limit`. For $0<c<1$ there is no real $L$ such that
   $f_c(n)/n\to L$ as $n\to\infty$ in ℕ.
10. `maximumSizeReal_eq_of_one_le`. For real $c\ge1$ and $n\ge1$,
    $f_c(n)=\lfloor cn\rfloor-\lfloor(n+1)/2\rfloor$ in ℕ. Here
    $\lfloor(n+1)/2\rfloor=\lceil n/2\rceil$, and since
    $\lfloor cn\rfloor\ge n\ge\lceil n/2\rceil$ nothing is truncated.
11. `eventual_exact`. For real $c>0$ there is $N\ge1$ with $f_c(n)=D(c,n)$ for
    every $n\ge N$.
12. `square_root_bound`. For real $c>0$ there are a real $C$ and $N\ge1$ with
    $|f_c(n)-(L_c(n)n+R_c(n))|\le C$ for every $n\ge N$.
13. `reciprocal_exact`. For $k\ge1$ there is $N\ge1$ such that every $n\ge N$
    satisfies two equations. The strict maximum equals
    `davisValue k n ((n - 1) / k)`, and the inclusive maximum equals
    `davisValue k n (n / k)`. Here `davisValue k n E` is $\lfloor n/2\rfloor$ if
    $k=1$, otherwise $\lfloor E/q\rfloor+q-2$ if $q\le k$, and otherwise
    $\lfloor n/k\rfloor-\lfloor(n-\lfloor k(k+1)/2\rfloor)/(k+1)\rfloor+k-2$,
    computed in ℕ.
14. `all_targets`. For real $c>0$ and every $n\in\mathbb N$,
    $f_c(n)=$ `finiteMaximum` $(\lfloor cn\rfloor,n)$.

### The claim in my words

For each real $c>0$, $f_c(n)$ is given by the stated function $D(c,n)$ for all
$n$ beyond a threshold that depends on $c$ and is not given. $f_c(n)$ is also
given, for every $n\ge0$, by a separate finite recursion on the endpoint. For
$c\ge1$ the value is $\lfloor cn\rfloor-\lceil n/2\rceil$ for every $n\ge1$. For
$0<c<1$, $f_c(n)/n$ has no real limit. $f_c(n)=nL_c(n)+R_c(n)+O_c(1)$, and
$f_c(n)/n-L_c(n)\to0$. The four `gcd_tables` items give gcd-indexed rational
approximations: existence, a unique limiting profile, and computability from
rational codes. The three `reciprocals` items give leading terms and exact
values at $c=1/k$ for the inclusive and the strict endpoint.

The Covers paragraph says five things. The formula of the first item covers
every fixed $c>0$ and all large $n$. It supplies no numerical threshold. The
$c\ge1$ value implies $f_c(n)/n\to c-1/2$. Together with nonconvergence below 1,
this answers the second question on the page's reading. The reciprocal counts
treat the book's strict endpoint.

## Findings on the targets and the Covers paragraph

### The fourteen rows

1. **`gcd_table_approximation` against `gcd_tables` 1: faithful.** The
   quantifier order is the page's: $c,\varepsilon$ come first, then $Q,N,T$.
   Both $Q$ and $N$ are positive, $T$ is a total ℚ-valued function on ℕ, and
   the bound is weak, as on the page. Since $n\ge N\ge1$, there is no division
   by zero. The statement has content: for each divisor $g$ of $Q$, the set
   $\{n\ge N:\gcd(n,Q)=g\}$ is infinite (take $n=g(1+mQ)$). So one table entry
   must $\varepsilon$-approximate $f_c(n)/n$ on infinitely many targets.
2. **`real_gcd_table_approximation` against `gcd_tables` 2: faithful.** $c$ and
   $\varepsilon$ are real, and the table is ℚ-valued, cast into ℝ: "still with
   a rational table".
3. **`limiting_profile` against `gcd_tables` 3: faithful.** `∃!` is
   `∃ h, P h ∧ ∀ y, P y → y = h` (Mathlib `ExistsUnique`), and equality of
   functions is equality at every $n$. The approximation by $T(\gcd(n,Q))$
   holds "for all $n\ge0$", since gcd(0, Q) = Q. The tail condition uses a
   natural $N$, possibly $0$, and division by zero gives zero, both as the page
   says. Uniqueness is not vacuous and fixes $h$ at every $n$, including
   $n=0$ (weakest step 2).
4. **`computed_gcd_table_approximation` against `gcd_tables` 4: faithful.**
   The input is two codes and the output is two naturals and a list. The coding
   is $a/(b+1)$, the list is indexed from 0, and reading past the end gives
   zero. The length is $Q+1$. "Positive $c,\varepsilon$" appears as
   `0 < decode`, and the conclusions are those of item 1. Mathlib's
   `Computable` on these `Primcodable` types is total computability in the
   usual sense. For $n\ge N\ge1$ the index $\gcd(n,Q)$ lies in $[1,Q]$: "only
   indices through $Q$ are needed".
5. **`computed_real_gcd_table_approximation` against `gcd_tables` 5:
   faithful.** The quantifier order `∃ run, ∀ c x, …` makes the output
   independent of $c$, as "for every real $c>0$ with $|c-r|\le\varepsilon/3$"
   requires. The hypothesis is the weak $\le\varepsilon/3$, and $c>0$ is
   required. The target also asserts list length $Q+1$, which item 5's sentence
   does not restate. This adds no content. A run that meets item 5 without that
   clause can be composed with "keep the first $Q+1$ entries and pad with
   $(0,0)$", which is primitive recursive and leaves the entries at indices
   $0,\dots,Q$ unchanged. Only those indices are read, so the two existential
   statements are equivalent. No change to the sentence is needed.
6. **`reciprocal_leading_term` against `reciprocals` 1: faithful.** The
   endpoint is `⌊(1/k) * n⌋₊` in ℚ, that is $\lfloor n/k\rfloor$, the
   inclusive endpoint. $\varepsilon$ is rational and positive. The threshold
   is a positive integer, with $n\ge N$ ("including the threshold"). The
   coefficient is $1/(k\min(q,k+1))$, with $q$ the least positive non-divisor
   when $n\ge1$.
7. **`strict_reciprocal_leading_term` against `reciprocals` 2: faithful.** The
   endpoint is $\lfloor(n-1)/k\rfloor$, which is the book's "integers less than
   $n/k$". The rest is as in row 6.
8. **`leading_term` against `asymptotics` 1: faithful.** $L_c(n)$ is the
   page's three-case function. $H_s(n)$ is the true supremum of the page's
   three sets, with the same summation ranges, the same prime and
   prime-power conditions on $n$, and $e\ge2$ (weakest step 1). $N$ depends
   on $c$ and $\varepsilon$, as on the page.
9. **`maximumSizeReal_no_limit` against `asymptotics` 3: faithful.**
   `¬ ∃ L : ℝ, Tendsto … atTop (nhds L)` is "no real limit". The value at
   $n=0$ does not affect a limit along `atTop`.
10. **`maximumSizeReal_eq_of_one_le` against `exact_counts` 2: faithful.** The
    target holds for every $c\ge1$ and $n\ge1$, with
    $(n+1)/2=\lceil n/2\rceil$ and no truncation. Hand checks at $c=1$: for
    $n=1,\dots,5$ the formula gives $0,1,1,2,2$. These are the true maxima:
    $\emptyset$, $\{1\}$, $\{1\}$, $\{1,2\}$ and $\{1,2\}$, and no larger set
    avoids $n$ (for $n=5$, the pairs $\{1,4\},\{2,3\}$ and the element $5$
    exclude a third element). At $c=3/2$, $n=2$ the formula gives
    $3-1=2$, attained by $\{1,3\}$.
11. **`eventual_exact` against `exact_counts` 1: faithful.** `directValue`
    selects exactly the columns the page names. At $c\ge1$ it gives the item-2
    expression with ℕ subtraction. For $0<c<1$, with $s=\min(c,1-c)$, it uses
    `outerDirectCounts` when $s<1/6$ and `sixthCounts` when
    $1/6\le s\le1/2$, taking the first entry for $c\le1/2$ and the second
    otherwise. The boundaries agree: at $c=1/6$ and $c=5/6$, $s=1/6$ goes to
    `sixthCounts` with the first and the second entry respectively, and at
    $c=1/2$ the first entry. Real arithmetic makes $1-5/6=1/6$ exact. The
    threshold is existential and positive.
12. **`square_root_bound` against `asymptotics` 2: faithful.** The quantity is
    $|f_c(n)-nL_c(n)-R_c(n)|$. $R_c(n)$ is
    $\sqrt{2(1-\lfloor1/c\rfloor c)n}$ exactly when $c<1/2$ and
    $L_c(n)=c-1/(\lfloor1/c\rfloor+1)$, and $0$ otherwise, as on the page.
    $C$ and $N$ depend on $c$ ("bounded error at fixed $c$").
13. **`reciprocal_exact` against `reciprocals` 3: faithful.** One threshold
    serves both endpoints, and `davisValue` matches the page's three cases.
    The ℕ subtractions are exact in the relevant range. With $q\ge2$,
    $\lfloor E/q\rfloor+q-2$ needs no truncation. When $q>k$, every integer up
    to $k$ divides $n$, so $n/k$ is an integer, and
    $D\le\lfloor n/(k+1)\rfloor\le n/k$. The inner subtraction
    $n-k(k+1)/2$ truncates only when $n<k(k+1)/2$. With $q>k$ this happens
    only at $k=2$, $n=2$, because $\mathrm{lcm}(1,\dots,k)\ge k(k+1)/2$ for
    $k\ge3$. It concerns finitely many $n$, so the two existential-threshold
    statements are equivalent.
14. **`all_targets` against `exact_counts` 3: faithful.** The page's recurrence
    starts at $(\lfloor cn\rfloor,0,\{0\})$, returns $0$ if $n\in S$, returns
    $a$ at $m=0$, and otherwise takes the larger of $(m-1,a,S)$ and
    $(m-1,a+1,S\cup\{s+m:s\in S,s+m\le n\})$. That is `search` with the Lean
    successor index shifted by one. The equality is between functions, so it
    holds at every $n$, including $n=0$, where both sides are $0$. Hand trace at
    $(M,n)=(3,3)$: taking $3$ puts $3$ in $S$, giving 0. Without $3$, the
    branches over $\{1,2\}$ give $1$ (taking both puts 3 in $S$), so the value
    is $1=f_1(3)$.

### The Claim paragraph

- "For fixed real $c>0$ let $f_c(n)$ be the maximum number …": this is
  `maximumSizeReal`, and it agrees with the Statement's set. Faithful.
- "… an arithmetic formula for $f_c(n)$ for all sufficiently large positive
  integers $n$, and a separate finite recurrence for every target": these are
  rows 11 and 14. Faithful. $D$ reaches no extremal function and no search
  (strongest attack).
- "For $c\ge1$ the value is $\lfloor cn\rfloor-\lceil n/2\rceil$ for all
  positive $n$": row 10. Faithful.
- "For $0<c<1$ the sequence $f_c(n)/n$ has no limit": row 9. Faithful. Since
  $0\le f_c(n)/n\le c$ for $n\ge1$, there is no infinite limit either.
- "The asymptotic formula includes a square-root correction and leaves a
  bounded error at fixed $c$": rows 8 and 12. Faithful.
- "The other results give rational approximations and the reciprocal
  formulas": rows 1 to 7 and 13. Faithful.

The descriptive sentences on `exact_counts` that define $D$ also hold. For
$0<s\le1/2$ and $n\ge1$,
$n-\lfloor(1-s)n\rfloor-1=n-(n+\lfloor-sn\rfloor)-1=\lceil sn\rceil-1$. In ℕ
there is no truncation, since $\lfloor(1-s)n\rfloor\le n-1$. At an integral
$sn$ this is $\lfloor sn\rfloor-1$, so the parameters differ by one. "They use
cutoffs, arithmetic and divisibility tests, independently of the finite search"
is true of every definition $D$ reaches.

### The Covers paragraph, sentence by sentence

1. "The arithmetic formula gives the size for every fixed positive real cutoff
   and all sufficiently large targets." **True of the targets.** This is
   `eventual_exact`, with $c$ fixed before $N$.
2. "It supplies no numerical threshold." **True.** $N$ is existential in
   `eventual_exact`. The effective $N$ in rows 4 and 5 belongs to the
   approximations, not to the exact formula, so the sentence does not
   understate.
3. "The exact value for $c\ge1$ implies $f_c(n)/n\to c-1/2$." **True as a
   consequence.** $|\lfloor cn\rfloor/n-c|\le1/n$ and
   $|\lceil n/2\rceil/n-1/2|\le1/(2n)$. No target states this limit
   separately; it follows from row 10, and also from row 8, where
   $L_c=c-1/2$ for $c\ge1$.
4. "Together with nonconvergence below one this answers the second question on
   the problem page's reading of irregularity." **True.** The reading is
   whether $f_c(n)/n$ fails to converge. Row 9 says it fails for $0<c<1$, and
   sentence 3 says it converges for $c\ge1$. So the question is answered for
   every $c>0$: irregular exactly when $c<1$. The sentence claims no more.
5. "The reciprocal counts also treat the strict inequality in the book."
   **True.** Rows 7 and 13 cover the strict endpoint $\lfloor(n-1)/k\rfloor$.
   For $k\ge2$ they also give nonconvergence there: odd $n$ give
   $1/(2k)$, and multiples of $\mathrm{lcm}(1,\dots,k)$ give $1/(k(k+1))$.
   For $k=1$ the value is $\lfloor n/2\rfloor$.

The Covers paragraph claims no more of the Statement than the targets settle. It
does not omit a limitation that accuracy needs: the dependence of thresholds on
$c$ is carried by "fixed", and their non-effectivity by sentence 2.

## Checklist

### Erdos audit checklist

- **Quantifiers and scope: passed.** Every target is "for all $n\ge N$" with
  $N$ existential after the fixed parameters, or "for all $n$" (rows 3a, 10,
  14), matching the pages. There is no almost-all statement and no lim inf or
  lim sup. I checked the boundary cases: $n=0$ (the empty-sum convention, and
  division by zero in row 3), $c$ at $1/6$, $1/2$, $5/6$ and $1$, the
  truncating subtractions, and $\gcd(0,Q)=Q$.
- **Circularity: passed.** $D$, $L_c$ and $R_c$ do not refer to $f_c$ or to the
  search, and no target has another target as a hypothesis. Proofs are not
  under review.
- **Model and convention changes: passed.** I examined each convention:
  ℚ against ℝ floors, `Nat.floor` at nonnegative arguments, ℕ subtraction
  and division, `sSup` junk values, `Nat.find` at $n=0$, `Real.sqrt` on
  negatives, the coding and default of tables, `Computable` through
  `Primcodable`, `atTop` and `nhds`. None changes the object at the values
  the targets use.
- **Finite and statistical overreach: not applicable.** The claim cites no
  finite computation or heuristic. `all_targets` is a theorem for every $n$,
  not a finite check.
- **Uniformity: passed.** The dependence of constants is stated and matches:
  $N(c,\varepsilon)$, $C(c)$, $N(k,\varepsilon)$, $N(k)$, $N(c)$. Row 5's
  uniformity over $|c-r|\le\varepsilon/3$ appears in the quantifier order.
- **Extremal conclusions: passed.** These are the maximum $f_c$
  (`Finset.sup`, with $0$ for the empty family), the supremum $H_s$ (a true
  least upper bound, weakest step 1), the least non-divisor, and the unique
  profile (weakest step 2). Each was checked in the page's own terms.
- **Consequences and composition: passed.** Covers sentences 3 and 4 were
  checked separately above.
- **Computation: not applicable** to the subject, which asserts computability
  only as existence statements (rows 4 and 5). No computation of mine is
  relied on.
- **Reproduction: not applicable.** The claim holds no rerun line. The module
  documentation's remarks on Comparator are outside this review.
- **Source and verdict fidelity: passed** for the Claim and Covers paragraphs'
  characterizations of the targets. The Formulation's quotations of Erdős and
  Graham and of the cited note are not checkable within the read set, and they
  are not claim sentences.

### Shared canonical failure modes

- "Almost all" upgraded to "all": none.
- Induction that presupposes termination: none. `search` is structurally
  recursive on the endpoint.
- Probabilistic or averaging heuristics presented as proofs: none.
- Circular use of a statement equivalent to the claim: none (see Circularity).
- Exceptional sets dropped from density arguments: none. The claim has no
  density statement. The exceptional targets $n=0$ and $n<N$ are handled by
  the explicit conventions or excluded by $n\ge N\ge1$.
- Finite verification cited as more than base-case coverage: none.
- Convergence of a relaxed or averaged system standing in for the actual
  objects: none. $L_c$, the profile and the tables are compared with the actual
  $f_c(n)/n$.

### Named patterns

- Model-class transport instead of entailment: not applicable; no axiom
  system or certificate class is classified.
- Uniformity over an infinite family from finitely many instances: none. Every
  target is universally quantified over its family parameter, and the
  dependence of each constant is stated.
- Extremal claims audited in the claim's own units: done, as above. The ratio
  targets were read as ratios, and the counts as counts.
- Consequence sentences are claim surfaces: Covers sentences 3 to 5 were
  attacked separately and hold.
- Carry hypotheses actually used: carried. These are $c>0$, $c<1$, $c\ge1$,
  $n\ge1$, $k\ge1$, the positivity of the codes and $|c-r|\le\varepsilon/3$.
  Each is satisfiable, for example $c=1/2$, $c=2$, $k=1$, codes $(1,0)$, or
  $r=c=1$ with $\varepsilon=1$.
- A composition inherits its unproved premises: not applicable. The targets
  are unconditional, and proofs are outside this review.
- Reproducibility notes are claims: none in the claim. The module
  documentation's notes on Comparator and on `scripts/StatementCheck.lean` are
  outside the claim and the read set.
- Verifier quotations are claims: none in the subject; this is the grader's
  check.
- Verdict words spelled in full: done.
- Certified-bracket functions fail loudly: not applicable; no numeric
  enclosure routine.
- A harness leg with no failing input is decoration: not applicable; no
  harness.
- A gate that reads caches instead of re-running is defective: not applicable;
  this review has no gate.

## Weakest steps

1. **$H_s(n)$ is the supremum, not Mathlib's junk $0$.** `sSup` on ℝ returns
   the least upper bound only for a nonempty set that is bounded above. The set
   contains `bandDensity 1 s`, so it is nonempty. Since $\min(s,j/k)\le j/k$,
   every band term is at most $\max(0,j/k-j/(k+1))=j/(k(k+1))$, and so
   $\text{bandDensity}(k,s)\le\sum_{j=1}^{k}j/(k(k+1))=1/2$. Every ramp term
   is at most $s$, so $\text{rampDensity}(p,s)\le s$. And
   $s/p^e\le s/4$. So the set is bounded by $\max(1/2,s)$ for every $s>0$, and
   in particular for $s=c\le1/2$ and $s=1-c\in(0,1/2)$. Hence $L_c(n)$, and
   with it the test in $R_c(n)$, are the page's. The test in $R_c(n)$ is the
   page's in form too. At $k=\lfloor1/c\rfloor$ with $c<1/2$, the $j=1$ band
   term is $c-1/(k+1)$, and the terms for $j\ge2$ vanish because
   $c<1/k\le2/(k+1)$. So "$L_c(n)=c-1/(k+1)$" says that this band attains the
   supremum.
2. **Uniqueness in `limiting_profile` is genuine.** Let $h_1,h_2$ both satisfy
   (a) and (b), and put $d=h_1-h_2$. Then $d(n)\to0$, by (b). Given
   $\varepsilon>0$, take $(Q_i,T_i)$ for $h_i$ at $\varepsilon/2$ and
   $Q=\mathrm{lcm}(Q_1,Q_2)$. Since $\gcd(n,Q_i)=\gcd(\gcd(n,Q),Q_i)$, the
   function $g(n)=T_1(\gcd(n,Q_1))-T_2(\gcd(n,Q_2))$ depends only on
   $\gcd(n,Q)$, so it is $Q$-periodic on all of ℕ, $n=0$ included. Also
   $|d-g|\le\varepsilon$ everywhere. For any $n$,
   $|g(n)|=|g(n+mQ)|\le\varepsilon+|d(n+mQ)|\to\varepsilon$, so
   $|d(n)|\le2\varepsilon$. Hence $d=0$ everywhere. So "exactly one $h$" fixes
   $h$ at every $n$, including $n=0$, as the page's "for all $n\ge0$"
   suggests.
3. **$D$ is the page's $D$.** The selection rule (row 11), the
   reflected-parameter identity, and the absence of any reference to $f_c$ or
   to the search (strongest attack) were each checked from the definitions.
   The page defines the table formulas by reference to the held file, so
   whether they are "the right formulas" is the content of `eventual_exact`,
   not a question of fidelity.

## Strongest attack

The attack was to show that the "arithmetic formula" does not say what the
claim says. I tried four routes: (a) it calls the extremal function or the
finite search it is said to avoid; (b) it selects a different column from the
page at a boundary; (c) it is made trivial by a Lean default; or (d) through
the same defaults, $L_c$ or $R_c$ is not the page's.

(a) I searched `Challenge.lean` for every name that could carry the maximum or
the search: `maximumSize`, `maximumSizeReal`, `strictMaximumSize`,
`finiteMaximum`, `search`, `Exact.`, `sSup`, `leadingCoefficient`,
`constructionCoefficient` and `choose`. Within the integer counts (the
`Reciprocal` and `Counts` namespaces), the only hit is `squareRootCorrection`,
which uses `leadingCoefficient` and is not reached by `directValue`. `Exact` is
declared after `Counts`, so `Counts` cannot use it. The only bounded searches
that $D$ performs are `Nat.find` for the least non-divisor of $n$ and a maximum
over a finite set of explicit row formulas indexed by small integers. Neither
enumerates subsets of $\{1,\dots,\lfloor cn\rfloor\}$ or evaluates $f_c$.

(b) I traced `directValue` through `sixthValue` at $c=1/6,1/2,5/6,1$ and in each
open interval between them (row 11). It agrees with the page's rule in every
case.

(c) `Finset.sup`'s default $0$ occurs only at $n=0$, where the page sets
$f_c(0)=0$. `Nat.floor` truncates only at negative arguments, which never
arise. The ℕ subtractions in the reflected parameters never truncate for
$n\ge1$.

(d) The `sSup` default never fires (weakest step 1), and `Real.sqrt` is never
given a negative argument.

The attack failed: $D$ is a function of $c$ and $n$ through cutoffs, floors,
arithmetic and divisibility alone, exactly as the page says. I also tried to
show that uniqueness in row 3 is vacuous or underdetermined at small $n$. That
failed too (weakest step 2), as did the attempt to make row 5 differ from item 5
through the list length (row 5) or through quantifier order.

## Premises

**Consumed corpus claims: none.** The Claim and Covers paragraphs name no native
claim (no L-number), and I found no consumed ledger row. There is no dependency
standing to check, and there is no batch order.

**Explicit assumption (not under review).** The supplied Lean file is the file
of the external repository `plasma-ai/erdos-361` at commit
`8b694c97b1548c8f855ced9965060e7a826b15f6`. A separate mechanical record
compares them. That record, not this review, also covers whether `Solution.lean`
proves the types written in `Challenge.lean`, with every definition the same.

**Lean declarations of the external tree** (`Challenge.lean`, statement and
definition text read in full; proofs neither read for soundness nor audited):
the 14 targets; `Avoids`, `maximumSize`, `maximumSizeReal`,
`strictMaximumSize`, `exists_nondivisor`, `leastNondivisor`,
`reciprocalCoefficient`, `bandDensity`, `rampDensity`,
`constructionDensities`, `constructionCoefficient`, `leadingCoefficient`,
`LeadingTerm`, `NonnegRatCode`, `NonnegRatCode.decode`, `ComputedTableInput`,
`ComputedTableOutput`, `computedTableAt`, `Reciprocal.davisValue`,
`Reciprocal.intervalFloor`, `Reciprocal.intervalSlope`,
`Counts.directValue`, `Counts.sixthValue`, `Counts.outerDirectCounts`,
`Counts.sixthCounts`, `Counts.intervalRoot`, `Counts.squareRootCorrection`,
`Exact.extend`, `Exact.search` and `Exact.finiteMaximum`. I read the remaining
`Reciprocal` and `Counts` definitions for what they reference, not for their
formulas.

**Mathlib** (package folder of the tree; reading depth: definition or statement
read):

- `Mathlib/Data/Finset/Lattice/Fold.lean`: `Finset.sup`, `Finset.sup_empty`,
  `Finset.sup_le_iff`, `Finset.le_sup`.
- `Mathlib/Algebra/Order/Floor/Defs.lean`: `FloorSemiring`, `Nat.floor`,
  `Nat.le_floor_iff`.
- `Mathlib/Algebra/Order/Floor/Semiring.lean`: `Nat.floor_of_nonpos`,
  `Nat.floor_lt`, `Nat.floor_le`, `Nat.lt_floor_add_one`,
  `Nat.floor_natCast`.
- `Mathlib/Algebra/Order/Archimedean/Real/Basic.lean`: the `SupSet ℝ`
  instance, `Real.sSup_def`, `Real.sSup_empty`.
- `Mathlib/Data/Nat/Find.lean`: `Nat.find`, `Nat.find_spec`,
  `Nat.find_min'`, `Nat.find_eq_iff`.
- `Mathlib/Analysis/Real/Sqrt.lean`: `Real.sqrt`, `Real.sqrt_eq_zero_of_nonpos`,
  `Real.sq_sqrt`.
- `Mathlib/Algebra/GCDMonoid/Finset.lean`: `Finset.lcm`.
- `Mathlib/Data/Nat/Prime/Defs.lean`: `Nat.Prime`.
- `Mathlib/Computability/Partrec.lean`: `Partrec`, `Computable`.
- `Mathlib/Computability/Primrec/Basic.lean`: `Primcodable.prod`.
- `Mathlib/Computability/Primrec/List.lean`: `Primcodable.list`.
- `Mathlib/Basic/ExistsUnique.lean`: `ExistsUnique`.
- `Mathlib/Order/Filter/Defs.lean`: `Filter.Tendsto`.
- `Mathlib/Order/Filter/AtTopBot/Defs.lean`: `Filter.atTop`.
- `Mathlib/Data/Nat/Init.lean`: `Nat.AtLeastTwo` (a `Prop` class).

**Lean core** (toolchain `v4.36.0` source; definition read):
`Init/Data/Nat/Sqrt/Basic.lean` (`Nat.sqrt`), `Init/Data/Option/Basic.lean`
(`Option.getD_none`, `Option.getD_some`), `Init/Data/List/BasicAux.lean`
(`List.getD`, for the lookup-with-default pattern).

**Relied on at their standard meaning, not re-read:** `Nat.gcd` (with
$\gcd(0,Q)=Q$), division and truncated subtraction in ℕ, division by zero in
ℚ and ℝ, `Nat.ceil`, `Finset.Icc` on ℕ, `Finset.powerset`, `Finset.filter`,
`Finset.sum`, `Finset.range`, `Finset.image`, `nhds` on ℝ, and the casts
ℕ → ℚ → ℝ.

## Verdict and grading

**Verdict: refutation-failed.** Each of the 14 targets states its sentence of
the claim faithfully, and the Claim and Covers paragraphs survived every attack
I made. No sentence of the claim needs a replacement.

**Limitations.**

- This is a statement review. I did not assess whether the targets are true,
  whether the proofs are sound, or whether `Solution.lean` proves exactly these
  types. The last point is the mechanical record's, and `Solution.lean` and the
  development's statement module are outside my read set.
- `exact_counts` defines $D$ by reference to the held file. Row 11's fidelity is
  therefore the faithfulness of the selection rule and of the page's
  descriptive sentences. It is not an independent check of the table formulas,
  which the claim makes no separate assertion about.
- No computation was retained, because the environment refused the writes.
  Small cases were checked by hand.
- The Mathlib revision is taken from the operating instructions, since the
  tree's manifest is outside the read set.

**Assignment defect disclosed.** The refutation charge asks me to try to show
that `Solution.lean` proves statements other than those `Challenge.lean`
writes. The read set excludes `Solution.lean` and the development's own
statement module, so I could not make that attack. I leave it to the mechanical
record, which `docs/verification.md` charges to compare the types and every
definition that the statements reach. The grader rules on whether this matters.
