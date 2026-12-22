---
name: problems/additive_combinatorics/E0817/claims/evidence/verify/whole_claim/grade
title: "Problem 817 — Grade of the written proof review"
desc: |
  Grade of the review of Costa's proof for Problem 817.
created: 2026-12-22T05:15:52Z
updated: 2026-12-22T05:15:52Z
---

# Problem 817 — Grade of the written proof review

***


**PASS.** I accept the **refutation-failed** verdict in `report.md` for the full
extracted claim and its application to the displayed three-term question.

Graded 2026-12-22 05:09:01 UTC by an independent grader, GPT-6. The independent
reviewer also used GPT-6. I had a fresh context, distinct from both the
reviewer and the authors, and no role in preparing the claim or the review.

## Subject and independence

The subject was frozen 2026-12-22 05:02:10 UTC. The report records examination
at 2026-12-22 05:04:43 UTC. I read only the report, `verification.md`,
`subject.md` and the three private extracts identified below. The frozen
sections in `subject.md` are the Statement and Formulation in
`wiki/problems/additive_combinatorics/E0817/_index.md` and the Claim in
`wiki/problems/additive_combinatorics/E0817/claims/2026_09_05_costa.md`.
The proof is Costa, arXiv:2609.06303v1, `costa.pdf`, pp. 1–3, including
Propositions 2.1–2.2, Theorem 1.1 and Corollary 1.2.

The reviewer records fresh separation from authorship, the allowed and actual
reading, unchanged inputs and no excluded exposure. The supplied material
contains the mathematical subject and its two external inputs. I found no
advocacy, standing information about the claim, sibling verdict or indication
of contamination. I received no other mathematical guidance. No exposure
requires a materiality ruling.

## Contract

The restatement preserves the order of the quantifiers, positive distinct
weights, empty subset, nonzero difference and scope of the minimum. The ten
checklist findings cover the canonical failures and named patterns, including
termination, parameter dependence, exact extrema, consequences and source
fidelity. The report gives three independent derivations and tests concrete
failure cases. Its strongest attack distinguishes the dyadic specialization
from the general separation estimate and tests whether the separated lattice
could miss integer kernel vectors. These are genuine risks to the proof.

I traced both propositions and the conclusions back to the supplied sources.
There is no native claim or ledger row to check, pending assumption or batch
order. External locators, hypotheses, uses and proof coverage are explicit.
The examples illustrate possible failures and supply no statistical or finite
basis for the infinite claim. No computation, rerun, formal proof or prior
verifier quotation enters the argument.

## Independent checks

1. In `coefficients.pdf`, OpenAI, September 2026, §§2–4, pp. 2–6, the odd
   cycle and the lift must work together. Under the strict unit bound a
   maximal coordinate has magnitude below two. Nonzero integral tail
   coordinates must therefore alternate from the start of the tail.
   A full even-length tail ends with the sign of the first real coordinate,
   and a shorter tail ends in zero. Thus that real coordinate has magnitude
   below one. The tail sum is zero or the negative of the first coordinate's
   sign, so the block sum lies in $(-1,1)$. Applying this to each block
   forces the old integer block sums to vanish by induction. The blocks are then integral
   and vanish individually. For odd block length $b$, the determinant after
   $h$ lifts is $(1+2^{-b})^{1+b+\cdots+b^{h-1}}$, tending to one for
   fixed $h$. The column sum $(3/2)^h$ can first be made larger than $2k$
   for an integer $k>K$. In (12) adding the other rows into row zero after
   the column subtractions justifies the expansion. The zero-sum embedding
   gives separation by $R$ and the permitted column basis changes and row
   reversal preserve it. The determinant sign choice gives $0<KD<R^n$.

2. In the same extract, §§5–6, pp. 6–8, the integer inverse of $\beta U_t$
   identifies the full kernel via its first coordinate. This excludes a
   proper sublattice as the only source of separation. The degree-$n$ term
   of the first row of $U_t^{-1}$ comes solely from the product of all
   entries on the first superdiagonal of $S$, with sign $(-1)^n$. Multiplying by
   $\beta^{-1}$ gives common leading coefficient $D>0$. The adjugate bound
   controls the error for every integer vector, hence every nonzero kernel
   vector has norm at least $(t-E_B)R$ for $t\ge E_B$. Proposition 5.2 and
   (21) apply before (23)–(24). A box of side $Q\le(t-E_B)R$ has differences
   of norm at most $Q-1$, so even equality is safe. All four clauses of
   Costa Proposition 2.2 hold together.

3. In `korsky-ternary.pdf`, arXiv:2606.24139v1, pp. 6–7, Proposition 4.1
   and Corollary 4.2, ternary injectivity turns a progression into the bit
   identity $u+w=2v$, forcing equality. Conversely a collision gives a
   nonzero bit difference $u+w-2v$ with zero weighted sum. If the three
   sums coincide, canceling overlap between two distinct representations
   leaves disjoint equal positive sums $r$, giving $0,r,2r$. Unit vectors
   exclude duplicate weights. Powers of three witness existence for every
   positive size. This verifies the minimum in Costa Proposition 2.1 with
   the stated convention.

4. For $Q=3^\ell$ and $t=E_B+\lceil Q/R\rceil$, the digit strings fill the
   box exactly. Injectivity gives $d\ell$ distinct positive weights for
   large $\ell$, with $d=n+1$. Writing $H=\max_i a_i(t)$, their maximum
   divided by $Q^d$ equals $H/(3Q^n)$ and tends to $D/(3R^n)$, strictly
   below $\varepsilon$ when $K>1/(3\varepsilon)$. Thus every sufficiently
   large multiple in that progression works. Also $Q^d\le 1+d(Q-1)H$
   forces this construction's ratio to be at least $1/(3d)$, with no
   such lower bound asserted for the minimum. For any $c>0$, choosing
   $\varepsilon=c/2$ gives a ratio below $c$ beyond any threshold.
   Nonnegativity now gives zero lower limit and excludes the proposed
   eventual positive lower bound.

## Limits

The grade covers the supplied written deductions and their application only.
It establishes neither a full limit nor a general estimate for all $k$.
Source identification rests on the frozen extracts and their supplied
metadata. I did not authenticate outside editions, inspect other text,
check repository filing or assess any formalization.
