---
name: divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/evidence/verify/statement_fidelity/report
title: "Problem 18 · Independent statement fidelity review"
desc: |
  Review for Problem 18. The review finds that either bound answers all three
  parts of Problem 18 under the convention that each target may use a
  different set of divisors. For parts (a) and (c) the first target gives the
  strict fourth powers. The second gives strict sixth powers.
created: 2026-12-22T04:11:13Z
updated: 2026-12-22T04:11:13Z
---

# Problem 18 · Independent statement fidelity review

***

## Subject and independence

The independent reviewer (GPT-6) examined the frozen text of 2026-12-22
03:53:26 UTC on 2026-12-22 UTC in a fresh context, with no role in authorship
or construction. The question is whether each selected Lean type matches
its quantitative result and entails all three parts of Problem 18 under the
per-target convention. The derivations below are mathematical. No computation
is needed.

The allowed and actual reading was the unchanged extraction of the following
material, including the locators in its subject sheet and the accompanying
license. There was no outside search, author discussion, prior review or other
excluded exposure.

- The comparison files are `evidence/assets/comparator/Challenge.lean` and
  `evidence/assets/comparator/comparator.json` relative to the formalization
  card. The result pages are
  `library/divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/theorem_1_1.md`
  lines 20–26 and `erdos18_alpha5.md` lines 18–20 in the same directory.
- `wiki/problems/divisors/E0018/_index.md` lines 28–38 and 94–95 give the
  question and convention. `wiki/problems/divisors/E0018/claims/2026_11_26_vinnor.md`
  lines 30–32 supply the first quantitative claim, with scope specified from
  lines 32–36 and 38–40. I read these as supplied excerpts and scope instructions,
  without the rest of the pages. The review rules are `docs/verification.md`,
  especially “A separate Lean formalization” items 5 and 7.
- The extraction attributes the headers to `vinnor/erdos-18` at
  `92de2ab5d5025fc5bb20edaa04705f958e517d11`,
  `erdos18_lean/Erdos18/PrimeFieldMain.lean` lines 894–898 and
  `erdos18_lean/Erdos18/MainTheorem.lean` lines 1259–1262 respectively.
  Those source files were outside the reading set.

## Restatement and clause checks

`comparator.json` lines 2–13 select module `Challenge` against
`Erdos18.PrimeFieldMain`, name exactly the two declarations below, list no
separate definition targets and permit `propext`, `Quot.sound` and
`Classical.choice`. `Challenge.lean` lines 10–16 import Mathlib's log,
natural factorial and finite sum modules and open namespaces. There is no
local definition of practical numbers, $h$, divisors, or the analytic bounds.

Both types say that one real constant $C$ works for every integer $n\ge2$
and every integer $1\le t\le n!$. For each such pair a finite set $S$ exists
whose elements are positive divisors of $n!$, whose sum is $t$, and whose
cardinality is at most the indicated real bound. The constants in the two
types may differ.

| Declaration in `Challenge.lean` | Real upper bound | Finding |
| --- | --- | --- |
| `Erdos18.erdos18_alpha3_loglog1`, lines 18–22 | $C(\log n)^3\log\log(n+16)$ | Matches Theorem 1.1 and the claim, including positivity as derived below. |
| `Erdos18.erdos18_alpha5`, lines 25–28 | $C(\log n)^5$ | Matches the second result page exactly. |

- Lines 19 and 26 put $C$ before both natural-number variables and put
  the witness after both inclusive range tests. All allowed integers are
  natural. `n.factorial` and `Nat.factorial n` denote the same number.
  Neither type assumes practicality.
- Lines 20–21 and 27–28 require divisibility in the direction $d\mid n!$
  and strict positivity for every member. A `Finset ℕ` excludes repeats.
  `S.sum id` adds the members themselves in the naturals, exactly once each.
  Every set of positive divisors is already finite, since $n!>0$.
- Lines 22 and 28 cast the count to a real. `Real.log` takes the natural
  logarithm of the real value of $n$. In line 22 the addition of 16 is
  inside both logarithms and only the first factor $\log n$ is cubed.
  Line 28 raises $\log n$ to the fifth power. Both inequalities allow equality.

## Weakest steps and strongest attacks

**1. The sign of the constant.** The first page asks for $C>0$, while
neither Lean binder restricts the sign. Test $n=2,t=1$. The sum forces the
singleton $\{1\}$. Hence $1\le C(\log 2)^3\log\log 18$ in the first type
and $1\le C(\log 2)^5$ in the second. Both multipliers are positive since
$2>1$ and $18>e$. Thus every witness in either type is positive. This
resolves the strongest apparent discrepancy with Theorem 1.1. Conversely
any positive witness in that page supplies a real witness.

**2. Which sets may depend on the target?** A single set of $k$ divisors
covering all targets by subset sums would require $2^k\ge n!+1$, counting
zero. Since $n!\ge2^{n-1}$, that would require $k>n-1$, incompatible with
either polylogarithmic bound for large $n$. This is a genuine alternative
reading of a common supply of divisors. The specified convention explicitly
chooses a fresh set for each target, as do lines 19–20 and 26–27.

For fixed $m=n!$ and $t$, a set with $t$ among its subset sums contains a
representing subset no larger than itself. A representing set has $t$ as its
full subset sum. The two minima therefore agree. Either header supplies
representations for the entire range, proving practicality and ensuring all
these minima exist. Their maximum is the least number that always suffices.
The target $m$ costs one divisor, $\{m\}$, and $1<m$ already costs one for
every $n\ge2$. Adding $m$ leaves the maximum unchanged. “Suffice” means
at most that many. An exact common length would fail already at $m=6$,
where 1 requires one divisor and 4 needs two. Thus each header bounds
$h(n!)$ under both stated endpoint conventions.

**3. Strict inequalities and the scale in part (a).** Put $L=\log n$ and
$H=\log\log(n!)$. A lower bound for $H$ is essential when transferring
an upper bound to part (a). From $2^{n-1}\le n!\le n^n$ we get

$$
L+\log((1-1/n)\log 2)\le H\le L+\log L.
$$

Consequently $H/L\to1$ and both are eventually positive. For $n\ge16$,
$0<\log\log(n+16)\le\log(2L)$, so $\log\log(n+16)/L\to0$.
The first bound divided by $L^4$ tends to zero. The second divided by
$L^6$ tends to zero since the ratio is $C/L$. Replacing $L$ by $H$ in
either denominator preserves the zero limit. Thus each ratio is eventually
strictly below one, with thresholds allowed to depend on its absolute $C$.

| Part | `erdos18_alpha3_loglog1` | `erdos18_alpha5` |
| --- | --- | --- |
| (a) Infinitely many practical $m$ | $h(m)<(\log\log m)^4$ for every sufficiently large factorial $m=n!$. | $h(m)<(\log\log m)^6$ for every sufficiently large factorial. |
| (b) Subpolynomial factorial bound | $h(n!)<n^\varepsilon$ eventually for every $\varepsilon>0$ via exponent 4. | The same assertion via exponent 6. |
| (c) Polylogarithmic factorial bound | $h(n!)<(\log n)^4$ eventually. | $h(n!)<(\log n)^6$ eventually. |

The factorials are strictly increasing from $n=2$, giving infinitely many
distinct witnesses in (a). For (b), either fixed power $L^k$ satisfies
$k\log L<\varepsilon L$ eventually. Even the literal strict form holds with
exponent $\log(h(n!)+1)/L\to0$. The fifth-power estimate alone gives no
fourth-power improvement by this comparison. Its ratio to $L^4$ is $CL$.
None of the strict asymptotic conclusions requires a strict bound at $n=2$.

## Checklist and premises

These findings apply separately to each header.

- **Quantifiers and scope.** Both cover all admissible inputs. Only the
  consequences use eventual bounds. There are no density exceptions.
- **Circularity.** Neither header presupposes a representation or a bound on
  $h$. The deductions use no induction or termination assumption.
- **Model and conventions.** The per-target minima agree by the two inclusions
  above. No relaxed or averaged model enters.
- **Finite or statistical overreach.** None. The single small input forces a
  necessary sign. No extrapolation, sampling or probabilistic step enters.
- **Uniformity.** Each fixed $C$ works for every $n,t$. The threshold in (b)
  can also depend on $\varepsilon$.
- **Extrema.** All target minima and the finite maximum exist in divisor counts.
  Neither result asserts optimality of its exponent.
- **Consequences and composition.** Each column follows from its own header.
  The two deductions use no other target, local claim or unverified inventory
  property. The result pages serve only as statements for comparison.
- **Computation and reproduction.** Inapplicable. No numerical enclosures,
  harnesses, cached results, gate outcomes or rerun claims support the audit.
- **Source and verdict fidelity.** Both types match the quoted result pages.
  The consequence checks use the supplied scope. No earlier ruling is invoked.

## Verdict and limits

**Refutation-failed on statement fidelity for both targets.** Each independently
gives a full affirmative answer to (a), (b) and (c) under the supplied
convention. The first also gives both specified strict fourth-power bounds.
These implications are mathematical deductions from the types.

This review assumes the ordinary semantics of the named Mathlib operations.
The challenge has placeholder proofs at lines 23 and 29. I did not inspect
proofs, elaborate the files, check imports in the solution module, or verify
the toolchain, source correspondence, axioms or replay. The configuration
alone cannot establish those facts. This verdict covers only the frozen
statements and their scope. It assigns no grade or tier.
