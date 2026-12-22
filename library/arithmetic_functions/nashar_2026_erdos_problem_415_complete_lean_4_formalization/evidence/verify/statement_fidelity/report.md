---
name: arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/evidence/verify/statement_fidelity/report
title: "Problem 415 — statement fidelity"
desc: |
  Review of statement fidelity for Problem 415.
created: 2026-12-22T04:13:18Z
updated: 2026-12-22T04:13:18Z
---

# Problem 415 — statement fidelity

***

## Subject and independence

Independent mathematical reviewer (GPT-6), fresh isolated context, with no
role in preparing the statement, challenge or solution. The subject was
frozen at 2026-12-22 03:51:09 UTC. I examined the unchanged extraction
on 2026-12-22 at 03:55 UTC. I tried to refute the correspondence of the entire
theorem to the result page and its sufficiency for all three questions.

The allowed and read material was the frozen subject extract, verification
guide, challenge, comparator configuration and accompanying license. The
repository locators supplied for those mathematical inputs are

- `wiki/problems/arithmetic_functions/E0415/_index.md`, Statement lines
  24–39 and the supplied conventions from lines 41 and 46–54.
- `wiki/problems/arithmetic_functions/E0415/claims/2026_04_19_chojecki.md`,
  lines 50–58, 62–66 and 68–73, for comparison.
- `library/arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/`,
  specifically `erdos_415_complete.md` lines 17–33 and
  `evidence/assets/comparator/Challenge.lean` and
  `evidence/assets/comparator/comparator.json`. Line numbers below refer
  to `Challenge.lean` unless otherwise indicated.
- `docs/verification.md`, including “A separate Lean formalization”.

The configuration (lines 2–7) selects only `Erdos415.erdos_415_complete`
in module `Erdos415` against `Challenge`, with no separately selected
definitions. The extraction identifies the source as
`midhatn/jsp-000342-erdos415-lean`, `Erdos415.lean` lines 81–105, on
`leanprover/lean4:v4.33.1`. I examined the challenge's definitions and
theorem type (lines 23–118). I received no author reasoning, other review
or verdict and used no outside sources. The independent reasoning is below.

## Restatement

For each natural cutoff $n$, take consecutive blocks starting at $m+1$
with $m\ge0$ and ending at $m+k\le n$ in the totient sequence. Let $F(n)$
be the greatest length for which each permutation of ranks occurs strictly
in some such block, and $D(n)$ the greatest length of a strictly decreasing
block. Both allow length zero.

Write $L_j=\log^{\circ j} x$, $A=L_3/L_6$, $B=L_3/L_6^2$,
$\alpha=\sum_{p\text{ prime}}\log((1-1/p)^{-1})/p$, and $\gamma$ for
Euler's constant. The theorem has no hypotheses. Its conjunction says

- For each of $H=F,D$, as natural $x\to\infty$,
  $(H(x)-A)/B\to\alpha-\gamma$ and $H(x)/A\to1$ (98–107).
  Also $F(x)/L_3\to0$, and no real $c>0$ is its limit (108–110).
- For every natural $r$ and every permutation of $r$ ranks, infinitely
  many nonnegative starts $m$ realize it strictly (111).
- $F(826)=3$. A decreasing length-four block occurs by 826 and an
  increasing one does not (112). The assertion that for every $n\ge1$
  a decreasing block of length $F(n)+1$ is absent is false (113).
- Among starts $1,\ldots,x$ the proportions of adjacent increases,
  decreases and ties tend respectively to $1/2,1/2,0$ (114–116).
  The proportion realizing the natural weak pattern of length two tends
  to zero and has no positive real limit (117–118).

## Weakest steps and clause checks

### Strict ranks, maxima and the first missing length

Lines 23–35 index exactly $m+1,\ldots,m+k$ with `Fin k`. Two different
indices have different permutation ranks. Applying the biconditional in
the direction of the smaller rank forces strictly ordered values, so ties
cannot qualify. Conversely a distinct block gives the permutation assigning
each index its number of smaller entries. Listing positions in increasing
order takes the inverse permutation and leaves the family unchanged. The
existential start follows the universal permutation, so it may vary with
the pattern.

Lines 39–57 take finite suprema in lengths over $0,\ldots,n$. Both sets
contain zero by taking $m=0$ and using empty comparisons. For $n\ge1$
both contain one. No larger length than $n$ can fit, and every finite
nonempty supremum here is attained. The all-pairs inequalities in lines
45–51 give precisely adjacent strict descent or ascent by transitivity.

A largest successful length alone might leave a smaller missing length.
Here any shorter permutation extends to a longer one by appending the
unused higher ranks in order. A realizing block's prefix remains in the
cutoff. Thus the first incomplete length is exactly $F(n)+1$. At 826 it
is four, with descent present and ascent missing, giving the witness for
line 113 even if “first” allows several missing orders. The example
starting at index 823 fits with $m=822$ and endpoint exactly 826.
Line 112 asserts existence, without specifying that start, the four
values or the count of 15 realized permutations from Proposition 1.2.
The result page and question require none of those extra details.

### Logarithms, normalization and sign of the limit

Lines 60–67 start iteration at the identity and sum over primes with real
division. An unsummable `tsum` could give a spurious constant. For $p\ge2$,

$$
0<\frac{\log(1+1/(p-1))}{p}\le\frac1{p(p-1)}
=\frac1{p-1}-\frac1p.
$$

The bound sums over all integers at least two. Exponentiating the finite
partial sums and taking limits gives precisely the product defining
$e^\alpha$ in Theorem 1.1. Each fixed iterated logarithm eventually is
positive and diverges, by induction using $\log t\to\infty$. Totalized
logarithm and division at small inputs therefore cannot affect these
limits. All subtractions and ratios in lines 98–110 are real.

For either $H$, subtract $\alpha-\gamma$ from the normalized remainder
to get an error $\epsilon_H(x)\to0$. Multiplication by $B$ gives
$H=A+(\alpha-\gamma+\epsilon_H)B$ eventually, reversibly. The two errors
may differ. Since $B/A=1/L_6$, the leading ratios tend to one, and
$F/L_3=(F/A)/L_6\to0$. Uniqueness excludes every positive $c$. If zero
were allowed, the question's displayed formula would hold with $c=0$.
The supplied positive-constant convention is essential.

Line 111 quantifies over all fixed permutations, with no common starting
point or uniform rate. Infinite subsets of the naturals are unbounded.
The extra empty pattern occurs at every start, as does the singleton.

### Strongest attack — a zero limit need not lose a comparison

Excluding a positive density for one pattern alone would not show that a
competitor has larger density. I checked whether lines 114–116 actually
count rivals to the pattern in lines 117–118 over the same starting positions.

Lines 82–93 use the full matrix of comparisons. Since $\phi(1)=\phi(2)=1$,
the natural matrix is all equality. A valid rival assigns less-than to
$(0,1)$, greater-than to $(1,0)$ and equality on the diagonal. Reversing
the two off-diagonal entries gives the other rival. For every $x$ the
map $m\mapsto m+1$ bijects the starts in `countWeak` with $1,\ldots,x$.
Under it these three counts are exactly `N_eq`, `N_lt`, `N_gt`
(70–79), respectively. Arbitrary inconsistent matrices in the function
type do not affect these valid patterns. Requiring the pair to end by
$x$ drops at most the last start, changing proportions by at most $1/x$
with denominator $x$. Using $x-1$ eligible starts also gives the same
limits. The fractions $1/2$ in the limits are real.

Thus the two rivals each have density $1/2>0$, strictly beating the
natural pattern. This disproves universal maximality even with ties for
first allowed. The comparison follows from the conjuncts without a
separate predicate for “most likely”. No claim about all larger lengths
or about breaking ties into strict rankings is required.

## Checklist

- **Quantifiers and scope.** Matched. Every pattern and every fixed
  length are explicit. The 826 witness refutes “always”. No almost-all
  assertion is upgraded.
- **Circularity.** No antecedent assumes an answer. Inductive termination
  is not a proof issue here. Log iteration reduces the index by one.
- **Model and convention changes.** Matched by the rank and matrix
  correspondences above. The limits use the actual extrema and counts.
  There is no axiom-system extension or relaxed model.
- **Finite and statistical overreach.** None. The finite witness serves
  only the counterexample. No heuristic averaging or sampling is used,
  and ties are counted explicitly.
- **Uniformity.** Matched. No uniformity over growing ranks, exchange of
  limits, or common error term is inferred.
- **Extremal conclusions.** Matched. The maxima are attained lengths,
  and the density comparison is strict in the requested units.
- **Consequences and composition.** Matched by the three derivations.
  All interfaces used for the answers are present. No assumption of
  density existence for arbitrary lengths is needed.
- **Computation.** Inapplicable. This semantic review uses no numerical
  enclosure, harness, or finite enumeration.
- **Reproduction.** Inapplicable. No rerun, cached result, build or gate
  is used as evidence.
- **Source and verdict fidelity.** The result extract matches the type.
  The additional particulars of Proposition 1.2 are outside that type.
  No earlier verifier ruling was supplied or relied upon.

## Premises, verdict and limits

The statement fidelity verdict is **refutation-failed**. The theorem covers
**all of Problem 415** under the supplied conventions. It gives negative answers to
all three questions and includes the result page's stronger asymptotics,
recurrence and density conclusions.

No local claim or literature theorem is used as a proved premise. The
quoted results are comparison statements only. I assume the usual meanings
of the imported Lean and Mathlib primitives. I did not inspect imported
implementations, the external solution, or any proof. Line 119 is a
placeholder. Agreement of the actual solution's type and definitions with
this challenge, elaboration, axioms and kernel replay remain outside this
review. This is neither a proof verdict nor a grade or tier assignment.
