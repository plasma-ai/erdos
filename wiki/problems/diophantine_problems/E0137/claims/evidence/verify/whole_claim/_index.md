---
name: problems/diophantine_problems/E0137/claims/evidence/verify/whole_claim
desc: |
  Written proof review and five independent calculations for An's Theorem 1.
created: 2026-12-22T05:52:07Z
updated: 2026-12-22T06:05:09Z
---

# problems/diophantine_problems/E0137/claims/evidence/verify/whole_claim

[[problems/diophantine_problems/E0137/claims/evidence/verify/_index|..]]

[[problems/diophantine_problems/E0137/claims/evidence/verify/whole_claim/grade|grade]]: PASS for the review of the written proof and all five independent
computations on the stated literature premises.

[[problems/diophantine_problems/E0137/claims/evidence/verify/whole_claim/report|report]]: Adversarial review of An's written proof for every length, with five
independent computations and explicit spectral premises.

***

## Subject and verdict

The [subject record](../../assets/whole_claim/subject.md) identifies
the Statement and Claim, the 15 December 2026 edition of An's paper
and the supplied sources. The freeze was at 04:52:30 UTC on 22 December
2026. The [contract](../../../../../../../../docs/verification.md)
was the same for both readers.

An independent GPT-6 mathematical reviewer examined Theorems 1 and 2,
Lemma 3, Corollary 4, Theorem 5 and their application, including the
finite searches. The [report](report.md) gives **refutation-failed**.
A separate GPT-6 grader checked the argument, reran all five programs
and gave the review a [grade](grade.md) of **PASS**. Each worked in a
fresh context on 22 December 2026 UTC.

## Literature premises

The report's part (e) gives the statements, hypotheses and reading
depth. The [focused review](../spectral_estimates/report.md) and
[grade](../spectral_estimates/grade.md) examine the two applications
in greater depth. The written argument relies on Theorems 2.1 and
10.2 of OpenAI's 14 December spectral height preprint. The whole
review checked the claims and applications. The focused review
partially verified the proofs. Neither independently establishes
the underlying global theory.

The geometry and local bounds from the powerful progressions
preprint enter at denominator one. The whole review checked their
statements and parts of the proofs. The focused review examined the
local clauses used. Sylvester's theorem was checked at statement
depth through Brown, pp. 1–2. Its original proof was outside scope.
No conclusion relies on An's later companion or a Lean theorem.

## Independent calculations

The [rerun files](../../assets/whole_claim/checks.tar.gz) contain
the five programs from the report appendix, byte for byte, and three
numerical comparison tables. The programs reconstruct the ranges
without reading any table. The optional comparisons read only rows
of integers, with the row types in the block table, from
[An's 15 December edition](https://github.com/dawncx0825/jsp-000141-erdos-137/tree/fa8a96390240e6954f7cbcb3d6704800e3310b6e).
The rows come from `certificates/rules17.txt`, `results/b80.log` and
`results/g84.txt`. The archive retains the reading names under
`inputs/`. It contains no third-party programs or manuscript text.

From the directory of this page, unpack into a fresh temporary
directory. Use Python 3.13 and Node.js 26 with standard libraries.
Keep Python assertions enabled. The Python commands below ignore
environment overrides. A failed check exits nonzero. Allow several
minutes for a full run.

~~~sh
work=$(mktemp -d)
tar -xzf ../../assets/whole_claim/checks.tar.gz -C "$work"
nice -n 19 python3 -I -B "$work/rates.py"
nice -n 19 node "$work/centers.cjs"
nice -n 19 python3 -I -B "$work/gaussian.py" --compare
nice -n 19 node "$work/blocks.cjs" --compare
nice -n 19 python3 -I -B "$work/middle.py"
~~~

- `rates.py` bounds the logarithms and all nine cells with rational
  enclosures. It checks positive slopes and margins for $18\le k\le511$.
- `centers.cjs` tests the four branches with $\gcd(N,6)>1$ and the
  nonsquare branch coprime to six. The only survivors are 2 and 3.
- `gaussian.py` checks the square branch coprime to six. It finds
  23 and 16 hits with multiplicity and 20 distinct roots. The final
  test leaves $x=7$, hence $N=49$.
- `blocks.cjs` checks the residue classes for lengths 13 through 17.
  The 9,742 rules form 35 groups. Of 1,621,650,894 candidates after
  the residue filters, 38,535 survive through 997. The last 143 all
  have an excluded simple prime in the left neighbor.
- `middle.py` covers starts through $2^{32}$ for lengths 18–34
  and through $2^{18}$ for 35–127. The first range leaves 104 starts
  after the prime sieve. Direct products settle the remainder.

The report describes the exact integer comparisons, corrected root
estimates and coverage bounds. The original author's software and
shell commands were read as text only.

## Filing

The subject retains the frozen Statement and Claim verbatim. The claim
page states the same assertion and consequence as established. The
subject omits the private revision and handling instructions. It gives
the contract, examination scope and edition locators in place of the
reading copies. It identifies the paragraph omitted from p. 10 and
sets $k$ in Sylvester's statement as math. The report and grade have
page metadata, separators below the titles, dollar signs for math
delimiters, wrapped prose and adjusted display spacing. All words,
formulas, appendix programs and verdicts are unchanged.
