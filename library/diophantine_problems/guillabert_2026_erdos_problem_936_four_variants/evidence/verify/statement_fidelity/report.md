---
name: diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/evidence/verify/statement_fidelity/report
title: "Problem 936 — Statement fidelity of the four powerful-number questions"
desc: |
  Review for Problem 936. The four statements have separate exceptional sets.
  Their finite union suffices.
created: 2026-12-22T02:39:24Z
updated: 2026-12-22T02:39:24Z
---

# Problem 936 — Statement fidelity of the four powerful-number questions

***

## Subject and independence

Independent mathematical statement reviewer (GPT-6). The subject was frozen
2026-12-22 at 02:23 UTC and examined on 2026-12-22 beginning at 02:24 UTC.
I tried to refute the fidelity and sufficiency of all four declarations in
registry `PALOMAR-2026-12-15-000038-v1`, archive member `Challenge.lean`,
against the supplied Statement, Claim and `erdos_936` result section. The
question concerns finitely many indices for each sequence, with a powerful
number understood to have every prime divisor present to at least the second
power.

I worked in a fresh review context, with no role in authorship, collaboration
or prior use of the results. The allowed and actual reading was
`verification.md`, `subject.md` and `Challenge.lean` for each of Problems
725, 935 and 936. Only the Problem 936 text supplies mathematical inputs
here. I used the supplied frozen text unchanged. No prior judgments, author
discussions, proof files, outside searches or other substantive
communications entered the review.

## Restatement and target mapping

For each row independently there is a natural $N$ such that for every natural
$n\ge N$ some prime $p$ satisfies $p\mid a(n)$ and $p^2\nmid a(n)$.
The prime may depend on the row and on $n$. Each declaration has prefix
`Erdos936.erdos_936.variants.` in `Challenge.lean`.

| Declaration suffix | Lines | $a(n)$ | Test of the reading |
| --- | --- | --- | --- |
| `two_pow_add_one` | 44–45 | $2^n+1$ | At $n=3$ the term is $9$, a powerful number. |
| `two_pow_sub_one` | 49–50 | $2^n-1$ | At $n=3$ the term is $7$, with witness $7$. |
| `factorial_add_one` | 54–55 | $n!+1$ | At $n=4$ the term is $25$, a powerful number. |
| `factorial_sub_one` | 59–60 | $n!-1$ | At $n=4$ the term is $23$, with witness $23$. |

The examples distinguish the signs and show why a conclusion about all
indices would be too strong.

## Weakest steps

1. **The four sequence arguments.** `Erdos936.EventuallyNotPowerful`
   (line 41) takes a function from naturals to naturals. The placeholder
   supplies the exponent in the first pair and the argument of the
   factorial in the second. The addition or subtraction of one occurs after
   the power or factorial. For example, $2^{3-1}=4$ and $(4-1)! = 6$
   would give different terms in the subtraction rows. Both $2^n$ and
   $n!$ are at least one for every natural $n$, so subtraction never
   truncates a negative value.

2. **Prime multiplicity.** `Nat.Full` (line 23) quantifies over the set of
   prime factors of the input. `Nat.Powerful` (line 30) fixes the first
   argument, the exponent, at two. For $m>0$ the set consists exactly of
   the primes dividing $m$. Negating the universal condition therefore
   yields a prime divisor $p$ with $p^2\nmid m$. Since the exponent is a
   positive integer less than two, it is exactly one. Conversely any such
   prime violates the condition. This also distinguishes nonpowerfulness
   from squarefreeness. For instance $12$ has the witness $3$ despite
   being divisible by $4$.

3. **Finiteness of indices.** The predicate at line 41 requires the
   negation of powerfulness for every $n$ on some tail of the natural
   numbers. The exceptional indices are then contained in
   $\{0,\ldots,N-1\}$, interpreted as empty when $N=0$. Conversely, for a
   finite nonempty exceptional set take one more than its largest index,
   and for the empty set take zero. This equivalence counts indices even
   if values repeat. Neither growth nor injectivity is needed.

## Strongest attack

A change in the order of the prime witness and the tail quantifier would
break the statement. In either factorial sequence a proposed fixed prime
$p$ fails for every $n\ge p$, since $p\mid n!$ implies $n!\pm1$ is
nonzero modulo $p$. In the actual type, the negation of `Powerful` is
inside the predicate evaluated at each index. The witness therefore comes
after the index and can change with it. The same scope holds for the power
sequences.

I also tried to separate the four eventual conclusions from the simultaneous
reading of the problem. If only one sign at each index had to be
nonpowerful, infinitely many powerful terms of an individual sequence could
escape. Here each row is required separately. The maximum of the four
thresholds works for all four rows, with separate witnesses. Equivalently,
the indices at which **any** term is powerful form a finite union of finite
sets. A common threshold gives each individual threshold in return.

The initial values do not undermine this reasoning. The subtraction
sequences can give zero at $n=0$ and, for factorials, also at $n=1$.
At one the prime-factor set is empty, so powerfulness holds vacuously.
For zero the prime-factor convention is immaterial. All four terms exceed
one for $n\ge3$. Intersecting any tail with this range leaves a tail and
removes at most three indices.

## Checklist

- **Quantifiers and scope — sound.** Every sufficiently large index in
  each row has a witness. Neither arbitrarily many good indices nor a
  density-one set would suffice. Starting at one changes only the finite
  initial segment.
- **Circularity — absent in the comparison.** The divisibility and finite
  set equivalences assume no assertion about the four exceptional sets.
  There is no induction or termination premise.
- **Model and convention changes — sound.** The functions, signs, prime
  factor set and exponent implement the problem on the positive tail.
  No relaxed or averaged system enters.
- **Finite and statistical overreach — absent.** The examples discriminate
  readings of the expressions. No universal assertion is inferred from them.
- **Uniformity — sound.** A maximum suffices for the four thresholds.
  There is no common-prime requirement or effective bound on the thresholds.
- **Extremal conclusions — no sharp cutoff claimed.** The maximum used for
  a nonempty finite exception set exists. The empty case is separate.
- **Consequences and composition — sound.** Each declaration gives its
  corresponding row of the result section. The finite union argument
  supplies the full affirmative answer even under a common-tail reading.
- **Computation — inapplicable.** Only direct arithmetic examples and
  logical deductions are used. There are no numeric certificates, test
  programs or failure thresholds.
- **Reproduction — inapplicable.** No rerun, cached success or computation
  claim is used.
- **Source and verdict fidelity — confined to the supplied text.** All
  four target names and the corresponding formulas match the extracted
  result. No earlier ruling is used or interpreted.

## Premises and limits

The comparison assumes standard natural arithmetic, the meaning of the
prime-factor set for positive integers and eventuality at natural infinity.
No local claim, external theorem or sibling review is consumed as an
established premise. No dependency standing or acceptance order is required.
I checked only the supplied statements. The result section attributes them
to version 2 of `Solution.lean`, lines 27–51. That file, the sources
mentioned in the header, imported modules, build configuration, proofs and
replay results were outside the read set. I do not certify that attribution,
verbatim copying or correspondence of a proof with these types.

## Verdict

**refutation-failed** for each of `two_pow_add_one`, `two_pow_sub_one`,
`factorial_add_one` and `factorial_sub_one` in the namespace given above.
Together the four target statements cover the full claim and Problem 936.
