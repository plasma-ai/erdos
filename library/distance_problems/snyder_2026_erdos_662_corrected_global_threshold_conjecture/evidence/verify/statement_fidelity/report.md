---
name: distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture/evidence/verify/statement_fidelity/report
title: "Problem 662 — fidelity of the global threshold statement"
desc: |
  Review for Problem 662. The target disproves the closed threshold bound for
  average degree. The review derives the other pair-count formulations. The
  final question needs a separate argument.
created: 2026-12-22T00:57:28Z
updated: 2026-12-22T00:57:28Z
---

# Problem 662 — fidelity of the global threshold statement

***

**Verdict — refutation-failed** for the result page and the four pair-count
readings of the main question. The target states the closed, average-degree
case. Its consequences require the changes of units and radius below. Coverage
of the printed problem is partial.

## Subject and independence

The independent mathematical statement reviewer (GPT-6) examined the extraction
on 2026-12-22 at 00:50 UTC. It was frozen on 2026-12-22 at 00:48 UTC. The
external subject is registry PALOMAR-2026-10-17-000002-v1, archive member
`Challenge.lean` of `AItoBit/erdos-662-proof` at
`91f70364bf88c9ae8181aa82a703a7ba2d369901`, declaration
`Erdos662.not_globalThresholdConjecture` and its five local definitions.
The sections reproduced in `subject.md` are

- `library/distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture/not_global_threshold_conjecture.md`, Statement
- `wiki/problems/distance_problems/E0662/claims/2026_07_15_snyder.md`, Claim
- `wiki/problems/distance_problems/E0662/_index.md`, Statement.

The reviewer had no role in constructing the subject and worked in a fresh
context. The permitted and actual reading was the unchanged `subject.md`,
`Challenge.lean` and `verification.md` for each of Problems 662, 738 and 1111.
The three comparisons are independent of one another. No search, private
argument, solution, prior assessment, replay result or outside mathematical
communication entered the review. The challenge's comments about the printed
examples were checked independently below.

## Restatement

Let $F(t)$ count nonzero integer pairs with $Q(a,b)=a^2+ab+b^2\le t^2$.
Write $D_t(P)$ for the number of ordered pairs of different points of $P$
at Euclidean distance at most $t$. The negation in the declaration says,
classically, that there exists **one real** $t\ge1$ such that for **every**
natural $N$ there is a finite planar set $P$ of size $n\ge N$, all distinct
points at least one apart, with
$$
D_t(P)>nF(t).
$$
This is exactly the result page. It supplies arbitrarily large sizes. The
formula does not quantify universally over all sufficiently large sizes for
the counterexamples.

## Weakest steps

1. **Quantifying configurations.** Negating `GlobalThresholdConjecture`
   retains the lower bounds on $t$ and size and the separation hypothesis.
   Failure of the final weak inequality is strict excess. The cutoff was
   allowed to depend on $t$ alone. The finite index type, its finite
   enumeration and decidable equality, and the map can depend on $N$.
   Every finite configuration admits indices in $\mathrm{Fin}\,n$.
   Conversely `OneSeparated` forces injectivity since coincident images
   have distance zero. The explicit square root in `euclideanDistance`
   uses both real coordinate differences, so there is no ambiguity about
   a product metric. Empty and singleton types have zero close pairs and
   cannot witness failure, even for $N=0$.

2. **Lattice count.** The basis $(1,0),(1/2,\sqrt3/2)$ is independent and
   gives squared length $Q$. For nonzero integer pairs this is a positive
   integer, attaining one. The identity
   $2Q=a^2+b^2+(a+b)^2$ bounds both integer coordinates in a finite box.
   Thus `Nat.card` in `triangularNeighborCount` counts a finite subtype.
   The exclusion removes just the origin. Since $t\ge1$, squaring the
   threshold preserves the comparison. Each lattice point has one neighbor
   for each such vector by translation.

   The example at radius three fails a direct check. In
   $4Q=(2a+b)^2+3b^2\le36$, the possible $|b|$ are $0,1,2,3$.
   Counting integers $2a+b$ of the parity of $b$ gives respectively
   $6,6,5,4$ choices per signed row after removing the origin. The total is
   $6+2(6+5+4)=36$. Equivalently the positive squared lengths up to nine
   are $1,3,4,7,9$ with multiplicities $6,6,6,12,6$. Thus $F(1)=6$,
   $F(\sqrt3)=12$ and $F(2)=18$. The printed $f(3)=18$ is incompatible
   with the closed neighbor count. The result page fixes a consistent
   convention.

3. **Units.** `closeDirectedPairs` filters the full product of indices,
   excludes the diagonal and uses $\le t$. Symmetry gives $D_t=2U_t$ for
   the unordered count $U_t$. The sum of the point degrees is $D_t$,
   so the average degree is $D_t/n>F(t)$. For the literal total count,
   $U_t>nF(t)/2\ge F(t)$ since $n\ge2$. The ordered total also exceeds
   $F(t)$. This calculation would not give $U_t/n>F(t)$.

## Strongest attack and remaining parts

A configuration can put every close pair exactly on the boundary. For
example two points a unit apart contribute two ordered pairs at radius one
and none below one. Simply changing the sign in the filter could destroy
the excess. Also, choosing a new radius separately for each configuration
would give the wrong quantifier order.

Choose once, from the witness $t$ alone, a real $s$ with
$$
t<s<\sqrt{\lfloor t^2\rfloor+1}.
$$
Integrality of $Q$ gives $F_{<}(s)=F(s)=F(t)$, even when $t$ itself is a
lattice radius. Every counted pair at $t$ lies strictly below $s$.
Hence $D_{<s}\ge D_t>nF_{<}(s)$ for the same unbounded family. The units
argument gives the strict total version as well. No margin uniform in the
point sets was assumed. This defeats the attack for the existential radius
in the claim, without asserting the strict version at the original radius.

The false upper bound suffices to reject the proposed bound with its
equality qualification. There is no separate classification of equality
cases in this type. Multiplicity counts alone give no count of distinct
numerical distance values. Nor is the witness constrained to the printed
$\sqrt3-\epsilon$ range. The separate literal question about a count below
one has a simple independent obstruction. For any
$0<\epsilon<\sqrt3-1$, take arbitrarily many consecutive integer points
on a line. Their unit gaps give at least $n-1$ unordered pairs and average
degree at least $2(n-1)/n\ge1$ for $n\ge2$. Even a count of distinct lengths
includes one length. This observation is outside the declaration.

## Checklist

- **Quantifiers and scope — pass.** One radius survives every cutoff.
  The separate question and equality cases have the limits just described.
- **Circularity — pass.** The transfers use the proposed inequality's
  negation as the proposition being interpreted. None assumes a witness to
  prove the negation itself.
- **Model and convention changes — pass for the stated readings.** The
  Cartesian metric, lattice and finite sets match exactly. The printed
  third example fails.
- **Finite and statistical overreach — pass.** The shell enumeration tests
  examples only. The average is an exact identity.
- **Uniformity — pass.** The radius adjustment depends only on $t$.
- **Extremal conclusions — limited.** Strict excess is in the stated units.
  No optimal radius or uniqueness statement follows here.
- **Consequences and composition — pass.** The four readings follow by the
  two transfers, with no author-supplied estimate.
- **Computation — inapplicable.** All counts and comparisons above are
  derived by hand.
- **Reproduction — inapplicable.** No executable evidence or run claim is
  used.
- **Source and verdict fidelity — pass within scope.** The result and claim
  were compared with the supplied Statement. No earlier verdict was used.

## Premises and verdict limits

The comparison uses classical logic and the usual semantics of real arithmetic,
finite types, finite sets and natural cardinality. No local claim, other
problem, or external theorem is used as an established premise. No dependency
standing or ordering is needed. The implications to the claim assume the
target proposition. The supplied proof position contains `sorry`. This review
covers the type and its mathematical consequences only. It offers no proof,
build or replay finding, grade or tier.
