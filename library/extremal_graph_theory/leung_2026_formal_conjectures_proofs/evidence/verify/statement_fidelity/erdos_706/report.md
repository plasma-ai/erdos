---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_706/report
title: "Problem 706 — statement fidelity"
desc: |
  Review for Problem 706. The result disproves a polynomial bound. It leaves
  the broader estimate of the growth rate unspecified.
created: 2026-12-22T00:48:30Z
updated: 2026-12-22T00:48:30Z
---

# Problem 706 — statement fidelity

***

## Subject and independence

I reviewed the entire type of `Erdos706.erdos_706` and the definition of
`SimpleGraph.DistancePlaneGraph` in `Challenge.lean`, registry
`PALOMAR-2026-12-09-000020-v1`. I compared them with the problem Statement,
the separate exponential Claim and the library Statement in `subject.md`.
The texts were frozen on 2026-12-22 at 00:32 UTC and examined on 2026-12-22
UTC. The issue is whether the type rules out a uniform polynomial upper
bound for finite plane distance graphs, and how much more it says.

I was the independent statement reviewer (GPT-6) in a fresh, isolated
assignment. I had no part in constructing or using the results. I read only
the supplied `subject.md`, `Challenge.lean` and `verification.md` for this
problem and the same three files for the other assigned problem, 1199.
I used the frozen texts unchanged. I saw no private rationale, other review
or excluded communication and did no outside search. I derived the meaning
from the type and definitions, without relying on comments. The reasoning
below is the full check. No solution proof, build or replay was examined.

## Restatement

For every pair of nonnegative integers $C,R$ there exist a nonnegative
integer $r\ge R$, a finite set $P$ of points in the Euclidean plane and a
set $A$ of exactly $r$ distinct positive real numbers for which

$$
\chi(G(P,A))>r^C.
$$

The vertices are precisely $P$. Two distinct vertices are adjacent exactly
when their Euclidean distance belongs to $A$. The choices of $r,P,A$ may
depend on both $C$ and $R$. This is the library Statement, with
“arbitrarily large” made explicit.

## Weakest steps

1. **Metric, vertices and color count.** The scoped notation `ℝ²` expands
   to `EuclideanSpace ℝ (Fin 2)`. Its distance is the square root of the
   sum of the two squared coordinate differences. For example, the distance
   from $(0,0)$ to $(3,4)$ is $5$, whereas the maximum coordinate difference
   would be $4$. The pair is an edge for $A=\{5\}$, and a nonedge for
   $A=\{4\}$. Each finite point or distance set can be represented by a
   `Finset`, with no repeated elements. Passing `P` and `A` to `Set`
   preserves their members.
   The vertex type is the subtype of points in $P$, with inherited
   distance and equality of underlying points. The `Adj` field is the
   conjunction of inequality and distance membership. Positivity already
   excludes distance zero. No edge can be chosen or omitted independently.
   A distance need not occur in $P$. The graph has a coloring with one
   color per vertex, so its extended natural chromatic number is finite.
   Comparing it to the cast of the natural power compares the ordinary
   minimum number of colors with that exact integer.

2. **Negation and thresholds.** For fixed $C$, `∀ᶠ r : ℕ in atTop` means
   that some $R$ works for every $r\ge R$. The universal quantifiers over
   $P,A$ come inside that threshold. Negating the entire existential gives
   every $C$, then every $R$, then some $r\ge R$ and some $P,A$ violating
   the implication. A violation requires both `A.card = r` and positivity
   of every member. The negation of $\chi\le r^C$ is strictly $\chi>r^C$.
   Conversely, the displayed witnesses defeat any proposed $C,R$. Allowing
   integer thresholds instead of natural ones makes no difference since
   we can increase any threshold to at least $1$.

3. **From graphs to the least bound.** For clarity, let $M(r)$ be the
   least common upper bound for the specified graphs. Its existence as a
   finite maximum can be checked independently. For each $d\in A$, divide
   the plane into half-open squares of side $d/2$ and use the pair of
   integer square indices modulo $3$ as a color. Within one square the
   distance is at most $d/\sqrt{2}<d$. Different squares of the same color
   have indices differing by at least $3$ in some coordinate. Half-open
   endpoints make the separation of the two points in that coordinate
   strictly greater than $d$. Thus the tuple of colors for the $r$
   distances uses at most $9^r$ colors and is proper. For every $r$ there
   are legal choices, for example a singleton and $A=\{1,\ldots,r\}$.
   The possible chromatic numbers therefore form a nonempty bounded set
   of integers and have a maximum. The universal inequality in the type
   for fixed $r,C$ is exactly $M(r)\le r^C$.

## Strongest attack

I tried to separate the type from the polynomial question by exploiting
two freedoms in the wording. First, $L$ could be any upper bound. Indeed
$100^r$ is admissible by the square coloring alone. Its rapid growth would
tell us nothing about the least bound. But a witness with $\chi>r^C$
forces **every** admissible $L$ to exceed $r^C$ at that $r$. Conversely,
if the universal power bound holds on a tail, $M$ itself supplies an
admissible polynomially bounded choice. The optimal reading and the
question of existence of a polynomial bound thus give the same test.

Second, an eventual upper bound could be $K r^\alpha$ with a fixed
$K>1$ and a nonintegral exponent. Take a natural $D\ge\max(0,\alpha)$.
For $r\ge\max(1,K)$ this is at most $r^{D+1}$. A bounded variable
exponent has the same fixed upper envelope, and a polynomial is bounded
for $r\ge1$ by the sum of its absolute coefficients times its leading
power. Increasing the threshold loses no witness requirement. Thus the
absence of a coefficient in the type leaves no polynomial escape.

## Checklist

- **Quantifiers and scope — match.** Unbounded witness sizes suffice.
  There is no assertion for every large size, or about density. Taking
  $R\ge1$ excludes the empty distance set and any issue with $0^0$.
  At those sizes neither an empty nor a singleton vertex set beats even
  $r^0=1$. The exponent zero is included.
- **Circularity — absent in the translation.** No induction or assumption
  of the growth claim enters the equivalences. The independent finite
  upper bound above uses only the metric.
- **Model and convention changes — none.** The subtype graph and exact
  positive distance set give all and only the finite graphs specified.
  Neither random edges nor a relaxation of the metric is used.
- **Finite and statistical overreach — absent.** No inference from
  examples, averages, samples or finite ranges supplies the quantifiers.
- **Uniformity — match.** A candidate exponent and threshold must work
  for all admissible sets simultaneously. Dependence on $P$ or $A$ would
  destroy the implication. No interchange of limits or sums is used.
- **Extremal conclusions — match for the polynomial question.** The
  maximum is in units of colors. The type gives no sharp upper bound,
  exact value or exponential rate for this maximum.
- **Consequences and composition — limited.** The exponential Claim's
  positive integer distances are allowed real distances, and
  $r\log(4.0485)-C\log r$ tends to infinity for fixed $C$. Its lower
  bound would suffice for the type. The reverse inference fails as a
  growth argument. Even $\lceil\exp(\sqrt r)\rceil$ beats every fixed
  power eventually and falls below $4.0485^r$ eventually. This is a test
  of rates only. The type supplies neither integer witnesses for every
  $r\ge1$ nor the stated $7^r$ upper bound. A coloring of the whole
  plane restricts to each finite witness, so the same obstruction to a
  polynomial bound transfers. Equality of the two extremal formulations
  is unnecessary and is not asserted.
- **Computation — inapplicable.** The check is deductive. There is no
  numerical enclosure, iteration cap, test harness or failure exit.
- **Reproduction — inapplicable.** There is no computational claim,
  cached output or rerun command. The derivations are given above.
- **Source and verdict fidelity — match within the stated scope.** The
  library Statement and the polynomial question were checked against the
  supplied texts. The exponential Claim is separate. No external source
  attribution, prior ruling or proof certification is relied on.

## Premises

No local claim, pending dependency or external theorem is needed for this
comparison. There is no order of acceptance between the two reviews. I
use classical quantifier logic and the ordinary Mathlib meanings of
`atTop`, `Finset`, Euclidean and subtype distance, and `chromaticNumber`.
I read the local graph definition directly. Imported implementations,
toolchain files, the manuscript and the rigidity result mentioned in
`subject.md` were outside the read set and remain uninspected. The
manuscript claim was compared only as stated in that extract.

## Verdict and grading

**refutation-failed** for statement fidelity. The type exactly captures
the library Statement and suffices for a full negative answer to the
explicit polynomial question in Problem 706. It gives a lower growth
obstruction toward “Estimate $L(r)$”. It leaves the broader quantitative
estimate unspecified and does not encode the separate two-sided
exponential claim. This verdict is confined to the statement. Proof
validity and grading are outside this review.
