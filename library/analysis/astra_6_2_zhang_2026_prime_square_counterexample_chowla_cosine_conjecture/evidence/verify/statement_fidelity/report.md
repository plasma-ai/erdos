---
name: analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture/evidence/verify/statement_fidelity/report
title: "Problem 510 · Statement fidelity of the cosine counterexamples"
desc: |
  Review for Problem 510. Both qualitative disproofs follow. The targets do
  not certify all the numerical estimates in the paper.
created: 2026-12-22T02:33:45Z
updated: 2026-12-22T02:33:45Z
---

# Problem 510 · Statement fidelity of the cosine counterexamples

***

## Subject and independence

I examined the extract frozen on 2026-12-22 at 02:23 UTC, read on
2026-12-22 at 02:24 UTC. The source locator is registry
PALOMAR-2026-11-26-000032-v1, archive member `Challenge.lean`
(lines 27–51). I tried to refute the fidelity and sufficiency of both
targets against the two Statements, Claim, `erdos_510` and `theorem_1`
of the supplied Problem 510 extract. I take “absolute” to require one
positive constant independent of the size and the set. The real angle
can depend on the set.

I was the independent mathematical reviewer (GPT-6), in a fresh context
with no part in authorship, collaboration or prior use of this work.
The allowed and actual file set was `verification.md`, `subject.md` and
`Challenge.lean` for each of Problems 132, 509 and 510. Only the Problem
510 material enters this comparison. I used the frozen extracts unchanged.
I saw no private argument, prior judgment or other excluded communication
and made no outside search. I did not inspect solutions, imports, build
inputs, replay evidence or the underlying manuscript. The reasoning
below is mathematical and uses no computation.

## Restatement

Write $S_A(\theta)=\sum_{a\in A}\cos(a\theta)$ and
$F_A(t)=S_A(2\pi t)$.

- `Erdos510.erdos_510` (lines 37–40) denies that there exist a real
  $c>0$ and a natural threshold $M$ such that, for **every** natural
  $N\ge M$ and every $N$-element set of positive integers $A$, **some**
  real $\theta$ satisfies $S_A(\theta)<-c\sqrt N$. This matches
  `erdos_510` in the extract.
- `cosine_counterexample` (lines 47–50) says that for every real
  $\varepsilon>0$ and every natural $M$ there is a finite set $A$ of
  positive integers with $|A|\ge M$ such that **every** real $t$
  satisfies $F_A(t)>-\varepsilon\sqrt{|A|}$. This matches the Claim.
- The extract's `theorem_1` (manuscript p. 1, Theorem 1 and (1)) is
  more specific. For all sufficiently large $T$ and arbitrarily large
  prime squares $P=p^2$, there must be a set of integers
  $A\subset[1,\lceil PT^2\rceil]$ with
  $c_1 P/T\le |A|\le c_2 P/T$ and
  $\min_{t\in\mathbb R/\mathbb Z} F_A(t)\ge
  -C(\log T)/\sqrt T\,\sqrt{|A|}$, with positive absolute constants
  $c_1,c_2,C$. Neither declaration contains these parameter constraints.

## Weakest steps

1. **Negation and the size quantifier.** The equality with the finite
   cardinality fixes $N$ as natural. Eventuality at the top of that
   order means “from some threshold onward”. Negating through the
   universals, the membership and size hypotheses, and the existential
   angle gives exactly
   $$
   \forall c>0\ \forall M\in\mathbb N\ \exists N\ge M\
   \exists A\subset\mathbb N_{>0},\quad
   |A|=N\ \land\ \forall\theta\in\mathbb R,\quad
   S_A(\theta)\ge-c\sqrt N .
   $$
   Here $A$ is finite. In particular, the negation keeps the lower
   bound **nonstrict**. It produces unbounded counterexample sizes,
   with no requirement that every sufficiently large size work.

2. **Strictness and coding.** For given $\varepsilon>0$ and $M$, apply
   this expansion with $c=\varepsilon/2$ and threshold $\max(M,1)$.
   Since $\sqrt N>0$, the bound $-(\varepsilon/2)\sqrt N$ is strictly
   greater than $-\varepsilon\sqrt N$. A finite set of naturals omitting
   zero lifts uniquely to positive naturals by attaching the positivity
   proof to each member. Forgetting that proof is injective and recovers
   the original set. Thus the two encodings preserve cardinalities and
   the values cast into the real cosine. The real product $a\theta$
   becomes $2\pi a t$ at $\theta=2\pi t$. Conversely any real angle is
   obtained at $t=\theta/(2\pi)$. Applying `cosine_counterexample` with
   $\varepsilon=c$ and the proposed eventual threshold now contradicts
   the proposed strict upper bound at the chosen set. These two
   conversions establish equivalence despite the pointwise difference
   at equality. At $M=0$ the empty set cannot satisfy the strict target,
   and raising the threshold to one in the first conversion is essential
   for that case.

3. **Direction of quantitative implication.** Integer frequencies give
   period one. Continuity on $[0,1]$ gives a minimum, so the circle
   minimum and an all-real pointwise bound use the same values. Taking
   the manuscript statement as a hypothesis, choose $T$ large enough
   that $C\log T/\sqrt T<\varepsilon$. This ratio tends to zero since
   writing $x=\log T$ gives $Cx/e^{x/2}\le 8C/x$ for $x>0$.
   Then choose an allowed $P$ so large that $c_1P/T\ge\max(M,1)$.
   The resulting set satisfies the strict qualitative target. This
   uses the manuscript's lower cardinality estimate and the freedom to
   increase $P$ after $T$. The reverse passage has no such data in
   either registered target.

## Strongest attack

The comment “Theorem 1” over `cosine_counterexample` invites a test of
whether a qualitative witness automatically yields the manuscript's
parameter bounds. Fix $T$ and a proposed absolute lower constant $c_1>0$.
Any witness of size $m$ meeting that lower estimate must have
$P\le mT/c_1$, hence maximum element at most $\lceil mT^3/c_1\rceil$.
But replacing a nonempty qualitative witness $A$ by
$LA=\{La:a\in A\}$, for any positive integer $L$, preserves its size
and all-real bound since $F_{LA}(t)=F_A(Lt)$. Choose
$L>\lceil mT^3/c_1\rceil$. The new witness misses the required support
bound for **every** eligible $P$, even before the prime-square test.

Thus the registered witness conditions leave out substantive content.
This refutes an identification of the two formulations. It does not
disprove the existence of special sets satisfying the manuscript theorem.
The supplied Claim asks only for the qualitative conclusion.

## Checklist

- **Quantifiers and scope.** The eventual universal is inside the
  negation. Its failure gives arbitrarily large sizes, with no density,
  almost-all or every-size conclusion. One witness works for all angles.
  Even if the questions exclude empty sets or allow finite exceptions,
  the counterexamples with arbitrarily large sizes apply.
- **Circularity and termination.** The two implications follow separately
  by logic, rescaling and the half-constant argument. Neither depends on
  assuming the other direction or on induction.
- **Model and convention changes.** The positive-integer encodings and
  angle parametrizations agree. Every positive-integer witness embeds
  injectively in $\mathbb Z$ with its sum and size unchanged. A single
  subclass therefore suffices to disprove the universal integer version.
  There is no averaging or relaxation.
- **Finite and statistical overreach.** No sample, probability or finite
  trial supports the unbounded-size conclusion.
- **Uniformity.** A candidate $c$ must work for every permitted set.
  The witness may depend on $\varepsilon$ and $M$, never on the angle.
  No absolute constants for the quantitative estimates can be read off
  from these declarations.
- **Extremal conclusions.** The minimum exists on one period. The
  conversion uses the scale $\sqrt{|A|}$ and checks its positivity.
  Neither target states a rate in $T$ or a support extremum.
- **Consequences and composition.** Both targets suffice for a negative
  answer to both problem versions. The manuscript estimate implies
  the Claim, but the extra quantitative clauses are absent from the
  challenge. No proof of those clauses follows here.
- **Computation.** Inapplicable. No numeric bracket, capped procedure,
  harness or failure exit is involved.
- **Reproduction.** Inapplicable. No executable check or cached evidence
  enters the comparison.
- **Source and verdict fidelity.** The comparison uses the supplied
  extracts only. The heading in the challenge does not supply the
  missing quantitative clauses. The identity with any other source
  file and prior verifier judgments were outside scope.

## Premises and limits

I use the usual reading of the implicit real angle in the real cosine
expression, natural cardinality, real square root and eventuality at
infinity. This is a source-level statement comparison, without a
separate check of elaborated terms or proof bodies. The manuscript
excerpt is a comparison text and a hypothesis only for the one-way
derivation above. Neither its truth nor a local claim, dependency
standing or batch acceptance order is needed for the qualitative
comparison.

## Verdict

**refutation-failed** for `Erdos510.erdos_510` against its result and for
`cosine_counterexample` against the Claim. They give full negative
answers to the positive-integer and integer questions. The identification
of `cosine_counterexample` with the full quantitative `theorem_1` is
**refuted-as-stated**. Only the qualitative consequence is covered.
The truth of the manuscript's stronger assertion is outside this verdict.
