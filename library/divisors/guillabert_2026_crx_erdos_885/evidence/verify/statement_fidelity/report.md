---
name: divisors/guillabert_2026_crx_erdos_885/evidence/verify/statement_fidelity/report
title: "Problem 885 — statement fidelity"
desc: |
  Review for Problem 885. The review addresses the full question as stated.
created: 2026-12-22T01:01:36Z
updated: 2026-12-22T01:01:36Z
---

# Problem 885 — statement fidelity

***

**Verdict — refutation-failed.** The type of `Erdos885.not_erdos_885`
agrees with the result and the claim. It gives the full negative answer for
the positive integers on which the problem defines the factor difference set.

## Subject and independence

An independent mathematical reviewer (GPT-6) examined the statement on
2026-12-22 at 00:49 UTC. The subject was frozen at 00:48 UTC. The formal input
was `Challenge.lean` in the held archive of `max-otc/crx-erdos-885`, registry
`PALOMAR-2026-12-09-000014-v2`, revision
`ca54c7ea50fbadb27f6ada2d808367d736ee0b03`. The review includes
`Erdos885.factorDifferenceSet`. The comparison used the following extracts
in `subject.md`.

- Statement of `wiki/problems/divisors/E0885/_index.md`
- Claim of `wiki/problems/divisors/E0885/claims/2026_12_13_guillabert.md`
- Statement of `library/divisors/guillabert_2026_crx_erdos_885/not_erdos_885.md`

The reviewer had no role in writing the subject and worked in a fresh context
isolated from its authors. The allowed and actual reading comprised only the
frozen `subject.md`, `Challenge.lean` and `verification.md` for Problems 212,
324 and 885. Only the Problem 885 inputs bear on this finding. The files were
read as supplied, without changes. No outside search, proof, replay outcome,
prior judgment or author discussion entered the review.

## Restatement

The negation covers the entire universal assertion. Classically, some natural
$k\ge 1$ has the following property. For every set $S$ of exactly $k$ distinct
positive integers, fewer than $k$ natural numbers $d$ satisfy

$$
\forall n\in S,\quad \exists a,b\in\mathbb N,\quad
ab=n\quad\text{and}\quad d=|a-b|.
$$

The factors can depend on both $d$ and $n$. Only the difference must be common
to every member of the set. The theorem specifies no value of the failing $k$.

## Strongest attack — infinite intersections and counting

For an infinite set, `Set.ncard` returns zero. A spurious failure could
therefore arise if a valid witness had infinitely many common differences.
Indeed the definition at $n=0$ permits every $d$ by taking $a=0,b=d$.
An empty intersection would also be the whole ambient set.

Both routes fail. Every selected $n$ must be positive. Then $ab=n$ in
naturals forces $1\le a,b\le n$, so $D(n)\subseteq\{0,\ldots,n-1\}$.
Also `Ns.card = k` with $k\ge1$ gives a member $n_0$ of `Ns`. The intersection
lies inside $D(n_0)$ and is finite. Thus its natural cardinality is the
ordinary count of distinct common differences, and the comparison includes
equality at $k$.

## Other weak steps

1. Although the question calls the $N_i$ integers, it defines $D$ only at
   positive integers. A strictly increasing list in that domain gives a
   finite set of cardinality $k$. Conversely, listing any such finite set in
   increasing order gives the requested $N_1<\cdots<N_k$. Both directions
   preserve the whole intersection. The bounded intersection in the type
   imposes membership for each selected $n$ and no condition for other $n$.
2. In the definition, the cast of $a$ makes subtraction integer subtraction.
   The absolute value is compared with the integer cast of $d$. Thus reversing
   factors preserves the difference. Truncated natural subtraction would
   wrongly put zero in $D(6)$ via $1-6$, but the actual set is $\{1,5\}$.
   Equal factors are allowed, so squares do contribute zero. If integer
   factors are admitted in the prose, a negative pair for a positive product
   gives the same difference after both signs are reversed.

For $k=1$, choosing $S=\{1\}$ gives exactly the one difference zero. For
$k=2$, the squares $16$ and $100$ share both zero and $15$, the latter via
$1\cdot16$ and $5\cdot20$. These examples rule out a reading that denies
witnesses for every $k$. They also test the inclusion of zero and the freedom
to change the factorization.

## Scope and dependency checks

- **Quantifiers and consequences.** The existential choice of `Ns` is inside
  the universal quantifier on $k$ before negation. Negating this statement
  gives at least one failing size. There is no demand that the same set
  work for multiple sizes.
- **Model and bounds.** Distinctness comes from finite set membership and
  the exact cardinality. Repetitions, nonpositive products or counting
  factorizations with multiplicity would change the question. The bound on
  differences depends on the chosen product. No uniform bound or sharp
  extremum is needed.
- **Premises and circularity.** The argument uses the supplied definition,
  standard finite set and cardinality conventions, elementary arithmetic
  and classical quantifier negation. It assumes no local claim or external
  source theorem.
- **Other checks.** No induction, statistical inference, numerical
  verification or rerun claim is involved. The small examples do not
  establish the negative answer.

The challenge contains a proof placeholder. This verdict concerns the type
alone. It does not establish proof validity, agreement with a solution module
or textual identity with a separate conjecture file.
