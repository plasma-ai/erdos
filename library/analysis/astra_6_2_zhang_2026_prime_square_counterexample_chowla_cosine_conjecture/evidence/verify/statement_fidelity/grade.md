---
name: analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture/evidence/verify/statement_fidelity/grade
title: "Problem 510 · Grade of the cosine-sum statement review"
desc: |
  Grade for Problem 510. Both qualitative disproofs follow. The targets do not
  certify all the numerical estimates in the paper.
created: 2026-12-22T02:33:45Z
updated: 2026-12-22T02:33:45Z
---

# Problem 510 · Grade of the cosine-sum statement review

***

**PASS** for the [statement-fidelity report](report.md). Its
**refutation-failed** verdict is warranted for the two qualitative
matches. Either target suffices for a negative answer to both versions
of Problem 510. I uphold **refuted-as-stated** only for identifying
the qualitative target with the full quantitative result `theorem_1`.
The report leaves the truth of that result open.

## Subject and independence

I graded the report on 2026-12-22 at 02:30 UTC as an independent
mathematical grader (GPT-6), distinct from the author and the independent
reviewer (GPT-6). I worked in a fresh, isolated context and took no part
in producing the subject or report. The reviewer records a separate
fresh context, the allowed reading and the exclusions. I find no
indication of a conflict of roles or excluded input.

The allowed and actual reading was the supplied `verification.md`,
`subject.md`, `Challenge.lean` and `report.md` for each of Problems 132,
509 and 510. The subject here is the Problem 510 report and the
2026-12-22 02:23 UTC freeze, registry PALOMAR-2026-11-26-000032-v1,
archive member `Challenge.lean` lines 27–51, both Statements, Claim,
`erdos_510` and `theorem_1`. No other problem, prior ruling, proof,
build or external text supplies a premise.

## Checks on the report

- **`Erdos510.erdos_510`.** With the real angle in the supplied
  formulation, the denied assertion fixes a single positive constant
  and an eventual size threshold. The angle comes after the set.
  Thus for every $c>0$ and cutoff $M$ there must be some $N\ge M$
  and some $N$-element set $A$ of naturals omitting zero for which
  $\sum_{a\in A}\cos(a\theta)\ge-c\sqrt N$ for every real $\theta$.
  This agrees with the named result. The weak lower bound allows
  equality, and the bad sizes need only be unbounded.
- **`cosine_counterexample`.** The second declaration directly
  matches the Claim. To get its strict bound from the first target,
  take $c=\varepsilon/2$ and replace $M$ by $\max(M,1)$. This gives
  a positive margin $(\varepsilon/2)\sqrt N$ even when the initial
  cutoff is zero. Attaching or forgetting the positivity proof changes
  neither the frequencies nor their number. Substituting
  $\theta=2\pi t$ preserves the sum. Conversely, given a proposed
  constant and cutoff, use the second target with $\varepsilon=c$
  at that cutoff and take $t=\theta/(2\pi)$ for any proposed angle.
  This contradicts the required strict upper bound.
- **Scope of the questions.** Positive integers embed in the integers
  preserving cardinality and the sum. A constant working for all
  integer sets would have to work on this subclass. The arbitrarily
  large counterexamples defeat even an eventual assertion and avoid
  dependence on whether empty sets were intended.
- **Quantitative result.** Integer frequencies give period one, so a
  minimum on a compact period is equivalent to a uniform pointwise
  lower bound. Assuming the manuscript result, first fix a sufficiently
  large $T$ with $C\log T/\sqrt T<\varepsilon$. Then its arbitrarily
  large prime squares and positive absolute lower size constant
  $c_1$ give $|A|\ge c_1P/T\ge\max(M,1)$. This yields the strict
  qualitative conclusion. Neither target specifies the prime squares,
  the support interval, the two size bounds or the rate.
- **Attempted converse.** At fixed $T$ a witness of size $m$ satisfying
  the quantitative lower size bound must have $P\le mT/c_1$. Hence its
  largest frequency is at most $\lceil mT^3/c_1\rceil$. Multiplying
  every frequency of a nonempty qualitative witness by an integer
  larger than this preserves its size and replaces $t$ by a multiple
  of $t$ in an all-real bound. It violates that support restriction
  for every eligible $P$. The report correctly uses this to distinguish
  witness requirements. It does not exclude a different construction
  of quantitative witnesses.

The review handles the strictness issue, the order of quantifiers and
the limits of the manuscript comparison. I assessed the supplied source
statements with the indicated real-angle convention. I did not inspect
elaborated terms, proof bodies, replay evidence or the manuscript itself.
This grade concerns statement fidelity only and confers no tier.
