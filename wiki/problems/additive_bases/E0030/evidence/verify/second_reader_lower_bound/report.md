---
name: problems/additive_bases/E0030/evidence/verify/second_reader_lower_bound/report
title: "Second reader's report on the explicit lower bound for Sidon sets"
desc: |
  The report of 2026-12-05 of a second reader on the derivation of
  h(N) >= sqrt(N+1) - (11/25)(N+1)^(1/4) log(N+1) for N >= 120: verdict
  repaired, the statement holding as written with the Riemann hypothesis
  taken as given.
created: 2026-12-05T03:53:20Z
updated: 2026-12-05T03:53:20Z
---

***

VERDICT: REPAIRED

The statement holds exactly as written, given the Riemann hypothesis for the
zeta function, which this report takes as given as the entry asks. One step
of the derivation needs a repair: step 2 prints a wrong decimal. The reason
the entry gives for input (I2) also needs a short fix (finding 3). Neither
change touches the statement.

Read: the entry put to the reader
(`../../assets/second_reader_lower_bound/entry.md.txt`); the arXiv v2 PDF of Carneiro, Milinovich and
Soundararajan (pp. 5, 6, 21--26, as text and as page images); the corpus pages
`library/primes/carneiro_et_al_2017_fourier_optimization_prime_gaps/theorem_5.md`,
the text of O'Bryant's survey, of which no file is held here
(in the copy read, Definitions 1--3 at lines 75--83, §3.3 at lines 157--185, the annotation of
[6] at lines 550--552), and `wiki/problems/additive_bases/E0030/_index.md`.

Programs, in `util/` (their output files, named below, are not held):
`check_small.py` (exact decimal arithmetic,
exact h(N), Bose sets; output `check_small.out`) and `check_gaps.c` (prime
sieve to 10^11; outputs `check_gaps.out` for 10^10 and `check_gaps_1e11.out`
for 10^11). Build with `cc -O2 -o check_gaps check_gaps.c -lm`. Run
`python3 -I check_small.py`, and `./check_gaps 100000000000 4000000000`.

## Findings

1. **What is claimed (entry, "Statement").** The statement is precise as
   written. With the entry's definitions (a Sidon set has distinct sums a+b
   for a ≤ b; h(N) is the largest size of one in {1,…,N}; log is natural) it
   reads: assume the Riemann hypothesis for ζ; then for every integer
   N ≥ 120,
   h(N) ≥ x_N, where x_N := √(N+1) − (11/25)(N+1)^{1/4} log(N+1).
   The derivation proves slightly more. The largest prime p ≤ √(N+1)
   satisfies p ≥ x_N. Bose's set for that p is a Sidon set of p integers
   inside {1,…,N}. Because h(N) is an integer, h(N) ≥ ⌈x_N⌉. The derivation
   supports nothing weaker than the statement and needs no further
   hypothesis.

2. **Input (I1) is quoted correctly (entry, "Inputs"; PDF p. 5, §1.2
   "Bounds for prime gaps on RH").** The PDF prints: "Theorem 5. Assume the
   Riemann hypothesis. Then, for x ≥ 4, there is always a prime number in the
   interval [x, x + (22/25)√x log x]." This matches the entry and
   `theorem_5.md`. The PDF is arXiv:1708.04122v2, 14 Sep 2018. I checked each
   hypothesis against the entry's use:
   - The only printed hypothesis is the Riemann hypothesis for ζ (the zeros in
     Lemma 7 and §6.1 are zeros of ζ).
   - The range is x ≥ 4 with no further condition.
   - x is real. In the proof (pp. 22--23, using (5.6)), a and Δ are fitted to
     the interval [x, x + c√x log x] for the given x, and nothing requires x
     to be an integer.
   - The interval is closed. The proof (p. 23) assumes there is no prime in
     the closed interval [x, x + c√x log x] and reaches a contradiction for
     c = 1/J(F) < 22/25 (p. 26, (6.11)).
   - The logarithm is natural. On p. 26 the proof uses
     log((log 2/4)·log(4·10^18)) ≥ 2. The left side is 2.0045 with natural
     logs and 0.146 with base-10 logs.

   The theorem also rests on a computation, not only on RH. For
   4 ≤ x ≤ 4·10^18 the paper takes it from (1.15): Oliveira e Silva, Herzog
   and Pardi computed p_{n+1} − p_n < log² p_n for all primes
   11 ≤ p_n ≤ 4·10^18. The paper says (1.15) "plainly implies" the theorem
   in that range, and I checked that it does:

   - For 11 ≤ x ≤ 4·10^18, let p_n be the largest prime ≤ x. Then
     p_{n+1} < x + log² x, and log x < (22/25)√x for every x > 1, because
     (22/25)√x/log x has its minimum 1.196 at x = e².
   - For 4 ≤ x < 11, the primes 5, 7 and 11 lie in the intervals: at x = 4
     the interval reaches 6.44, just above 5 it reaches 8.17, and just above
     7 it reaches 11.53.

3. **Input (I2) is correct, but the entry's one-line reason uses a form the
   cited survey does not print (entry, "Inputs" (I2); survey lines 75--83,
   157--185, 552).** The survey sets [n] = {1,…,n} (line 79) and defines
   Bose_h(q,θ,k) = {a ∈ [q^h − 1] : θ^a − kθ ∈ F_q}. It says that
   Bose_h(q,θ,1) is B_h (mod q^h − 1).
   - **Size.** The set has exactly q elements. θ generates F_{q²}^*, so θ is
     not in F_q. The q elements of θ + F_q are therefore distinct and nonzero,
     and each equals θ^a for exactly one a in [q² − 1]. The survey prints the
     size in its annotation of [6] (line 552): "for p a prime power,
     C_2(2,p²−1) ≥ p", with witness {a ∈ [0,p²−1) : m_a = 1}. So the entry's
     remark that the survey "does not print the size" holds for §3.3 but not
     for the survey as a whole.
   - **The gap in the reason.** In the survey's definitions (Definitions 1
     and 3), "B_2 (mod n)" means B_2^*[2] (mod n): each residue has at most
     two ordered representations a + b. For even n = q² − 1 this allows
     2a ≡ 2c (mod n) with a ≠ c. The entry's (I2) claims the stronger
     property that sums of distinct pairs are distinct modulo q² − 1. Its
     reason, "sums that differ modulo q²−1 differ as integers", needs that
     stronger property.
   - **Repair (either works).**
     - (i) Prove the stronger property. If θ^{a+b} = θ^{c+d}, then
       (θ+s)(θ+t) = (θ+u)(θ+v) with s, t, u, v ∈ F_q. Since 1 and θ are
       independent over F_q, s+t = u+v and st = uv. So {s,t} = {u,v} as
       multisets, and {a,b} = {c,d}.
     - (ii) Use the printed weak form. Suppose a + b = c + d as integers with
       {a,b} ≠ {c,d}. If a ≠ b and c ≠ d, that residue has four ordered
       representations. If a = b and c ≠ d, it has three. If a = b and c = d,
       then 2a = 2c gives a = c. Each case contradicts B_2^*[2].

   **Computation.** For every prime p ≤ 200 I built Bose_2(p,θ,1) in
   GF(p²). Each set has p elements in [1, p² − 1], is a Sidon set of
   integers, and has distinct pair sums modulo p² − 1. For p = 2 the set is
   {1, 2}. Item 2 of "What to check" holds.

4. **Step 1: correct.** √y = (N+1)^{1/4} and log y = ½ log(N+1), so
   (22/25)√y log y = (11/25)(N+1)^{1/4} log(N+1). In 60-digit arithmetic,
   x(y = 11) − x_120 = 0.

5. **Step 2: correct after a repair of one decimal.**
   - **The repair.** At N = 120, x = 11 − (22/25)√11 log 11 = 4.00143136…,
     not "4.0013…".
   - **The derivative.** The fraction (log 11 + 2)/(2√11) is 0.66300766…,
     and (22/25) times it is 0.58345 < 1. The fraction's derivative in y is
     −log y/(4y^{3/2}) < 0 for y > 1, so the fraction decreases there. At
     y = 1 the fraction is 1. So dx/dy ≥ 1 − 22/25 > 0 for every y ≥ 1, not
     only for y ≥ 11.
   - **The starting point.** Since y = √(N+1) increases with N, x ≥ 4 for
     every integer N ≥ 120. At N = 119, x = 3.98247… < 4. So 120 is the
     least N at which this step, and with it the use of Theorem 5, works.

6. **Step 3: correct, including the closed endpoints.**
   - x ≤ y, because √y log y ≥ 0 for y ≥ 1.
   - x ≥ 4 > 1, and t ↦ √t log t has derivative (log t + 2)/(2√t) > 0 for
     t > e^{−2}. So x + (22/25)√x log x ≤ x + (22/25)√y log y = y.
   - Theorem 5 applies at the real number x ≥ 4 and gives a prime p with
     x ≤ p ≤ y.

7. **Step 4: correct.** p ≤ √(N+1) gives p² − 1 ≤ N. Bose's set for p is a
   Sidon set of p integers in {1,…,p² − 1}, which lies inside {1,…,N}. So
   h(N) ≥ p ≥ x. Also p ≥ 5, since p ≥ x > 4.

8. **The inequality's true range (check item 3). "N ≥ 120" is correct but
   not sharp. The inequality holds for every N ≥ 2 and fails at N = 0 and
   N = 1.**
   - **N = 1.** h(1) = 1 < 1.0515235… (and h(0) = 0 < 1).
   - **N = 2 to 119.** The following checks cover this range, each against
     the right side at the end of its range, since the right side increases
     with N:
     - N = 2: {1, 2} is a Sidon set, so h(2) = 2 ≥ 1.0959.
     - N = 3 to 7: Bose's set for p = 2 gives 2 ≥ 1.2897.
     - N = 8 to 23: Bose's set for p = 3 gives 3 ≥ 1.8039.
     - N = 24 to 47: Bose's set for p = 5 gives 5 ≥ 2.4448.
     - N = 48 to 119: Bose's set for p = 7 gives 7 ≥ 3.9825.
   - **Exact h(N) for N ≤ 60, by exhaustive search.** The jumps are at
     N = 2, 4, 7, 12, 18, 26, 35, 45, 56, which agrees with the optimal Golomb
     rulers.
   - **Per-N check, N = 0 to 2·10^6** (`check_small.py`). The bound used is
     the larger of the exact h(N) and Bose's bound. The only failures are
     N = 0 and N = 1.
   - **Per-N check in C, N = 3 to 4·10^9.** Bose's bound alone has no
     failure.
   - **Prime-gap check over all consecutive primes up to 10^11.** Bose's
     bound covers every N from 3 up to (99999999977)² − 2 ≈ 10^22. No range
     is uncovered. This check uses no RH and no Theorem 5.
   - **Sieve sanity checks.** The sieve counts π(10^10) = 455,052,511 and
     π(10^11) = 4,118,054,813, and finds largest gaps of 354 after
     4,302,407,359 and 464 after 42,652,618,343. These agree with the
     published tables as I remember them; I did not look them up.
   - **Least slack.** For N ≥ 2 the least slack is 0.8626, at N = 3. For
     N ≥ 120 it is 6.1553, at N = 167 (p = 11 against 4.8447). For N above
     about 2·10^6 the slack is at least 227, so the rounding of doubles does
     not matter there. Below that, the decisive comparisons were also made in
     60-digit decimals.
   - **Least N.** The least N_0 such that the inequality holds for all
     N ≥ N_0 is 2, given RH beyond about 10^22. The threshold 120 belongs to
     the method (finding 5), not to the inequality. Stating "N ≥ 2" needs
     the finite check above, which is not part of the two-theorem
     derivation.

9. **The entry's sanity line, "the worst case is N=23" (entry, last
   paragraph), depends on the measure.** It is right for the ratio
   (y − p)/((22/25)√y log y), which is largest at N = 23 (0.6136). For the
   absolute slack p − x, the worst case is N = 7 (0.7103). The entry should
   name its measure.

10. **Is the statement misleading? (check item 4). No, provided the base of
    the logarithm is stated.**
    - **Base.** With base-2 logs the bound is weaker and still true. With
      base-10 logs it is stronger, and this derivation does not give it.
    - **N + 1 against N.** M ↦ √M − (11/25)M^{1/4} log M increases for
      M ≥ 1, so the (N+1) form is the stronger one. The form
      h(N) ≥ √N − (11/25)N^{1/4} log N follows from it and is weaker.
    - **The constant.** 11/25 = ½ · 22/25, coming from log y = ½ log(N+1).
    - **As an error term.** The statement gives
      √N − h(N) ≤ (11/25)(N+1)^{1/4} log(N+1). This is
      (11/25 + o(1))N^{1/4} log N, as the entry says.

11. **What the statement rests on (entry, "Inputs").** Theorem 5 is not
    proved from RH alone.
    - For x ≤ 4·10^18 it rests on the published computation (1.15). That
      covers every N with x_N ≤ 4·10^18, which is N + 1 up to about
      1.6·10^37.
    - For larger x it rests on RH through §6 of the paper. §6 also uses
      Trudgian's zero-counting bound and Montgomery and Vaughan's
      Brun–Titchmarsh inequality, both unconditional.
    - So the statement rests on RH, the computation (1.15), and Bose's
      construction. Separately, finding 8 checks the statement by
      computation, with no RH, up to N ≈ 10^22.

12. **The context paragraph (entry, "What the statement is for")
    misdescribes the outside note's bound.** The E0030 page records that
    note's bound as √N − (2/π)(N+1)^{1/4} log(N+1) < h(N) for N ≥ 3. Its
    leading term is √N, not √(N+1). So "the constant 2/π in place of 11/25"
    is not exact. The present bound implies that one for every N ≥ 2: its
    leading term is larger and its constant smaller.

## The statement that may be stated

> Assume the Riemann hypothesis for the Riemann zeta function (proved in
> this corpus). For every integer $N\ge120$,
> $$h(N)\ \ge\ \sqrt{N+1}-\tfrac{11}{25}\,(N+1)^{1/4}\log(N+1),$$
> where $\log$ is the natural logarithm and $h(N)$ is the largest size of a
> Sidon set in $\{1,\ldots,N\}$. Proof: put $y=\sqrt{N+1}$ and
> $x=y-\frac{22}{25}\sqrt y\log y$; then $x\ge x|_{N=120}=4.0014\ldots>4$,
> and $x+\frac{22}{25}\sqrt x\log x\le y$; Theorem 5 of Carneiro, Milinovich
> and Soundararajan gives a prime $p$ with $x\le p\le y$, so $p^2-1\le N$,
> and Bose's construction gives a Sidon set of $p$ integers in
> $\{1,\ldots,p^2-1\}$. Hence $h(N)\ge p\ge x$.

It rests on two inputs:

- Theorem 5 of arXiv:1708.04122v2, §1.2. It assumes RH, and for x ≤ 4·10^18
  it rests on the computation of Oliveira e Silva, Herzog and Pardi.
- Bose (1942), as stated in O'Bryant's survey: §3.3, and the annotation of
  [6] for the size p. The step from residues to integers is argued by
  finding 3 (i) or (ii).

It may also state the following, as a separate remark resting on the finite
check of finding 8: the inequality holds for 2 ≤ N ≤ 119 and fails at N = 1.

It must not state:

- that the inequality holds for N = 1 or for all N ≥ 1;
- a logarithm of unspecified or non-natural base;
- "x = 4.0013…";
- that the outside note's bound is this one with only the constant changed;
- that the bound is new;
- that it settles or advances Problem 30's O_ε(N^ε) question;
- that it is unconditional in the published literature. Theorem 5 is
  published under RH; the corpus removes RH only through its own record of an
  RH proof.

## What I did not check

- The Riemann hypothesis and the corpus's Lean proof of it, which are taken
  as given.
- The proof of Theorem 5 line by line. I read §6 only for the interval,
  the range of c, the treatment of x as real, and the base of log.
- The computation (1.15), and Trudgian's and Montgomery and Vaughan's
  results.
- The journal version (Comment. Math. Helv. 94 (2019)) and arXiv v1.
- Bose's 1942 paper itself, which is not held. I used the survey, my own
  two-line proof, and the computation for p ≤ 200.
- The context claims I did not read sources for: the unconditional record
  N^{0.2625}, O'Bryant 2022 p. 1, and the outside note itself (only the
  E0030 page's account of it).
- Exact h(N) beyond N = 60.
- The maximal-gap and π(x) reference values beyond my memory of the
  published tables.
