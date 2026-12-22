---
name: problems/polynomials/E1151/claims/evidence/verify/whole_claim/grade
title: Problem 1151 review grade
desc: |
  PASS on 22 December 2026 for the verdict refutation-failed on the
  fixed-point classification, including the two independent deductions.
created: 2026-12-22T04:30:32Z
updated: 2026-12-22T04:30:32Z
---

# Problem 1151 review grade

***

**PASS** for the whole mathematical review in `report.md`. I accept **refutation-failed** for Theorem 1.1(a), Theorem 1.1(b) and their application to the fixed point in the supplied Formulation. The review also correctly assesses the two mathematical consequences in §7.

**Grader.** Independent mathematical grader (GPT-6), 2026-12-22 04:27:41 UTC. I worked in a separate fresh context, had no role in authorship or review and received no other mathematical material. The reviewer (GPT-6) records a fresh refutation assignment, no authorship, collaboration or prior use, a fixed reading set and no excluded exposure. The packet contains the mathematical extracts and references needed for the task. Its guidance identifies the external premises and expressly leaves the unavailable one to proof or qualification. I see no private advocacy, prior verdict or indication of contamination. Independence passes on that record.

## Subject and contract

I graded the sibling `report.md` (examination 2026-12-22 04:22–04:26 UTC) against `verification.md` and the extraction in `subject.md` frozen 2026-12-22 04:22:08 UTC. The native sections are the Statement and Formulation of `wiki/problems/polynomials/E1151/_index.md` and the Claim of `wiki/problems/polynomials/E1151/claims/2026_04_30_chojecki.md`. I checked the attached unsigned note dated 29 April 2026 (`note.pdf`, pp. 1–9), `erdos1941-1.pdf` (p. 309) and `erdos1943-1.pdf` (p. 647). These are the private packet's copies. I used no outside source or live checkout.

The report identifies its sources and reading depth, restates all quantifiers, gives explicit verdicts across the audit checklist, derives three vulnerable steps and attacks shared nodes, orders with many distinct prime factors and later sampling of narrow supports. It checks the consequences separately. No native claim, pending dependency, computation, batch or repeated cycle enters this proof. The reported inapplicability of executable checks is justified. Both external mathematical steps receive independent proofs in the report. No unresolved mathematical hypothesis remains.

## Mathematical checks

**Nonempty closed sets.** The note uses real continuous functions, degree at most $n-1$, Chebyshev roots and finite subsequential limits. The angle change is invertible. A node row gives exact evaluation. Pairing the other rows' alternating samples of the continuous quotient gives decay for each fixed block vanishing near the point.

The reviewer correctly identifies two local wording errors. In Lemma 2.2 the omitted doubled residue zero cannot arise for the irrational angles under consideration. The double-angle identity proves the bound directly. In Lemma 3.1 the full denominator is $d|\theta-\theta_0|=\pi|m-2d\alpha|/2$. The progression $1\bmod 2s$ gives the required harmonic lower bound, including the endpoint estimates by the cotangent formula and reflection. The small cosine cancels against the numerator of (6).

A primitive node of order $ns$ occurs precisely at odd multiples of $ns$. On a row $nu$ where the evaluation point is not a node, the signed contributions therefore sum with factor $\sum_{s\mid u,\,s\le R}\mu(s)$ for odd $u$. On node rows the block vanishes at the evaluation point. This isolates the chosen row through the block and gives a later bound $2/(\kappa\sqrt R)$ by divisor pairing. I checked the constant in the separate near-miss estimate. Concavity gives a factor two in the weight bound, and linear tent decay compensates for approaching the evaluation point. The grid count then gives at most $\delta/(2\pi)+\delta/2<\delta$ with the stated choices. Constants depending on fixed $R$ affect only how large a row must be chosen. The recursive coefficients are bounded by $2B$, the function series converges uniformly, and the unselected rows have a summably small tail after any fixed initial segment. This excludes extraneous limits. The concatenated nets give every prescribed limit, including isolated values.

**Forced subsequences.** Cassels [1] remains unread. The replacement argument works. Reduced approximants $a/q$ from pigeonholing have unbounded denominators and error at most $1/q^2$. Solving $na\equiv\lfloor q/2\rfloor\bmod q$ with $0<n<q$ gives half-integer distance at most $3/(2q)\le3/(2n)$. Irrationality excludes any bounded subsequence of these $n$ as $q\to\infty$. The nearest weight has magnitude at most two even for much closer approximations. The other absolute weights total $O(\log n/n)$, so reproduction of constants and continuity force $f(x_0)$. Even reduced denominators give exact node rows infinitely often. This proves necessity in (b).

**Escape at every sufficiently large order.** The scans support the report's distinction between the original signed assertion and the corrected absolute one. Orders one and three share a root. The printed comparison on p. 647 points in the direction that cannot transfer the needed lower bound. I checked the reviewer's separate proof for each fixed $\alpha=a/q$ with odd $q$.

- The cosine factor stays bounded away from zero. For $k$ distinct prime divisors of $2n$, the factorial bound implies $k=o(\log n)$ and $(k+1)2^k=o(n^{1/4})$. Thus the inclusion-exclusion error leaves at least $H/(2(k+1))$ primitive numerators in each indicated band of length $H$. Summing their weights gives $M_n\gg_\alpha\log n/(k+1)\to\infty$ over all orders, also at either endpoint.
- A primitive center misses every earlier grid by at least $1/(2nj)$ for row $j<n$. For two orders $d\le n$, the separation is at least $1/(8q^2d^3)$ when $n\le4q^2d^2$. Otherwise odd parity keeps the earlier center at least $1/(2qd)$ from $\alpha$ while the later one is within $1/(4qd)$. Both gaps exceed the sum of radii.
- The disjoint supports give uniform tail norm at most $\sup_{n>N}M_n^{-1/2}$. Future tents vanish on the current grid. Choosing the common sign after evaluating earlier tents gives magnitude at least $\sqrt{M_n}$ on that row. This proves absolute escape throughout the sequence.

## Scope and limits

Reflection permutes the roots and handles even numerators, including zero. Odd-over-odd points retain odd reduced denominator. Thus every closed set occurs at each fixed point in the Formulation, with the function allowed to depend on the point and the set. The broader universal readings are **refuted-as-stated** for the reasons given in the report. Zero is a node in every odd row, ruling out the empty set there. The points with a finite cluster value include a dense set, so they cannot form a proper closed subset. Forcing the actual function value on that dense set would make a continuous function with common cluster set $\{-1,1\}$ constant, a contradiction.

This grade covers the note's mathematical deductions and the external results at the strength used. The historical proofs were checked only to the extent of the supplied pages. Signed escape, a simultaneous escape witness, historical intent, priority, posting details and function-space interpretations remain outside this grade. The review does not attribute its independent proofs to the sources. This private grade asserts no native tier or durable filing status.
