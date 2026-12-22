---
name: integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/evidence/verify/lemma_6/grade
title: "Problem 455, Lemma 6 — focused grade"
desc: |
  PASS for the focused review of Lemma 6 with the substituted
  nonvanishing theorem, up to the end of the lemma.
created: 2026-12-22T05:43:51Z
updated: 2026-12-22T05:43:51Z
---

# Problem 455, Lemma 6 — focused grade

***

**PASS.** The verdict **refutation-failed** in `review.md` is warranted
for the deduction from the assigned nonvanishing statement. I found no
missing hypothesis, change of object or unsupported estimate.

**Graded 2026-12-22 05:12:24 UTC.** I am the independent grader (GPT-6),
distinct from the author and the independent reviewer (GPT-6). I had a fresh
context and no role in preparing the proof, extraction or report. My
reading was limited to `docs/verification.md`,
`../../assets/lemma_6/subject.md`, `lemma.pdf` and `review.md` in
this packet. The report is dated 2026-12-22 05:10:29 UTC. The subject,
frozen 2026-12-22 05:07:24 UTC, is the statement and complete proof of
Lemma 6 in §4.1, p. 9 of `Erdos455.pdf`, 17 December 2026 edition, with
the single replacement at [5, Theorem 1.1] specified in
`../../assets/lemma_6/subject.md`.

## Contract and evidence

The reviewer records separation from authorship, the unchanged input set,
the allowed and actual reading, and no excluded exposure. I see no contrary
evidence or advocacy in the assignment. The restatement preserves the
prime interval, Legendre convention and eventual bound for each fixed
$C>0$ simultaneously for all nonsquare integers $|\Delta|\le N^C$.
The report addresses each audit item, derives the three vulnerable steps
and tests imprimitive characters and the worst permitted modulus. Its
example $\Delta=-15^2$ correctly distinguishes the two omitted Euler
factors at 3 and 5. The proof treats the entire family independently of
that example. No native claim, finite certificate or rerun is required.

## Independent checks

1. **Exact character.** Zero is excluded. Put $Q=4|\Delta|$ and write
   $\Delta=(-1)^a2^b u$ with $u>0$ odd. On units, reciprocity factors
   $(4\Delta/n)$ into $(n/u)$, the sign modulo 4 to the power
   $a+(u-1)/2$, and the supplementary sign for 2 to the power $b$.
   The last needs modulus 8 only if $8\mid Q$. If $u$ is nonsquare,
   varying just the coordinate at an odd prime of odd multiplicity from
   1 to a nonsquare changes the character sign by the Chinese remainder
   theorem. If $u$ is square then $u\equiv1\bmod 4$. On the 2-part,
   5 detects odd $b$, and when $b$ is even, nonsquareness forces
   $a=1$ and 3 detects that sign. These choices lift to units with all
   other coordinates 1. Thus the character is nonprincipal at the actual
   modulus. Its zero extension retains all common prime factors with
   $\Delta$, and 4 is a square at every odd prime.

2. **Premise and application.** I compared the supplied original-release
   reading (20 November 2026, `src/Main.lean`,
   `LFunction_ne_zero_of_half_lt_re`, and `src/Statements.lean`,
   `DirichletLNonvanishingRightOfHalf`) with the expanded challenge
   statement, item 3 of 27 November 2026. The positive modulus $Q$
   satisfies `NeZero`. This character takes complex values and satisfies
   $\chi\ne1$, so the disjunction holds even at $s=1$. The quantifier
   over complex $s$ with $\Re s>1/2$ covers the entire disk
   $|s-2|<9/8$, including nonreal points. A real-zero exclusion alone
   would fail this test. There is no primitivity requirement. The supplied
   Mathlib v4.33.1 `DirichletContinuation.lean` facts
   `differentiableAt_LFunction` and `LFunction_eq_LSeries` give holomorphy
   for this character and the correct series on $\Re s>1$. Consequently
   integrating $F'/F$ on the disk with the Euler logarithm at 2 fixes
   one branch for $F=L(s,\chi)$. The intersection with $\Re s>1$
   is convex, so the difference from the Euler logarithm, valued in
   $2\pi i\mathbb Z$, vanishes throughout it.

3. **Uniformity.** Multiplication by a negative-character unit makes
   each period sum its own negative. The partial sums are bounded by
   $Q$. Summation by parts therefore gives a holomorphic integral for
   $\Re s>0$, equal by continuation to $F$. On radius 1.10 its
   magnitude is at most $3.10 Q/0.90$. The real part of the logarithm
   is bounded above by $\log Q+O(1)$, and the center value has modulus
   at most $\log 2$. Borel–Carathéodory costs a factor 42 to radius
   1.05. This gives $O_C(M)$ since $M=\log N$. For $L=\log M>20$
   the inner radius $1-1/L$ gives a bound $\log(1+L)$ by the Euler
   series. The outer weight at $1+1/L$ in three circles is at most
   $2/((L-1)\log 1.05)$, hence $M^\theta$ is bounded independently
   of $\Delta$ and $N$. Cauchy on radius $1/(2L)$ along the
   segment from $1+L^{-23}$ to $1+L^{-3}$ uses only this interpolated
   disk. Multiplying its derivative bound by the segment length gives
   $O_C(L^{-2}\log L)$.

4. **Endpoint signs and cutoff.** At $\delta=L^{-23}<\epsilon=L^{-3}$
   the zeta logarithms in that order differ by
   $\log(\epsilon/\delta)+O(\epsilon)=20\log L+O(\epsilon)$ by integral
   comparison. Absolute convergence allows subtraction. Each power
   coefficient $(1+\chi(p)^k)/k$ is nonnegative, and all $k\ge2$
   cost at most $2\sum_{n\ge2}1/(n(n-1))=2$. The first powers at
   $p\le y$ cost at most $2\epsilon\log y(1+\log y)=O(L^{-1})$
   since $\log y=100L$. At $p>z$ the cost is at most
   $2z^{-1-\delta}+2z^{-\delta}/\delta=o(1)$ since $\log z=L^{24}$.
   The first term allows for rounding at the cutoff. In the remaining
   interval $y<p\le z$, dropping $p^{-\delta}-p^{-\epsilon}\in[0,1]$
   can only increase the sum. This yields the claimed lower bound with
   numerator 1 even at the odd primes dividing $\Delta$.

## Limits

I checked the replacement and its analytic interface at supplied statement
depth only. The identification of the expanded proposition with the named
definition is an explicit assumption. The two headers alone do not prove
that identification. I did not inspect the upstream files, verify the
external proof or perform a formal check. The original [5], Lemma 7 and
the solution of Problem 455 are outside this judgment.
