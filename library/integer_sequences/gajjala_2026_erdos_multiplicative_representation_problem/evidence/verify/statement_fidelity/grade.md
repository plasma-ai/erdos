---
name: integer_sequences/gajjala_2026_erdos_multiplicative_representation_problem/evidence/verify/statement_fidelity/grade
title: "Problem 796 — Grade of the Lean statement review"
desc: |
  Grade of statement fidelity for Problem 796.
created: 2026-12-22T04:53:58Z
updated: 2026-12-22T04:53:58Z
---

# Problem 796 — Grade of the Lean statement review

***

**PASS.** The selected statement gives the full affirmative answer to the
current problem and agrees with the proposed result in full. The review
correctly limits its finding to the existence and asymptotic expansion in
the broader claim excerpt.

## Record and independence

The independent grader (GPT-6) examined the adjacent `report.md` on
2026-12-22 at 04:31 UTC under items 5 and 7 of “A separate Lean
formalization” in `docs/verification.md`. The report is dated 2026-12-22
04:30 UTC. The subject was frozen at 2026-12-22 04:24:08 UTC.

I worked in a fresh context, separate from the reviewer and all authors of
the statement file, result and proof. I read only the supplied subject,
guide, report, challenge, selection, notice and license. The reviewer
(GPT-6) records a separate fresh context, no authorship, the actual reads
of the unchanged packet and no excluded exposure. The supplied material
gives no indication of a conflict or contamination. The report identifies
the subject and conventions, restates the quantifiers, checks the relevant
failure modes, derives the equivalences and preserves its attempted
counterexamples. It assumes ordinary Mathlib semantics. No ledger premise
or computational verification is needed for this comparison.

## Subject and independent checks

Paths below for the proposed result and comparison files are relative to
`library/integer_sequences/gajjala_2026_erdos_multiplicative_representation_problem/`.
I compared `erdos_problem_796.md` as supplied and the excerpts from
`wiki/problems/integer_sequences/E0796/_index.md` (lines 25–35, 38–39,
48–52) and `wiki/problems/integer_sequences/E0796/claims/2026_07_15_gajjala.md`
(lines 38–48).

- **Selection.** `evidence/assets/comparator/comparator.json` pairs
  `Challenge` with `Erdos796.FullProof` and selects only
  `Erdos796.erdosProblem796`, with no separate definition targets.
  `evidence/assets/comparator/Challenge.lean` imports only Mathlib.
  Lines 44–48 give the unconditional proposition `ErdosProblem796`,
  existentially binding one real $c$ around `HasSecondOrderConstant c`.
- **Extremum.** In lines 18–28, `positiveIcc` is the inclusive interval
  $[1,n]$, empty at $n=0$.
  `strictProductRepCount` counts exactly one increasing ordering of each
  distinct pair with the specified product. The diagonal never survives.
  I checked the report's 15 pairs at $n=36$. Only $36$ occurs three
  times, and all three pairs count despite the square product.
  `Admissible` requires containment and at most two representations
  for every natural $m$, exactly the $k=3$ condition. Positive factors
  make other values of $m$ irrelevant. Products above $n$ matter. At
  $n=12$, the set $\{2,3,4,6,8,12\}$ passes the test up to $12$ but
  fails at $24=2\cdot12=3\cdot8=4\cdot6$. The definition catches this.
  `g3` takes the supremum of cardinalities over the filtered powerset.
  This finite family contains the empty set, so the supremum is an
  attained maximum, including at $n=0$.
- **Limit.** In lines 32–42, for $n\ge2$, `secondOrderScale` is
  $S=n/\log n>0$ and `leadingTerm` is $L=S\log\log n$, with natural
  logarithms. Real casts precede subtraction and division. The limit
  requires $|g_3(n)-L-cS|<\varepsilon S$ for every $\varepsilon>0$
  and every natural $n$ beyond a threshold depending on $\varepsilon$
  and the fixed $c$. Equivalently $(g_3(n)-L)/S-c=o(1)$, in both
  directions. Values at $0,1$ cannot affect this positive-integer tail.
  The historical scale $S/\log n$ instead requires convergence of
  $((g_3(n)-L)/S)\log n$. The report's $1/\sqrt{\log n}$ example
  correctly separates the rate requirements.
- **Constants.** The selected statement gives no interval from $1$ to
  $15$, identification $c=1+M+\Gamma$, definition via compatible
  cofactors, or bounds $4/15\le\Gamma<13$ and $M<933/1000$. The
  reported conditional upper estimate $c<14.933$ is correct. The
  displayed upper bound on $M$ supplies no lower estimate. The report's
  rounded comparison sequence lies in $[0,n]$ eventually and has
  normalized limit $16$ since rounding costs at most $1/S\to0$.
  This tests the normalization and size bounds alone. It leaves the
  actual value of the extremal limit open in this review.

The grade concerns statement fidelity alone. The challenge has a proof
placeholder. I did not inspect the external modules, check the reported
Lean 4.30.0 environment, assess any proof, verify elaboration, compare
compiled definitions or types, audit axioms, or run replay. The historical
and README attributions were read only in the supplied excerpts. This
grade confers no tier.
