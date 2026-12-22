---
name: problems/diophantine_problems/E0364/claims/evidence/verify/consecutive/report
title: "Problem 364 · Review of the deduction from An’s product theorem"
desc: |
  Independent review of the full deduction on 22 December 2026.
  The verdict is refutation-failed with An's Theorem 1 taken at
  statement depth.
created: 2026-12-22T08:23:28Z
updated: 2026-12-22T08:23:28Z
---

# Problem 364 · Review of the deduction from An’s product theorem

***

## Subject and independence

**Subject.** Frozen 2026-12-22 08:14:37 UTC.
Examined 2026-12-22 08:16:59 UTC.
I reviewed the entire assertion and proof in “Exact subject” of
`wiki/problems/diophantine_problems/E0364/claims/evidence/assets/consecutive/subject.md`
against the “Statement” from
`wiki/problems/diophantine_problems/E0364/_index.md`, lines 25–26,
reproduced there. The snapshot defines the text reviewed, including the
application of the external result. It asks whether three consecutive
positive integers can each be powerful. A positive integer is powerful
if every prime in its factorization has exponent at least two.

**Independence.** I served as the independent mathematical reviewer
(GPT-6) in a fresh, isolated context charged to refute the claim. I had
no part in writing the proof, collaborating on it or building on it.
I read only the supplied frozen snapshot, the first page of An’s paper
identified below and the complete contract `docs/verification.md`. These
were the allowed inputs and stayed unchanged. I saw no private reasoning,
prior verdicts, excluded communications or outside search results. I did
not consult the live pages or follow source links.

The independent derivations and attacks are in this report. The deduction
is noncomputational. No proof code, data files or rerun steps are needed.
The source proof, a separate proof or formalization, and progressions of
step two are outside this review.

## Restatement

For every integer $a\ge1$ there are an index $i\in\{0,1,2\}$ and a prime
$p$ such that $p\mid a+i$ and $p^2\nmid a+i$. Thus the answer to the
quoted existence question is negative. The prime and index may both
depend on $a$. The integer $1$ is powerful by vacuity.

## Checklist

1. **Quantifiers and scope.** Satisfied. Theorem 1 includes every $a\ge1$
   and equality at $k=3$. For $a=1$ the product is $6$, and $2$ itself
   fails the square condition. There is no eventual, density, exceptional
   set or limiting qualification.
2. **Circularity.** No circular step in the written deduction. There is
   no induction or termination assumption. The provenance of the external
   premise matters for odd starts, as explained below. Its proof
   dependencies remain for the integrator to check.
3. **Model and convention changes.** Satisfied. The same integer product
   occurs on both sides of the application. Its prime exponents add
   exactly. There is no passage by analogy to another model, relaxation,
   average or limit.
4. **Finite and statistical overreach.** Inapplicable. There is no
   extrapolation from examples, heuristic estimate or sample, independent
   or correlated.
5. **Uniformity.** Satisfied directly by the two universal quantifiers
   of the external premise. No parameter bounds, uniform constants,
   error terms or exchanges of limits or sums are required.
6. **Extremal conclusions.** Inapplicable. No extremum, attainment or
   sharpness claim is used or drawn.
7. **Consequences and composition.** Satisfied at the stated premise
   depth. Each prime dividing the product divides a term. If all terms
   are powerful, its square divides that term and hence the product.
   The theorem gives a prime whose square does not divide the product.
   Every proposed triple has a positive least term and occurs in this
   substitution. No inventory or realizability hypothesis is needed.
8. **Computation.** Inapplicable to this deduction. There are no numerical
   bounds to certify, iteration caps, coverage ranges, test legs or
   failure exits. An’s computer-assisted proof is outside the boundary.
9. **Reproduction.** Inapplicable. The frozen deduction carries no rerun
   command, reported test counts, harness or cached gate result.
10. **Source and verdict fidelity.** The displayed Theorem 1 supports the
    exact premise. The scope of the first page’s evidence about its
    inputs is limited as recorded below. No earlier verifier’s ruling was
    supplied or used. The verdict is written in full.

## Weakest steps

1. For $m\ge1$ let $v_p(m)$ be the exponent of the prime $p$ in $m$.
   An defines $P(m)$ as the product of the primes with $v_p(m)=1$.
   Since each such prime exceeds one, $P(m)=1$ exactly when the set is
   empty. This is equivalent to the problem’s divisibility condition
   even at $m=1$, where the prime product is empty.
2. Fix $p$ and write each term as $p^{e_i}u_i$ with $p\nmid u_i$.
   The product of the $u_i$ is nonzero modulo $p$ because the residues
   lie in a field and are nonzero. Hence
   $v_p(a(a+1)(a+2))=e_0+e_1+e_2$. If each term is powerful, each
   summand is zero or at least two. Every positive sum is therefore
   at least two. This justifies the written product step even with
   shared prime factors.
3. Substituting $k=3$ makes An’s last factor $a+2$. The prime supplied
   for the product has exponent sum one. Exactly one summand must
   equal one, so its term violates the problem’s condition. This
   derives the negative answer directly and checks the direction of
   the contradiction independently.

## Strongest attack

I tried to exploit a simple prime in one term that disappears as a
simple prime of the product. Only the endpoints can share a prime,
and that prime must divide their difference $2$. For example, in
$2,3,4$ the prime $2$ has exponent one in the first term and three in
the product. Thus one cannot simply transfer a term’s witness to the
product. The proof starts with the product witness from An when
drawing the contradiction. A shared prime contributes at least two
to the sum, so it cannot be that witness.

This also exposes a possible source of circularity. For even $a$ one
endpoint is $2$ modulo $4$ and already fails the condition. For odd $a$
the three terms are pairwise coprime, since the endpoints are odd and
adjacent terms are coprime. In this case a prime occurring exactly once
in any term survives exactly once in the product. Thus the odd-start
restriction of An’s $k=3$ assertion is equivalent to the target once the
even case is disposed of. Invoking an independently established product
theorem is sufficient. Deriving its odd-start case by assuming this very
answer would leave that part unsupported.

Page 1 mentions a result on three consecutive powerful integers in [4]
and separately specifies local calculations and geometry in §15 of [4]
as inputs. Citing the same paper does not show reliance on its final
conclusion. The page also cannot exclude such reliance along the proof
chain. I found no use of that conclusion in the frozen deduction itself.

## Premises

**Local.** The target statement supplies a definition and a question.
Prime divisibility and the elementary exponent rule above suffice for the
local argument. No native L-claim, ledger row, batch dependency or pending
local promotion is consumed.

**External, claims checked.** Xiru An, *Powerful products of consecutive
integers*, 15 December 2026, p. 1, §1, Theorem 1, in the edition linked
in the snapshot. The permanent locators supplied are
`library/diophantine_problems/an_2026_powerful_products_consecutive_integers/theorem_1.md`
and `wiki/problems/diophantine_problems/E0137/claims/2026_12_15_an.md`.
I read the supplied first page of that edition. The reading copy is
not held as a separate library file.

The theorem states that for all integers $a\ge1$ and $k\ge3$ there is
a prime $p$ with $p\parallel a(a+1)\cdots(a+k-1)$. The abstract and
the definition of $P$ confirm multiplicity exactly one. Only $k=3$
is needed, with no restriction on the starting point beyond positivity.
Theorem 2 and any exclusion of powerful progressions supply no separate
premise here.

“Inputs and scope” lists Theorems 2.1 and 10.2 and Lemmas 2.4 and 10.3
of [5] and local calculations and geometry in §15 of [4]. An describes
reliance on recent preprints and disclaims independent verification of
their underlying theory. The snapshot identifies the spectral and
progression inputs as unrefereed. The first page gives the paper’s
overall dependencies. It does not by itself trace Theorem 10.2 to the
$k=3$ proof or establish the referee status of either input. I did not
check the proof, computations or preprints.

## Verdict and grading

**refutation-failed** for the full frozen deduction and its application
with An’s Theorem 1 taken at statement depth. The external proof has
no independent verification from this review. The integrator must
confirm the premise’s standing and absence of circular reliance before
using the result. If either remains unresolved, this review supports
the implication from the stated premise alone. A distinct grader must
assess the report contract and independence.
