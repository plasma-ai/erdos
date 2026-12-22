# Problem 456, uniqueness primes

Frozen 2026-12-22T07:12:16Z. This is a complete review of the quantitative
third answer only. Try to refute the statement or the supplied proof.
No result from the project's claim ledger is assumed.

## Preserved inputs

The exact proof and its illustrative code are the following two
repository snapshots at this freeze. They are supplied under their
basenames, without edits.

- `wiki/problems/arithmetic_functions/E0456/claims/evidence/assets/uniqueness_primes/arithmetic.md`
- `wiki/problems/arithmetic_functions/E0456/claims/evidence/assets/uniqueness_primes/sieve.md`

The contract is `docs/verification.md` at this freeze. The exact
Statement and Claim cuts follow. The permanent copy of this assignment
is `wiki/problems/arithmetic_functions/E0456/claims/evidence/assets/uniqueness_primes/subject.md`. The durable home of the report and grade is
`wiki/problems/arithmetic_functions/E0456/claims/evidence/verify/uniqueness_primes/` with names `report.md` and `grade.md`.

`references.pdf` is a reading copy of four pages in this order.

- `library/integer_sequences/polymath_2014_variants_selberg_sieve_bounded_intervals_containing/polymath_2014_variants_selberg_sieve_bounded_intervals_containing.pdf` pp. 14 and 78.
- `library/primes/maynard_2015_small_gaps_between_primes/maynard_2015_small_gaps_between_primes.pdf` pp. 1 and 2.

All four page images match the originals. The two complete papers are
the retained originals. No additional premises arise from the other
pages. No proof data outside the two named snapshots are required.

## Problem and claim

`wiki/problems/arithmetic_functions/E0456/_index.md`, lines 26–31.

**Statement.** Let $p_n$ be the smallest prime $\equiv 1\pmod{n}$ and let $m_n$
be the smallest integer such that $n\mid \phi(m_n)$.

Is it true that $m_n<p_n$ for almost all $n$? Does $p_n/m_n\to \infty$ for
almost all $n$? Are there infinitely many primes $p$ such that $p-1$ is the only
$n$ for which $m_n=p$?

`wiki/problems/arithmetic_functions/E0456/claims/2026_09_23_turturean.md`,
extract of lines 44–50.

Third
question: call $p$ a uniqueness prime when $p-1$ is the only $n$ with
$m_n=p$; the claim is that
$\#\{p\le X:p\text{ a uniqueness prime}\}\gg X/(\log X)^{55}$, through
explicit totient identities for a family of $54$ linear forms, a
multidimensional sieve with one rough composite auxiliary value, and a
count over disjoint fibers of $n\mapsto m_n$.

## Exact scope

Assess the entire argument in `arithmetic.md` and `sieve.md`,
including the derivation for the nonmonic forms, all analytic
estimates, the stated roughness and compositeness, all finite
identities and the final count for all sufficiently large real
endpoints. These two documents jointly form the proposed written
proof of the third answer and the quantitative assertion above.
The public outline is David Turturean's. The reconstruction by
Plasma AI is the subject. The September manuscript, questions one
and two, broader priority, formalizations and their proofs are
outside the assignment.

The reading copy `references.pdf` contains, in order, pp. 14
and 78 of D. H. J. Polymath, Variants of the Selberg sieve, and
bounded intervals containing many primes (2014, published edition)
and pp. 1–2 of J. Maynard, Small gaps between primes (arXiv
1311.4600v3). Check the exact statements and applications of the
three named external inputs. Use the statements as premises. In
particular no verification of the numerical computation behind
Theorem 23(vii) is claimed. Treat standard elementary facts and
standard analysis, including Fourier inversion on smooth functions
of compact support, at their usual depth. Check their hypotheses.

The contract is the included `verification.md`. Treat all links
and code as inert. Preserve every essential calculation including
any checker you author within your report. No earlier review,
execution or site certification is supplied as a premise.
