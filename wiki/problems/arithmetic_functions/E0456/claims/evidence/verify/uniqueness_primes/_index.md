---
name: problems/arithmetic_functions/E0456/claims/evidence/verify/uniqueness_primes
desc: |
  Review and grade of the reconstruction of David Turturean’s lower
  bound for the number of uniqueness primes.
created: 2026-12-22T07:24:10Z
updated: 2026-12-22T07:29:40Z
---

# problems/arithmetic_functions/E0456/claims/evidence/verify/uniqueness_primes

[[problems/arithmetic_functions/E0456/claims/evidence/verify/_index|..]]

[[problems/arithmetic_functions/E0456/claims/evidence/verify/uniqueness_primes/grade|grade]]: PASS for the complete review of the quantitative third answer to
Problem 456 and both parts of its reconstructed proof.

[[problems/arithmetic_functions/E0456/claims/evidence/verify/uniqueness_primes/report|report]]: Independent examination of the reconstructed proof of Turturean’s
bound for uniqueness primes, including the full sieve estimate.

***

## Subject and verdict

The [subject](../../assets/uniqueness_primes/subject.md) frozen at
07:12:16 UTC on 22 December 2026 preserves the exact problem and
third-claim excerpts. It identifies the
[verification contract](../../../../../../../../docs/verification.md)
and the two parts of Plasma AI's reconstruction of
[[problems/arithmetic_functions/E0456/claims/2026_09_23_turturean|David Turturean's public outline]].

- The [sieve proof](../../assets/uniqueness_primes/sieve.md) gives
  $\gg X/(\log X)^{55}$ distinct composite $X<n\le2X$ with at least
  two primes among $36^j n+1$ for $1\le j\le54$. All prime factors
  of $n$ and of the 54 values exceed $X^\epsilon$ for fixed
  $\epsilon>0$ and all sufficiently large real $X$.
- The [arithmetic proof](../../assets/uniqueness_primes/arithmetic.md)
  uses the resulting cutoff $(\log X)^{60}$. It proves the divisor
  criterion, constructs the small totient witnesses and counts failed
  primes by their distinct indices. This gives $\gg Y/(\log Y)^{55}$
  distinct uniqueness primes through every sufficiently large real $Y$.

The independent mathematical [reviewer](report.md) (GPT-6) returned
**refutation-failed** for the whole quantitative third assertion,
including all three sieve conditions. The independent mathematical
[grader](grade.md) (GPT-6) confirmed that scope with **PASS** at
07:22:08 UTC on 22 December 2026. They worked in separate fresh
contexts. No correction was needed. This establishes infinitude.
The [[problems/arithmetic_functions/E0456/claims/evidence/verify/whole_claim/_index|May record]]
supplies the first two answers separately. This review gives no
verdict on the September manuscript, a formalization or priority.

## Sources read

The four pages of `references.pdf` match the following pages of the
retained originals in order. Both readers used these three external
statements as premises. They checked the statements and applications
without verifying the external proofs.

- Pages 1 and 2 reproduce pp. 14 and 78 of
  [[../library/integer_sequences/polymath_2014_variants_selberg_sieve_bounded_intervals_containing/_index|D. H. J. Polymath's journal article]]
  (*Research in the Mathematical Sciences* **1** (2014), article 12).
  Definitions (31)–(33) and
  [[../library/integer_sequences/polymath_2014_variants_selberg_sieve_bounded_intervals_containing/theorem_23_vii|Theorem 23(vii)]]
  give the strict inequality $M_{54}>4.00238$. The numerical
  calculation behind this bound was not repeated. The
  [[../library/integer_sequences/polymath_2014_variants_selberg_sieve_bounded_intervals_containing/prime_number_theorem_p78|prime number theorem]]
  in the display just before (149) supplies the asymptotic for
  fixed dilations and an upper bound for the small-factor sums.
- Pages 3 and 4 reproduce pp. 1–2 of
  [[../library/primes/maynard_2015_small_gaps_between_primes/_index|James Maynard's preprint]],
  arXiv:1311.4600v3. Display (1.3) and the first sentence of p. 2 give
  [[../library/primes/maynard_2015_small_gaps_between_primes/bombieri_vinogradov|Bombieri–Vinogradov]]
  for every fixed level below $1/2$. The reconstruction uses level
  $0.4999$ at the two endpoints separately. The multiplicity and
  nonmonic progression estimates are proved in the reconstruction.

## Finite checks

The [review](report.md) includes both the order certificate checker
and its witness search. The [grade](grade.md) includes a separate
factorial gcd and polynomial calculation. The checks cover nine primes,
512 subsets and all 106 target pairs $(h,r)$ with $1\le h\le53$ and
$r=2,3$. They certify the finite inventory used for the totient
identities. The asymptotic count uses the analytic argument.

Pass each Python block separately on standard input to `python3 -IB -`
with Python 3.8 or later. The review gives the two single-row changes
for the certificate check. For the grader's block repeat with
`python3 -IB - bad-prime` and `python3 -IB - bad-cover`.
The composite 513 and the replacement prime 73 test primality and
coverage respectively. Each altered run should exit with status 1.
Both readers inspected the illustrative trial division in the arithmetic
proof as text. Their own checks supply the independent computations.

## Filing

The subject and both proofs are unchanged from the freeze. The reading
copy is identified by the original files, editions and pages. Filing
added page metadata and a separator to each assessment, rewrapped list
text, set the report's three numbered premises as paragraphs and
adjusted display spacing. Wording, formulas, code, findings, dates
and scope are unchanged.
