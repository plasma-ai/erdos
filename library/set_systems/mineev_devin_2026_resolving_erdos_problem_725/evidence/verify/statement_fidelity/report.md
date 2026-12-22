---
name: set_systems/mineev_devin_2026_resolving_erdos_problem_725/evidence/verify/statement_fidelity/report
title: "Problem 725 — Statement fidelity of the Latin rectangle asymptotics"
desc: |
  Review for Problem 725. The comparison covers the asymptotic estimates. The
  report derives the exact completion identity separately.
created: 2026-12-22T02:33:45Z
updated: 2026-12-22T02:33:45Z
---

# Problem 725 — Statement fidelity of the Latin rectangle asymptotics

***

## Subject and independence

Independent mathematical statement reviewer (GPT-6). The subject was frozen
2026-12-22 at 02:23 UTC and examined on 2026-12-22 beginning at 02:24 UTC.
I tried to refute the match of the two targets in registry
`PALOMAR-2026-12-06-000074-v1`, archive member `Challenge.lean`, to the
supplied Statement, Claim, definition of $\Phi$, `theorem_1_1` and
`corollary_1_2`. The convention is labeled rows, columns and symbols.

I had a fresh review context, with no role in authorship, collaboration or
prior use of the results. The allowed and actual reading was `verification.md`,
`subject.md` and `Challenge.lean` for each of Problems 725, 935 and 936. Only
the Problem 725 text supplies mathematical inputs here. I used the supplied
frozen text unchanged. No prior judgments, author discussions, proof files,
outside searches or other substantive communications entered the review.

## Restatement

For $n\ge1$ and $0\le j\le n$, put
$$
\Phi(j,n) =
\frac{(n!)^j (n!/(n-j)!)^{2n} ((n-j)n)!}{(n^2)!}
\exp\left(-\frac j2+\frac j{3n}\right).
$$
Write $L(k,n)$ for the number of ordered $k$ by $n$ arrays on $n$ symbols
with no repeats in a row or column. Both limits below run through the natural
numbers toward infinity.

- `Erdos725Target.erdos_725` (`Challenge.lean`, lines 64–65) says that for
  every function $k:\mathbb N\to\mathbb N$ with $k(n)\le n$ for every $n$,
  the ratio of $L(k(n),n)$ to $\Phi(\min(k(n),n-1),n)$ tends to one.
- `Erdos725Target.latinSquares` (lines 69–72) says that the ratio of
  $L(n,n)$ to $S_n=e^{5/6-n/2}(n!)^{3n}/(n^2)!$ tends to one.

The first result page also states uniform convergence over $0\le k<n$.
The second includes the exact identity $L(n,n)=L(n-1,n)$ for $n\ge1$.
Neither declaration states that identity as a separate conclusion.

## Weakest steps

1. **Which arrays are counted.** In `Erdos725.IsLatinRectangle` and
   `Erdos725.L` (lines 35–41), a row is an injection of `Fin n` into itself,
   hence a permutation. Fixing a column gives an injection from `Fin k` into
   `Fin n`. Reindexing the labels by adding one gives the usual alphabet.
   The subtype is finite and each qualifying function contributes once to
   `Nat.card`. There is no quotient by permutations and no fixed first row.
   The empty array contributes one at $k=0$, consistent with $\Phi(0,n)=1$.
   For $k>n\ge1$ a column injection is impossible. This range is excluded.

2. **Relative error and the endpoint.** In `closedForm` (lines 49–54)
   the factorial arguments are $n,n-j,(n-j)n,n^2$ with $j\le n$.
   Subtraction is exact, factorial ratios and the exponent of the exponential
   use real division, and the powers are $j$ and $2n$. All comparison
   functions are positive for $n\ge1$. Consequently the little-oh relation
   on the difference expressed by `~[atTop]` is equivalent to relative error
   tending to zero. Under the bound on $k$, `answer` (lines 59–60) uses
   $j=k$ for $k<n$ and $j=n-1$ for $k=n$. At $n=0$ only $k=0$ is allowed.
   Natural subtraction and total division there have no bearing on these
   limits. Any choice given only on a tail extends by zero elsewhere.

3. **Exact completion and square normalization.** In an $(n-1)$ by $n$
   rectangle each column lacks one symbol. Each symbol occurs in all
   $n-1$ rows and in distinct columns, so it is missing from exactly one
   column. The missing entries form a permutation. Appending it and deleting
   the last row are mutually inverse, including at $n=1$. This proves the
   page's exact identity directly from the counting convention. At $j=n-1$
   the factorial factors in the numerator contribute powers $n-1,2n,1$ of
   $n!$. The exponent is $5/6-n/2-1/(3n)$, so
   $\Phi(n-1,n)=S_n e^{-1/(3n)}$.
   The extra factor tends to one. Lines 70–72 encode $S_n$ with real
   $5/6$ and power $3n$. Using $\Phi(n,n)$ instead would introduce a
   persistent error, since $\Phi(n,n)/S_n=e^{-1/2}$. The factor $e^{1/2}$
   mentioned in the comment is asymptotic when comparing the two branches.

## Strongest attack

Could convergence for each allowed function hide a moving bad row count?
For every $n\ge1$ take the least maximizer of
$|L(j,n)/\Phi(j,n)-1|$ over $0\le j<n$. This finite nonempty set always
has a maximizer. Extend the choice by zero at $n=0$. Applied to that
single function, `erdos_725` forces the exact supremum in `theorem_1_1`
to tend to zero. This rules out even a sparse sequence of bad sizes.
Conversely, the supremum bounds every admissible error for $k<n$ and,
by completion, the error at $k=n$ as well. The same bound works if a
sequence switches between these regimes infinitely often.

The square asymptotic alone could hold with unequal counts differing by
a vanishing relative amount. The completion bijection, independently of
any asymptotic, is essential to the equality in `corollary_1_2`.

## Checklist

- **Quantifiers and scope — sound.** All functions satisfying the pointwise
  bound qualify. No density exceptions or almost-all restriction enter.
- **Circularity — none in the comparison.** The maximum and the completion
  map exist independently of either asymptotic. No induction is used.
- **Model and convention changes — sound.** The actual labeled arrays and
  their counts occur on the left. No relaxed or averaged model intervenes.
- **Finite and statistical overreach — absent.** The finite maximization is
  repeated for arbitrary $n$. No sample or heuristic underwrites the limit.
- **Uniformity — sound.** The maximizer argument gives a single threshold
  for each error tolerance over all allowed row counts.
- **Extremal conclusions — sound.** The supremum is attained for each
  positive $n$ in the specified relative-error units.
- **Consequences and composition — sound with a scope distinction.**
  `erdos_725` covers the full problem. `latinSquares` covers the square
  asymptotic alone. The adjoining exact equality has the separate derivation
  above and is absent from both target types.
- **Computation — inapplicable.** This comparison uses no numerical
  enclosures, executable tests or failure thresholds.
- **Reproduction — inapplicable.** No computational or cached results,
  rerun claims or proof checks support this review.
- **Source and verdict fidelity — confined to the supplied text.** Both
  declarations were compared to their respective result sections. No
  previous verification ruling or source attribution is relied upon.

## Premises and limits

The comparison uses standard meanings of finite function types, cardinality,
real arithmetic, factorials and asymptotic equivalence at infinity. It
consumes no local claim, external theorem or other review as an established
premise. No dependency standing or acceptance order is required. I checked
the supplied statements only. The original paper, `Solution.lean`, imported
sources, build configuration, proof terms and replay results were outside the
read set. Correspondence of a proof with these types remains a separate check.

## Verdict

**refutation-failed** for the statement fidelity of both targets. Together
they give the full claimed asymptotic scope of Problem 725. The exact
completion identity is mathematically justified here but should not be
attributed to the type of `latinSquares` or `erdos_725`.
