---
name: additive_combinatorics/howe_et_al_2026_periodic_summand_characterization_erdos_problem_335/evidence/verify/whole_claim/grade
title: "Grade of the written review for Problem 335"
desc: |
  PASS for the review of the periodic form of the criterion,
  with a separate argument for the scale premise in this application.
created: 2026-12-22T05:43:51Z
updated: 2026-12-22T05:43:51Z
---

# Grade of the written review for Problem 335

***

Graded on 2026-12-22 at 04:57:49 UTC.

**PASS** for [review.md](review.md), examined by the independent reviewer
(GPT-6) on 2026-12-22 04:54 UTC. I accept **refutation-failed** for the
periodic-form characterization and its application to the frozen question,
including necessity, sufficiency, the modular boundary and both literal
packing tests.

I am the independent grader (GPT-6). I had a fresh context distinct from
authorship and review, with no role in either. I read the allowed extraction
frozen 2026-12-22 04:37:38 UTC, the report and the
[grading contract](../../../../../../docs/verification.md) only.
The reviewer's separation, refutation charge, stated reading and exclusions
fit this assignment. I found no evidence of excluded exposure. I rely on the
supplied provenance of the copies.

## Subject and contract

The targets are the Statement in
`wiki/problems/additive_combinatorics/E0335/_index.md` and Claim in
`wiki/problems/additive_combinatorics/E0335/claims/2026_11_12_howe_huffman_kohlmeyer_kruer.md`
as extracted in [subject.md](../../assets/whole_claim/subject.md). I compared
the report with
[the periodic form](https://github.com/Ghuffy1/erdos-335/blob/29e64ce67b4999f76657bb4b51e306076f59e689/paper/notes/FULL_CANDIDATE_PERIODIC_FORM_20261111T0010Z.md),
[the earlier form](https://github.com/Ghuffy1/erdos-335/blob/29e64ce67b4999f76657bb4b51e306076f59e689/paper/notes/FULL_CANDIDATE_20261110T2357Z.md),
the eleven
supporting notes listed in the report,
[the supplement](https://github.com/Ghuffy1/erdos-335/blob/29e64ce67b4999f76657bb4b51e306076f59e689/paper/gluing-details.md)
and all three supplied source excerpts.

The restatement preserves the quantifiers for positive integers and ordinary
prefix densities, actual supports, the infimum over all positive moduli,
and the different finite, singleton and infinite sparse conditions. The
earlier changing-mask description alone would leave the periodic-summand
conclusion open. The reviewer examines the additional argument. The report
covers the general and problem-specific checklist, rederives three vulnerable
transfers, attacks switching between periodic sides and records the sources,
limits and verdict. No local claim supplies a premise. There is no batch,
computational evidence, reproduction claim or verifier quotation to check.

## Independent checks of the argument

- Factorial covers recover the literal closure by intersection. A periodic
  tail gives the same infimum as its density by refining away finitely many
  exceptions. Thus the lower-density alternative in Ackelsberg–Richter
  Theorem 1.3 suffices even at $s=1$. A missed class there makes the two
  complementary supports partition the quotient by capacity. The printed
  identity repeating $A+H$ is unnecessary and the report's example exposes
  the error. Every eventual period of that example is divisible by three,
  so the repeated term would give $2/3-1/h$ for period $h$.
- In the finite completion argument the two hole counts sum to less than
  the stabilizer size. Any new quotient class forces at least as many new points
  as the deficit, more than the slack inside the proposed cover. This
  remains applicable when testing uniqueness by enlarging a mask to a
  completion, since each literal opposite support still translates the
  enlarged mask into the cover. For a smaller baseline, the lower bound
  $x=\alpha-(|S|-1)/h$ and one extra translate leave exactly zero slack.
  Every other occupied first class fills. A second representation using
  one would fill the partial output. An additional second class would
  enlarge the aperiodic base. These checks justify the literal uniqueness
  and the fixed-shift comparison used later.
- For zero input gap, fixed-translate domination passes to every carrier
  point by continuity in $L^1$. At each finite partition the averages
  are constant on clopen cosets, so the comparison is simultaneous in
  all representations. The binary height converts a maximum into the
  capped sum. Including zero-height points preserves the projection.
  The vertical models are Borel and the sum analytic in a compact metric
  group. Griesmer's compact Proposition 1.1 applies with inner measure
  even for extensions. Every open subgroup contains the circle, so strict
  deficiency or an extension would contradict the projection gap. A full
  vertical fiber excludes the proper interval case of Theorem 1.3.
  Unique active restrictions keep the gap and multiply it by the index
  upon normalization. Thus iteration stops with a periodic side.
- Theorem 9.1 is used with a fixed opposite prefix per scale and direction.
  One may omit the last prefix point at a cyclic endpoint, losing at most
  one input point. Adding back a slowly increasing initial segment costs
  only its length in possible wrapped residues. This preserves all fixed
  literal supports. A positive modular deficit bounds the stabilizer
  index. The extra literal translate then forces the window-side mask to
  fill. At zero limiting deficit one-sided containment gives equivalence
  in measure by equality of masses.
- The cyclic inputs, sum and active coset restrictions are internal.
  A fixed subgroup index holds in the finite factors on an
  ultrafilter-large set. Restricting to it multiplies mass by that index and
  gives
  the normalized subgroup Loeb probability. Griesmer's Proposition 10.2,
  Remark 10.3, Corollary 10.4 and Lemma 10.14 apply at the stated
  positive-mass stages. Uniqueness prevents old backgrounds from
  contributing to a finer active sum. The literal prefix-side gap bounds
  every combined index by its reciprocal. A circle character remains
  onto on each finer residue subgroup by divisibility, and the restricted
  probability pushes to Haar. This supplies positive proportions in
  **every** refinement. The opposite actual window's capacity bound then
  gives the exact literal output support. With active fractions $x,y>0$
  this gives $h\Delta=1-x-y$, whereas the input gaps multiplied by
  $h$ are at least $1-x,1-y$ respectively. Conversely the strict
  periodic reduction bounds the opposite gap by $\Delta$ by a fixed
  translate of its active carrier. With both baselines saturated the
  sole extra output carrier contains a translate of either extra input
  carrier, giving the bound for both. This excludes periodic profiles,
  even on the shorter prefixes, when both gaps exceed $\Delta$.
- Comparing partial output classes at a common refinement fixes the
  positive terminal index. Both input sizes are forced by rounding up
  their scaled densities. This identifies the supports in the two
  orientations and the unique active expression. Prefix diagonalization,
  averaging and vanishing successive increments fix the resulting
  template. The positive sections therefore hit every progression beyond
  any initial cutoff. Theorem 1.4 applies with modulus forced to one and
  ordinary positive second density, yielding literal containment.
- In the remaining positive-gap case a zero prefix terminal in each
  direction would give two strictly smaller baselines on the same
  prefixes. Refining the strict reduction gives a full fine class above
  every occupied coarse class on the opposite side and a literal shift
  supplying the remaining mass, contradicting this. For the resulting
  periodic window labels I checked the variable-offset estimate by
  subtracting two prefix errors $o(H)$ and using differentiation on a
  centered interval of comparable length. At a strict target, a positive
  source extra residue and matching source labels force full fine output
  classes of total mass at least $x$ inside capacity $x$. Equality
  recovers the same periodic source and target mask by the fixed shift.
  Its saturated baseline determines the other mask. At a doubly saturated
  target the two extras would force a forbidden output. This rules out
  label changes under addition almost everywhere. Convolution gives a
  tail modulo null sets. Disjoint closed slices and small prefix increments
  exclude switching between subsequences as well.
- Outside the two-mask union both summands must be literal exceptions.
  In the sparse case translation by the minimum leaves the excess of
  $V+D$ over $V$. Fixed-shift equivalence gives the gcd condition
  and suffices for finite $D$. For infinite $D$ the clipped run sums
  intersected with the complementary runs count precisely the excess.
  Exact carries retain initial exceptions. Greedy longest disjoint
  intervals bound each union within a factor of three in integer lengths.
  Thus both tests give the required zero upper densities. For arcs,
  equidistribution and integer Kneser match the upper and lower bounds.
  Recombining the backgrounds with the unique active expression gives
  $s$ in both single-expression cases.

## The scale premise

The report correctly identifies a flaw in (8.14) on printed p. 56 of
[ackelsberg-richter.pdf](https://arxiv.org/pdf/2604.12864v1),
arXiv:2604.12864v1.
With the report's $K^-= \lfloor N/\log N\rfloor$, $K^+=N$, the
ratio of the first indicated scale to the second tends to infinity.
The report relies on Theorem 8.7 on p. 55 at statement depth, as the
assignment permits. The defective interpolation is absent from the
deductions being graded. I also checked the needed universal scale
conclusion independently as follows. I use ratio separation as in the
notes and the simplification (8.8).

Take $f:\mathbb N\to[0,1]$, $K^-\to\infty$, $K^-=o(K^+)$,
$K^+\le N$ and $N_{\rm prev}/N\to0$, passing to a subsequence as needed.
Put $R=K^+/K^-$, $D=\sqrt{\log R}$. For $0<\lambda<1$ and
$0\le\eta\le1$ use lengths

$$
 L_{\lambda,\eta}=
 \left\lfloor K^- R^{(1+\lambda)/3}\exp(\eta D)\right\rfloor .
$$

These are strictly inside the bounds and separated by divergent ratios
in lexicographic order, since $D=o(\log R)$.

In the Hilbert ultraproduct of normalized $L^2([N])$ spaces over a
nonprincipal ultrafilter, let $M_L$ be the closed span of sequences
$c(n)e^{2\pi i n\theta(n)}$ with $|c|\le1$ and both parameters
constant on successive blocks of length $L$, truncating the last.
For $L=o(L')$ we have $M_{L'}\subset M_L$ by copying on fine
blocks, losing only blocks crossing a coarse boundary. The squared
projection norms of the input $f$ therefore decrease. The drops from
$\eta=0$ to $\eta=1$ have every finite sum bounded by one, so choose
$\lambda$ with zero drop. Nestedness gives a common projection $p$
at the two lengths $L_0,L_1$, suppressing $\lambda$.

The projection admits representatives in $[0,1]$. Indeed finite sums
form a conjugation-closed algebra with constants. Clipping the real part
of a bounded finite sum into $[0,1]$ stays in its closed span by
polynomial approximation. Clipping is contractive, hence the clipped
projection belongs to the subspace and cannot increase distance to
$f$. Uniqueness gives the assertion. Take approximants to $p$ at
$L_1$ with errors tending to zero, splitting scalar coefficients into
terms of magnitude at most one.

The residual $g=f-p$ has zero limiting mean and is orthogonal to
$M_{L_0}$. Choosing a maximizing frequency and phase independently
on each $L_0$-block shows that the sum of maximal absolute Fourier
sums on these blocks, divided by $N$, tends to zero along the
ultrafilter. In sliding windows of length $H'=L_{1/8}$ the average
maximal normalized Fourier sum also tends to zero. Each full block
is counted at most $H'$ times and partial blocks cost at most
$2L_0/H'$ per window. This gives vanishing $U^2$ by (8.11).
Equivalently, on an interval of length $m$ the fourth power of the
normalized $U^2$ norm is at most $3/2$ times the square of the
maximal normalized Fourier sum, by Parseval and the interval energy
$(2m^3+m)/3$.

For $1/3<\eta<2/3$ take bounds
$H^\pm=\lfloor L_\eta\exp(\pm\sqrt D)\rfloor$. For each fixed
approximant, integer frequency combination $w$ and integer $C\ge1$,
consider the exceptional condition

$$
 1/(CH^+)\ \le\ \|w\cdot\theta(n)\|_{\mathbb T}\ \le\ C/H^- .
$$

The frequency ranges for any finitely many distinct $\eta$'s are
eventually disjoint. Thus only countably many parameters can have
positive ultralimit exceptional fraction. Choose one parameter outside
all these countably many exclusions. This gives the separation in
Definition 8.6 for every intermediate length simultaneously, since any
real bound is covered by rounding it up to an integer. Constancy
fails only near block boundaries since $H^+=o(L_1)$.

Extract an ordinary subsequence realizing the countably many ultralimits
of errors, means, Fourier bounds and exceptional fractions. Concatenate
the representatives of $p$ and the parameters of each approximant on
successive $(N_{\rm prev},N]$. Earlier indices cost $o(N)$ points,
and affected windows also have proportion $o(1)$. With residual defined
by subtraction these are single functions on the positive integers
satisfying Definition 8.6, with $H'=o(H^-)$.
This verifies the universal interval used in the nested argument. Each
earlier stage extends the diagonal lengths on its omitted indices before
restricting the defining limits. No change of macro multiple is assumed
to preserve goodness on its own.

## Limits

The other external interfaces were checked at statement depth against
the supplied versions, including
[griesmer-compact.pdf](https://arxiv.org/pdf/1112.6403v3)
(arXiv:1112.6403v3) and [griesmer-loeb.pdf](https://arxiv.org/pdf/1807.01694v3)
(arXiv:1807.01694v3), with finite Kneser as supplied. This grade does
not certify the full external proofs. The older note's attribution of
adaptive uniformity to (9.5) remains unverified. The target uses fixed
external prefixes. The report's independent missing-residue argument
also works because reduction modulo a length divisible by the forbidden
modulus preserves the exclusion under wrapping. I make no finding on
priority, formalizations, or a finite decision procedure.
