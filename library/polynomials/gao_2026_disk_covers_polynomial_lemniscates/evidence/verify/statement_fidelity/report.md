---
name: polynomials/gao_2026_disk_covers_polynomial_lemniscates/evidence/verify/statement_fidelity/report
title: "Problem 509 · Statement fidelity of the disk-cover targets"
desc: |
  Review for Problem 509. The targets cover closed disks. The report separates
  the literal reading with circumferences.
created: 2026-12-22T02:33:45Z
updated: 2026-12-22T02:33:45Z
---

# Problem 509 · Statement fidelity of the disk-cover targets

***

## Subject and independence

I examined the extract frozen on 2026-12-22 at 02:23 UTC, read on
2026-12-22 at 02:24 UTC. The source locator is registry
PALOMAR-2026-12-19-000181-v1, archive member `Challenge.lean`
(lines 27–63). The comparison texts are the Statement, Claim,
`erdos_509_finite` and `erdos_509_sharp` in the supplied Problem 509
extract. I tried to refute all three targets as formulations of the
closed-disk claims and tested the effect of reading “circles” literally.

I was the independent mathematical reviewer (GPT-6), in a fresh context
with no part in authorship, collaboration or prior use of this work.
The allowed and actual file set was `verification.md`, `subject.md` and
`Challenge.lean` for each of Problems 132, 509 and 510. Only the Problem
509 material enters this comparison. I used the frozen extracts unchanged.
I saw no private argument, prior judgment or other excluded communication
and made no outside search. I did not inspect solutions, imports, build
inputs or replay evidence. All derivations below are mathematical.

## Restatement

Let $f$ range over complex monic polynomials of degree $n\ge1$, and write
$S_f=\{z\in\mathbb C:|f(z)|\le1\}$. A cover of cost at most $b$ consists
of an index set $I$, complex centers $c_i$ and positive real radii $r_i$
such that each $z\in S_f$ belongs to at least one disk $|z-c_i|\le r_i$.
The radii are summable with sum at most $b$.

- `Erdos509.erdos_509` (lines 44–45) gives such a cover of cost at most
  $2$ for every $f$. It has no bound on the number of disks. The
  extract gives no separate result paragraph for this declaration.
  It is the disk reading of the question and follows from the finite claim.
- `Erdos509.erdos_509_finite` (lines 50–53) gives, for every $f$, one
  such cover with $|I|\le n$ and cost at most $2$. This is the result
  `erdos_509_finite`.
- `Erdos509.erdos_509_sharp` (lines 58–60) says that for every real
  $b<2$ some such $f$, allowed to depend on $b$, admits **no** cover of
  cost at most $b$, regardless of the index set. This is the result
  `erdos_509_sharp`.

## Weakest steps

1. **What is covered.** Monicity excludes the zero polynomial. A natural
   degree unequal to zero is exactly a positive degree, so even the
   monic constant $1$ is excluded. The complex norm evaluates to modulus,
   and the distance from $z$ to $c$ is $|z-c|$. Thus inclusion in the
   indexed union of closed metric balls in `BoundedDiscCover`
   (lines 32–40) expands to the pointwise final clause of the finite
   declaration. Both inequalities include equality. The centers and
   radii are chosen before $z$, and the covering index may depend on $z$.
   `Nonempty` asserts the existence of data satisfying **all** cover
   fields. It is not a condition on the index set alone.

2. **Finite covers.** A finite index type of size $k$ can be relabeled
   $1,\ldots,k$, preserving every sum, radius and disk. Conversely such
   a list supplies a finite type of indices. The cost is the sum of
   radii, with no factor of two or square. Each index costs its own
   radius, so repetitions give no advantage and may be removed. Finite
   families are summable with their finite sum, giving the principal
   target. Its bare existence clause alone imposes no degree bound.

   The index type can formally be empty, but the empty union cannot
   cover $S_f$. Indeed $|f|$ tends to infinity at infinity by its leading
   term and attains its minimum on a sufficiently large closed disk.
   If that minimum at $w$ were positive, write
   $f(w+h)/f(w)=1+a h^j+O(|h|^{j+1})$ with first nonzero coefficient
   $a$ after the constant and $j\ge1$. Choose the argument of $h$ so
   $a h^j=-|a||h|^j$. For small nonzero $h$ the error has modulus below
   $|a||h|^j/2$ and $|a||h|^j<1$, giving modulus below one and
   contradicting minimality. Thus a root lies in $S_f$.

3. **Infinite covers and sharpness.** The sum bound alone could be
   misleading for a nonsummable family because a totalized sum can
   return zero. The independent `Summable` field excludes that case.
   For nonnegative terms, summability gives convergence of the net of
   finite subsums. Every finite subsum is therefore at most the sum,
   since all later subsums dominate it. Conversely, a real upper bound
   on finite subsums gives convergence to their supremum by taking a
   finite subsum arbitrarily close to it.

   For each integer $m\ge1$ the indices with $r_i\ge1/m$ form a finite
   set. Any $q$ of them require $q/m\le b$. Strict positivity puts
   every index in the union of these countably many finite sets.
   Hence even a family presented on a larger universe can be relabeled
   by a subset of the naturals, preserving all disks and finite subsums.
   Quantification over `ι : Type` therefore loses no possible cover in
   the negated existential. A negative budget excludes even an empty
   sum. A zero budget allows only the empty family, already excluded
   for $S_f$. In particular $f(z)=z$ witnesses both cases of sharpness.

## Strongest attack

Replacing each filled disk by its boundary destroys the answer for
$f(z)=z$. The closed unit disk contains the entire real interval
$[-1,1]$. A family of positive radii with sum at most two is countable
by the argument above. Each circumference meets that interval in at
most two points. Their union cannot cover it. Thus a literal
circumference reading of the Statement has a negative answer, and the
targets cannot give an affirmative answer to that reading. Allowing
arbitrarily many zero-radius singletons would change the question again.

The Claim and both quantitative results expressly use **closed disks
of positive radius**. Under this convention the example has the single
covering disk of radius one. The attack defeats only an unqualified
identification with circumferences. It does not defeat the stated Claim.

## Checklist

- **Quantifiers and scope.** Every admissible polynomial is covered in
  the two upper bounds. Sharpness chooses the polynomial after the
  budget and before any family. There is no exceptional set, density
  qualification, almost-all substitution or minimum-degree asymptotic.
- **Circularity and termination.** The finite-to-general implication
  uses finite summability. The arbitrary-index argument uses positivity
  and summability alone. No target is used to establish its own meaning,
  and no termination assumption enters.
- **Model and convention changes.** Finite lists and finite types agree.
  The index-universe restriction is harmless. Closed disks agree with
  the claim. A change to circumferences fails by the interval witness.
  No averaged or relaxed cover is used.
- **Finite and statistical overreach.** No sampling, probabilistic
  inference or extrapolation. The linear example tests a universal
  reading by counterexample.
- **Uniformity.** Two is independent of the polynomial and its degree.
  The sharpness witness may vary with $b$. No fixed degree or single
  polynomial is asserted to work for every smaller budget.
- **Extremal conclusions.** In units of total radius, the finite target
  supplies actual covers at cost at most two. Sharpness excludes each
  smaller universal budget even in the larger summable class. Therefore
  two is the least universal budget for both classes. This does not
  assert that one polynomial attains worst-case minimum cost two.
- **Consequences and composition.** The finite and sharp targets together
  suffice for both clauses of the Claim. The principal target alone
  omits the disk count and sharpness. No additional premise is needed
  for the two transfers.
- **Computation.** Inapplicable. There are no numerical enclosures,
  capped algorithms, harness inputs or failure exits to audit.
- **Reproduction.** Inapplicable. No rerun assertion or cached result
  enters the review.
- **Source and verdict fidelity.** The comparison is with the supplied
  texts. The Statement uses “circles” without defining them. The
  closed-disk convention is explicit in the Claim. No prior verdict or
  verification quotation was in scope.

## Premises and limits

I used the usual complex metric, natural polynomial degree, finite sums
and unordered summability of real families. The elementary arguments
above supply the nonemptiness and reindexing steps. No local claim or
outside literature theorem is consumed as a verified premise. There is
no dependency standing or batch order to resolve. The issue of what
the question's author meant by “circles” cannot be settled historically
from these texts. The review concerns only the propositions as supplied,
without assessing any proof or compiled artifact.

## Verdict

**refutation-failed** for all three targets under the Claim's closed-disk
convention. Together they give full coverage of the Claim and the
closed-disk reading of Problem 509. The identification with a literal
positive-radius circumference cover is **refuted-as-stated** by $f(z)=z$.
