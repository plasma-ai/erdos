---
name: problems/integer_sequences/E0848/claims/evidence/verify/whole_claim
desc: |
  Independent written review of the all-N determination published by Pitchford
  and the direct proof with two overlapping ranges.
created: 2026-12-22T06:23:28Z
updated: 2026-12-22T06:38:29Z
---

# problems/integer_sequences/E0848/claims/evidence/verify/whole_claim

[[problems/integer_sequences/E0848/claims/evidence/verify/_index|..]]

[[problems/integer_sequences/E0848/claims/evidence/verify/whole_claim/grade|grade]]: PASS for the whole written review, with independent reruns and a further
calculation of the six uniform bounds.

[[problems/integer_sequences/E0848/claims/evidence/verify/whole_claim/report|report]]: Adversarial review of the exact value for all positive integers, with
independent finite and uniform bounds and corrections to the source
estimates.

***

## Subject and verdict

The [subject](../../assets/whole_claim/subject.md) retains the frozen
Statement and Claim extracts and identifies the supplied readings.
The [contract](../../../../../../../../docs/verification.md) applied to
the entire argument and its application. The freeze was at 05:57:30 UTC
on 22 December 2026. An independent mathematical reviewer (GPT-6)
completed the [review](report.md) at 06:11:05 UTC that day with
**refutation-failed**. A separate mathematical grader (GPT-6) gave
**PASS** in the [grade](grade.md) at 06:18:13 UTC. Each worked in a
fresh context.

The [derivation](../../assets/whole_claim/derivation.md) gives the
finite argument through $100000006$ and the uniform bound from $10^8$.
The proof uses both coloring streams from the unrefereed
[v0.1-candidate release](https://doi.org/10.5281/zenodo.21647629).
Its only specialized external estimate is Rosser–Schoenfeld (1962),
p. 69, Corollary 1 (3.6). Both readers checked the statement and use.
Neither reconstructed its proof.

The comparison with the release's other ranges includes separate
checks of its interval bounds and of Sothanaphan's Theorem 1 on
its stated range. See the report under *Structural argument in the
release* and *Premises and the unbounded source range* for the
reading depth, repaired deductions and claims that fail as written.
Neither the structural estimates nor the threshold theorem supply
a premise for the direct proof.

## Witnesses and provenance

The [archive](../../assets/whole_claim/witnesses.tar.gz) contains
seven local Python files and five mathematical inputs. All twelve
use the names and contents examined. The five inputs match the
[28 July 2026 edition](https://github.com/ipitchford/erdos-848-all-n/tree/56b27ae765f04195dc867db5e1c52750d5f721ae)
and its manifest. No third-party software or paper is included.

- `erdos848_colour_delta_to_100006.bin.gz` gives the first 4,000
  colorings by changes of assignment.
- `audit/erdos848_sparse_compact_100007_100000006.bin.gz` extends
  them by 3,996,000 steps. These are witnesses. Each step and the
  final coverage are checked.
- The comparison uses `audit/p13_interval_factors_1000000000.tsv.gz`,
  `audit/p13_interval_masks_216905425.tsv` and
  `audit/p13_interval_rows.tsv`. The last two include the release's
  mask digests and row descriptions as supplied. The comparison
  regenerates the masks and verifies the actual maxima and ranks.

The dataset's
[citation](https://github.com/ipitchford/erdos-848-all-n/blob/56b27ae765f04195dc867db5e1c52750d5f721ae/CITATION.cff)
credits OpenAI Codex. The
[provenance record](https://github.com/ipitchford/erdos-848-all-n/blob/56b27ae765f04195dc867db5e1c52750d5f721ae/PROVENANCE.md)
identifies Ian Pitchford as publisher and supplier of the initial
bundle. It does not identify the author or model behind the base
coloring. The
[CC0 1.0 dedication](https://github.com/ipitchford/erdos-848-all-n/blob/56b27ae765f04195dc867db5e1c52750d5f721ae/PUBLIC_DOMAIN.md)
expressly covers the tables and certificates to the extent Pitchford
holds the rights. Third-party papers and software dependencies are
excluded. Plasma AI used GPT-6 for the local proof and checks.

## Reproduction

From the directory of this page unpack the archive into a fresh
directory. Use Python 3.13.12, NumPy 2.5.1, assertions enabled and
unsigned 64-bit arithmetic for the modular trial divisions. Keep
the thread limits for the additional report and grade checks.
Allow several minutes for the full calculation.

~~~sh
D=$(mktemp -d)
tar -xzf ../../assets/whole_claim/witnesses.tar.gz -C "$D"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1
nice -n 19 python3 -IBu "$D/falsify.py"
nice -n 19 python3 -IBu "$D/finite.py"
nice -n 19 python3 -IBu "$D/uniform.py"
nice -n 19 python3 -IBu "$D/constants.py"
nice -n 19 python3 -IBu "$D/lower.py"
~~~

The reviewer and grader each completed all five commands successfully.
Each command exits nonzero on failure. The finite replay counted
10,515,898 eligible integers, 2,513,387 new outsider placements and
14,458,371 pair queries after the initial 4,000 colorings. The six
uniform bounds are strictly below $1/25$. The final two commands
check the supplementary estimates. The counts include 37 lower
interval maxima and ranks, 20 other rows, two groups of 43 and 42
adaptive intervals and 1,255 overlapping intervals.

Run the report's four additional checks with the same `D`. The
independent sieve, alternative uniform calculation and rounding
test should exit successfully. The third check deliberately changes
the last target to 4390. It must exit 1 at the multiple-of-four
assertion. Unlike the truncation fixtures, it processes the full
prefix. The grade includes a further independent uniform calculation.
The grade records reruns of all four report checks.

## Filing

The subject omits the internal revision and handling instructions.
It retains both extracts verbatim, describes the scope in place of
directions, specifies the note excerpts and identifies the omitted
front matter and supplementary files by source. The commands appear
above and in the report. The claim expresses the same value and
application as established. The derivation, computational witnesses
and mathematical inputs are unchanged. The report and grade have
page metadata, separators below the titles, wrapped prose, dollar
signs as math delimiters and adjusted display spacing. Their words,
formulas, embedded programs and verdicts are unchanged.
