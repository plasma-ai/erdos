---
name: problems/unit_fractions/E0302/claims/evidence/verify/whole_claim/report
title: "Problem 302 — Review of the lower bound and the half-density question"
desc: |
  Review for Problem 302. The construction gives a lower density bound of five
  eighths and rules out half-density. It does not give the exact optimal
  density.
created: 2026-12-22T01:06:28Z
updated: 2026-12-22T01:06:28Z
---

# Problem 302 — Review of the lower bound and the half-density question

***

## Subject

The independent mathematical reviewer (GPT-6) examined a frozen extract on
2026-12-22 at 00:54 UTC. The reviewer had no part in constructing the argument
and worked in a fresh context under a charge to refute the whole claim.

The extract was frozen on 2026-12-22 at 00:53 UTC. Its complete mathematical
inputs for this review were

- `wiki/problems/unit_fractions/E0302/_index.md` — Statement,
- `wiki/problems/unit_fractions/E0302/claims/2025_03_25_cambie.md` — Claim
  excerpt, including its proof and consequence.

The subject is the construction in the positive integers through $N$, its
size, the exclusion of pairwise distinct solutions, and the resulting answer
to the particular asymptotic question. The independent derivations are below.
No code or other data are needed.

## Independence and reading

The allowed and actual reading was the supplied contract (`verification.md`)
and mathematical extract (`subject.md`) for each of Problems 302 and 488.
Problem 488 has no role in this proof. I used the frozen text unchanged. I had no
author's working material, prior verdicts, separate source texts, outside
searches or communications about the mathematics. The date and locations are
those of the supplied extract. I did not inspect other parts of the named
pages or independently check the repository revision.

## Restatement

For each integer $N\ge1$, let $f(N)$ be the maximum cardinality of a subset
of $\{1,\ldots,N\}$ admitting no ordered choice of three pairwise different
members $a,b,c$ with $1/a=1/b+1/c$. Take all odd positive integers at most
$N/4$ and all integers from $N/2$ through $N$, endpoints included where
integral. The claim is that their union $A_0$ is admissible for every $N$
and has size $5N/8+O(1)$ with an absolute error bound. It follows that
$\liminf_{N\to\infty} f(N)/N\ge5/8$, which rules out $f(N)/N\to1/2$.

## Weakest steps and independent verification

1. **Cutoffs and counting.** The intervals are disjoint for positive $N$.
   An odd positive integer $2j-1$ is in the first piece exactly when
   $1\le j\le (N+4)/8$. The second has $N-\lceil N/2\rceil+1$ members.
   Thus
   $$
   |A_0|=\left\lfloor\frac{N+4}{8}\right\rfloor+
            \left\lfloor\frac N2\right\rfloor+1.
   $$
   Substituting $N=8q+r$ for $r=0,\ldots,7$ gives, in order,
   $8|A_0|-5N=8,3,6,1,12,7,10,5$. In particular the error lies between
   $1/8$ and $3/2$ for every $N$, even for $N=1,2,3$ where the first
   interval is empty.

2. **The distinctness boundary.** Positivity gives $a<b,c$. Order the last
   two as $b<c$. Then
   $$
     2/c<1/a<2/b,\qquad b<2a<c.
   $$
   For $a\ge N/2$ the necessary $c$ exceeds $N$. For $a\le N/4$ in
   $A_0$, reduce $bc=a(b+c)$ modulo two. Since $a$ is odd, exactly one
   odd summand denominator would give $0=1$, and two odd ones would give
   $1=0$. Thus both are even. Every even member of $A_0$ is at least
   $N/2$, contradicting $b<2a\le N/2$.

   This also checks the written factorization route. Adding $a^2$ to
   $bc-a(b+c)=0$ gives $(b-a)(c-a)=a^2$ with both factors positive.
   In the high case each factor is at most $N-a\le a$. Equality of
   the product requires $a=N/2$ and $b=c=N$. In the low case each factor
   is at least $N/2-a\ge a$. Equality requires $a=N/4$ and
   $b=c=N/2=2a$. Both equalities violate distinctness.

3. **The extremal implication.** The empty set is admissible and the
   collection is finite, so the maximum exists. It is at least $|A_0|$.
   In particular $f(N)/N-1/2\ge1/8+1/(8N)$. An error tending to zero
   cannot absorb this gap. This checks the consequence directly, even
   without interpreting the sign of an unspecified $o(1)$.

## Strongest attack

I tried to split the equal pair at a shared boundary into two different
denominators. For $N=4$ the included endpoints give the genuine equal-pair
identities $(a,b,c)=(1,2,2)$ and $(2,4,4)$. Perturbing to distinct
denominators requires one on each side of $2a$. For the high piece the
larger would exceed the permitted interval. For the low piece the smaller
would have to be even in the odd-only piece. This rules out asymmetric
solutions as well as showing why a version allowing repeated denominators
would fail.

## Premises and ledger

The consumed ledger rows form the empty set, including for the asymptotic
consequence. The definition of $f$ is meaningful by the finite maximum
argument above. The only assumptions are the printed positive integer domain,
the equation and pairwise distinctness. All estimates and parity and order
facts used here are elementary. No source theorem, pending standing, local
claim or cross-problem dependency enters. There is no live standing to check
or batch order constraint.

## Checklist

| Item | Finding |
| --- | --- |
| Quantifiers and scope | Verified for each positive integer $N$. No upgrade from almost all, dropped exceptional set or assumption of a limit. |
| Circularity and termination | Clear. The proof exhibits one set without assuming a bound for the maximum. There is no induction. |
| Model and convention changes | Clear. The equation is multiplied by nonzero denominators. The proof concerns actual integer sets with pairwise distinct triples. Neither a relaxed system nor a classification by model class is involved. |
| Finite and statistical overreach | Clear. The eight residues cover every $N$ symbolically. No sample, averaging heuristic, independence assumption or finite extrapolation enters. |
| Uniformity | Verified. The bound $3/2$ on the absolute counting error is independent of $N$. No limits or sums are interchanged. |
| Extremal conclusions | Verified in cardinality and normalized density. A finite maximum exists. No optimality or limiting density is inferred. |
| Consequences and composition | Verified. Both pieces are realizable together and exhaust the construction. The explicit gap above $1/2$ proves the stated negative answer independently of any upper bound. |
| Computation | The floor identity and residue calculation are exact. Numerical enclosures, caps, periods, test harnesses and failure exits are inapplicable. |
| Reproduction | Both the count and exclusion were rederived above. No program, rerun instruction, cache, gate or coverage claim enters. |
| Source and verdict fidelity | The mathematical claims match the supplied Statement and excerpt. The note about where a longer proof appears cannot be checked from the Statement alone and is unnecessary. No external quotation or earlier verifier ruling is used. The verdict is written in full. |

## Verdict and limits

**refutation-failed.** The construction proves a lower bound and answers
the half-density question negatively. It supplies no matching upper bound,
exact maximum, or proof that the normalized maxima converge. The broader
request to estimate $f(N)$ is addressed only from below. This review concerns
the supplied mathematical argument alone.
