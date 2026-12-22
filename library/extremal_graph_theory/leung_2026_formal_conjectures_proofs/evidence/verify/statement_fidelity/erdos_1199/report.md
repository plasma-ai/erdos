---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_1199/report
title: "Problem 1199 — statement fidelity"
desc: |
  Review for Problem 1199. The review covers two colors and includes sums of
  an element with itself.
created: 2026-12-22T00:48:30Z
updated: 2026-12-22T00:48:30Z
---

# Problem 1199 — statement fidelity

***

## Subject and independence

I reviewed the full type of `Erdos1199.erdos_1199` in `Challenge.lean`,
registry `PALOMAR-2026-12-09-000064-v1`. I compared it with the problem
Statement and Formulation, the partition Claim and the library Statement
in `subject.md`. The texts were frozen on 2026-12-22 at 00:32 UTC and
examined on 2026-12-22 UTC. The question is whether the theorem covers
every two-coloring with all sums, including repetitions.

I was the independent statement reviewer (GPT-6) in a fresh, isolated
assignment. I had no part in constructing or using the results. I read
only the supplied `subject.md`, `Challenge.lean` and `verification.md` for
this problem and the same three files for the other assigned problem,
706. I used the frozen texts unchanged. I saw no private rationale,
other review or excluded communication and did no outside search. I
interpreted the binders and notation independently of the comments.
All reasoning is below. No solution proof, build or replay was examined.

## Restatement

For each function $c:\mathbb N_0\to\{0,1\}$ on the nonnegative integers,
there is a set $A\subseteq\mathbb N_0$ which is infinite and satisfies

$$
c(x+y)=c(u+v)\qquad\text{for all }x,y,u,v\in A.
$$

Every entry can repeat. The set and the common color can depend on $c$.
There is no condition on the colors of the individual summands.

## Weakest steps

1. **Sumset and scope.** With `open Pointwise`, addition on `Set ℕ` is
   the image of all ordered pairs under natural addition. In particular,

   $$
   n\in A+A\quad\Longleftrightarrow\quad
   \exists x\in A,\ \exists y\in A,\ x+y=n.
   $$

   The two occurrences of $A$ impose independent membership tests.
   Taking $y=x$ gives $2x$. Taking $x\ne y$ gives every mixed sum. The
   two bounded universal quantifiers in the type each range over this
   entire image. Substituting any two pairs gives the displayed equality
   in the restatement. Conversely, choose representations for any two
   sums and apply that equality. Multiple representations introduce no
   choice of color since the argument of $c$ is the sum itself.

2. **Equality versus a single cell.** The conjunct `A.Infinite` excludes
   the empty set. Fix $a\in A$. Every $n\in A+A$ has the same color as
   $2a$, so the one index $i=c(2a)$ works simultaneously for all sums.
   Conversely, containment in the fiber of one index gives pairwise
   equality. The fibers of the two elements of `Fin 2` are disjoint and
   exhaustive. Label them $C_1,C_2$ in that order. From any such
   partition, assign to each integer the label of its unique cell and
   reverse the argument. Taking one cell to be any prescribed subset
   and the other its complement also gives the subset formulation.
   If partitions require both cells nonempty, the only omitted maps are
   constant. For each constant map the full domain works as $A$.

3. **Zero and infinitude.** For a coloring of the positive integers,
   extend it arbitrarily at zero and take a witness to the Lean type.
   Removing zero from that witness leaves an infinite set. Every sum
   of the remaining members is positive and was already a tested sum.
   In the reverse direction restrict any coloring of $\mathbb N_0$ to
   the positive integers. Its positive witness works unchanged on the
   larger domain. This avoids shifting sums by a translation. An infinite
   set can be enumerated increasingly by successively taking the least
   unused element. A sequence of distinct entries has infinite range.
   Testing every pair of indices, equal indices included, is therefore
   equivalent to the set formulation for such sequences.

## Strongest attack

I tested whether the notation could silently drop equal summands, which
would allow a much weaker conclusion. Let $A=\{3^k:k\ge0\}$ with integer
$k$, and give color $1$ exactly to the numbers $2\cdot3^k$ for $k\ge0$.
For distinct summands the ternary expansion of the sum has two digits
$1$ and all other digits zero. Every such sum has color $0$. Every
double has color $1$. Thus this infinite set would satisfy a test of
mixed sums alone. In the actual type $2=1+1$ and $4=1+3$ both belong
to $A+A$, so the required equality fails for this $A$. This separates
the tests without claiming a counterexample to existence of another
witness. The diagonal cannot escape either universal quantifier.

## Checklist

- **Quantifiers and scope — match.** The color map is arbitrary and
  precedes the one infinite witness. All sums are covered with no
  exceptions, density qualifiers or cutoffs. Empty and finite sets
  fail `A.Infinite`. No surjectivity condition is imposed.
- **Circularity — absent in the translation.** Each direction uses its
  input witness directly. There is no induction assuming a witness
  exists or that a search terminates.
- **Model and convention changes — accounted for.** The pointwise
  sumset, both conventions for the naturals and the partition and
  distinct-sequence readings agree by the derivations above. Allowing
  a constant sequence would trivialize that reading and would not
  provide an infinite set.
- **Finite and statistical overreach — absent.** There is no inference
  from samples, finite color tests or averages. The ternary example
  distinguishes predicates on a witness.
- **Uniformity — match.** The color is fixed over all sums of the
  chosen set. No common set or common color across different colorings
  is required. No limits, parameter bounds or sums are interchanged.
- **Extremal conclusions — no extremum asserted.** The type concerns
  two colors only. A largest admissible number of colors would require
  an additional failure result above two. No such result is encoded.
- **Consequences and composition — match for the full two-color
  question.** For weights $m=\ell=1$, doubles and the sums with $x<y$
  exhaust $A+A$ by symmetry. The type gives this case only. Neither
  general weights nor a claim about $A+A+A$ follows by that
  specialization. The statement also imposes no monochromaticity
  requirement on $A$ itself. Color only $1$ blue and all other numbers
  red. The positive integers include both colors, yet all their sums
  are red.
- **Computation — inapplicable.** No numerical estimates, enclosures,
  capped iterations, harness checks or exit statuses enter the review.
- **Reproduction — inapplicable.** No computational result, cached
  output or rerun command is used. The exact example is given above.
- **Source and verdict fidelity — match within the stated scope.**
  The problem, partition Claim and library Statement agree at the
  level of the supplied extracts. No historical quotation, previous
  ruling or proof certification is used to extend that conclusion.

## Premises

No local claim, pending dependency or external theorem is needed for
the equivalences. There is no order of acceptance between the two
reviews. I used the usual meanings of `ℕ`, `Fin 2`, `Set.Infinite` and
Mathlib pointwise addition on sets. The imported implementations and
toolchain were outside the read set. I compared the partition theorem
as quoted in `subject.md` only. The original papers, including results
on distinct sums, admissible partitions, more colors, weights and
triple sums, were unread and are not premises.

## Verdict and grading

**refutation-failed** for statement fidelity. The type matches the
library Statement, is equivalent to the two-cell partition Claim and
suffices for a full affirmative answer to Problem 1199, including the
doubles. This verdict concerns the statement alone. Proof validity
and grading are outside this review.
