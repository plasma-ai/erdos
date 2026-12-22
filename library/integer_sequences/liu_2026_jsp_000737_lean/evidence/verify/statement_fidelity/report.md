---
name: integer_sequences/liu_2026_jsp_000737_lean/evidence/verify/statement_fidelity/report
title: "Problem 873 statement fidelity"
desc: |
  Review for Problem 873. Both answers concern strictly increasing sequences
  of positive integers and positive real cutoffs. The uniform block length
  depends only on the positive exponent. The other length may also depend on
  the sequence. Although the length has natural-number type, a block of length
  zero has least common multiple one and gives infinitely many qualifying
  starts at cutoff two. Neither target concerns Problems 886 or 887.
created: 2026-12-22T03:33:28Z
updated: 2026-12-22T03:33:28Z
---

# Problem 873 statement fidelity

***

## Subject and independence

An independent statement reviewer (GPT-6) examined the extraction frozen
2026-12-22 03:12:16 UTC on 2026-12-22 at 03:14–03:15 UTC. The question is
whether both challenge types count the required blocks, force a positive
length and give the stated dependence on the sequence and threshold.

I had a fresh context separate from authorship and grading, with no role
in constructing or previously using the subject. Access was limited to
the three assigned blind extracts, review guidance and license notices.
For this comparison I read the unchanged `subject.md` excerpts,
`Challenge.lean`, `comparator.json` and the supplied `docs/verification.md`
guidance. No outside search result, private argument, prior verdict or
excluded communication entered the review. The checks below are direct
mathematical comparisons.

Relative to `library/integer_sequences/liu_2026_jsp_000737_lean/` the
inputs are `evidence/assets/comparator/Challenge.lean` (25–48),
`evidence/assets/comparator/comparator.json` and `../../number_theory/liu_2026_number_theory_notes/erdos_873.md` (22–27).
The problem excerpts are `wiki/problems/integer_sequences/E0873/_index.md`
(25–37, Statement) and
`wiki/problems/integer_sequences/E0873/claims/2026_12_12_liu.md`
(30–33 and 45–47, Claim and Formalization). The configuration pairs
`Challenge` with `JSP724` for the two declarations below. The supplied
locators in `JSP724.lean` are 106–107 and 173–174. I read the challenge
types only.

## Counting and boundary attacks

- A map $a:\mathbb N\to\mathbb N$ has an entry at zero. Identifying
  $a(i)$ with the displayed $a_{i+1}$ preserves the first block.
  `StrictMono a` and $a(0)>0$ imply $a(i)\ge i+1$, so all entries are
  positive. Conversely any strictly increasing infinite sequence of
  positive integers has such an indexing.
- `Erdos873.F` (34–38) uses offsets $0,\ldots,k-1$ from each start
  $i\ge0$. The least common multiple is compared strictly to real $X$.
  The set counts starts, so overlapping blocks and equal least common
  multiples both count separately. For the sequence $1,2,3,6,7,8,\ldots$
  at $k=2$, the first three block values are $2,6,6$. At $X=6$ only
  the first qualifies. At $X=6.5$ all three qualify and subsequent terms
  are already too large. This tests both the boundary and the real cutoff.
- For $k>0$ the least common multiple is a positive multiple of $a(i)$.
  Thus a qualifying start has $i+1<X$, making the set finite even for
  nonintegral $X$. The extended cardinal `encard` then represents the
  ordinary count. Its comparison with the extended-real image of the
  real power $X^\varepsilon$ preserves strict inequality, with no rounding.
  For $0<X\le1$ no block qualifies and $X^\varepsilon>0$.
- **The apparent zero-length loophole fails.** Neither declaration
  writes $0<k$. For $k=0$ the empty least common multiple is $1$ at
  every start. Taking $X=2$ gives infinitely many starts. Their extended
  cardinal is top, which cannot be strictly below the finite real
  $2^\varepsilon$. This works for every admissible sequence. In the
  uniform statement one can specifically take $a(i)=i+1$, so the class
  of sequences cannot be empty. Every successful witness therefore
  has positive length in both statements.

## Verdicts by target

### `Erdos873.uniform` (40–42)

**Faithful to the uniform result page and claim.** For every real
$\varepsilon>0$ there exists one positive integer $k$ such that for
every strictly increasing sequence of positive integers and every real
$X>0$, the number of qualifying starts is strictly below $X^\varepsilon$.
The witness precedes both $a$ and $X$, so depends only on the exponent.
The conclusion has no implicit multiplicative constant, lower cutoff or
exceptional set. This supplies the full affirmative answer under the
positive-integer convention, with stronger uniformity in the sequence.

### `Erdos873.erdos_873` (44–46)

**Faithful to the fixed-sequence specialization.** For every sequence
and every real exponent, given positivity of the exponent, positivity
of the first term and strict increase, there is a positive integer $k$
working for every real $X>0$. The witness may depend on the sequence
and exponent. The uniform type gives this by applying its single witness
to the given sequence. The specialization alone does not assert
uniformity across sequences. It fully covers the problem under the
same convention.

## Domain limit and assumptions

The problem excerpt writes $\mathbb N$ and leaves the range of $X$
implicit. The claim and result explicitly specify positive integers
and all real $X>0$. This qualification matters. If a first term zero
were allowed, $a(i)=i$ would have first-block least common multiple
zero for every positive $k$. At $X=1$ that block alone violates the
strict bound $F<1$. Neither type covers such sequences for all positive
$X$. Including $X=0$ would also require a nonnegative count strictly
below zero. The verdicts concern the explicit positive domains.

I assume ordinary Mathlib meanings for finite least common multiples,
extended cardinalities, their order-preserving embedding into extended
reals and the real power. No local proof premise or external result
is needed for this reading. The challenge has placeholder proofs.
The solution module, elaboration and coercion checking, toolchain,
build, replay, grading and tier are outside the assessment.
