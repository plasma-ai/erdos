# Problem 848

Frozen on 22 December 2026 at 05:57:30 UTC. The contract was
`docs/verification.md`. The review covers the value, the specified
attaining class and the application, including every positive integer
and the diagonal. Uniqueness and any formal proof are outside scope.
No native claims supply premises.

## wiki/problems/integer_sequences/E0848/_index.md

**Statement.** Is the maximum size of a set $A\subseteq \{1,\ldots,N\}$ such
that $ab+1$ is never squarefree (for all $a,b\in A$) achieved by taking those
$n\equiv 7\pmod{25}$?

## wiki/problems/integer_sequences/E0848/claims/2026_07_28_pitchford.md

for every $N\ge1$ the largest size of a set
$A\subseteq\{1,\ldots,N\}$ with $ab+1$ never squarefree for $a,b\in A$,
the diagonal $a=b$ included, is

$$
\left\lfloor\frac{N+18}{25}\right\rfloor,
$$

the number of members of the class $7\bmod25$; so the answer to
[[problems/integer_sequences/E0848/_index|Problem 848]] is yes for every
$N$. The lower bound is the class itself.

## Written proof

The [derivation](derivation.md) and [computational witnesses](witnesses.tar.gz)
were examined with
[OpenAI Codex, v0.1-candidate, 28 July 2026](https://github.com/ipitchford/erdos-848-all-n/tree/56b27ae765f04195dc867db5e1c52750d5f721ae).
The source paper is `paper.pdf`, pp. 2–6, §§1.1–1.7 in `all-n.pdf`.
The reading ends on p. 6 with the assembly of the result. The
five mathematical data files have their release names and paths.
The report lists the exact source programs supplied as inert text
with `.txt` appended. The excerpt of `audit/verify_audit_claims.py`
was lines 9–14, 53–56, 67–76 and 215–232. The release mutation
suite was outside scope.

The note readings were the following lines under `proofs/`.

| File | Lines |
|---|---|
| `SPARSE_COMPACT_EXTENSION.md` | 1, 5–24, 29–131 |
| `CORRECTED_LEMMAS.md` | All |
| `P13_INTERVAL_100M_1B.md` | 1–338 |
| `P17_EXACT_HYBRID.md` | 1–206 |
| `P13_DIRECT_RESIDUAL.md` | 1, 26–565, 595–622 |
| `LOW_RANGE_DIRECT_ENVELOPES.md` | 1–17, 22–179 |
| `P13_RANK_ENVELOPE.md` | 1, 8–24, 29–482 |
| `P17PLUS_AND_BASE_ENVELOPES.md` | 1–223 |
| `HIGH_THRESHOLD_NUMERICAL_REPLAY.md` | 1–28, 40–204, 210–309 |

## External premises

- N. Sothanaphan, [An Explicit Threshold in Erdős Problem 848](https://drive.google.com/file/d/1ujhm4_WYpgRV_rd1rJXIfHyvx16COEKe/view),
  24 March 2026, `sothanaphan.pdf`, pp. 1–11. Theorem 1 on p. 2
  gives the extremal bound at and above the threshold
  $264000000000000000$. The excerpt includes the argument and
  omits the first-page assistance and chat links. The checksum in §1.6
  refers to the complete original PDF.
- König's matching and vertex-cover equality for finite bipartite
  graphs, as stated in [J. Edmonds, Paths, Trees, and Flowers](https://doi.org/10.4153/CJM-1965-045-4)
  (1965), §5.0, printed pp. 460–461, `edmonds.pdf`.
- [Rosser and Schoenfeld](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf)
  (1962), printed p. 69, (3.6) in `prime-count.pdf`, for the
  upper bound on $\pi(x)$ for $x>1$.
- [J. S. Milne, Algebraic Number Theory](https://www.jmilne.org/math/CourseNotes/ANT.pdf)
  v3.08, 19 July 2020. `milne.pdf`, PDF pages 51, 59, 61, 70–71,
  includes Theorems 3.7, 3.29 and 3.34 and Propositions 4.1–4.2
  on factorization, primes over a rational prime and ideal norms
  for the quadratic-field estimates.

## Local mathematical work

The seven Python files in the archive are local GPT-6 work. In the
direct proof `finite.py` checks both streams, `uniform.py` bounds the
large range using Rosser–Schoenfeld (3.6), and `falsify.py` tests
arithmetic predicates, decoding and supplementary table reading.
Its suffix tests use specified boundary fixtures. They skip the
unchanged prefix. The report includes a separate full replay with
the last target changed.

The supplementary checks use `constants.py` and `lower.py`. The
latter imports `translations.py` and `rows.py` for the lower ranges.
The repeated prime test checks the product, proves the primality of
each repeated label, strips the full powers and checks the residual
for squarefreeness. It makes no claim about the primality of every
singleton. The masks are reconstructed to obtain the prefixes. The
checks use numerical maxima and ranks. The descriptive tie key is
outside scope. The three additional literature sources above enter
only this comparison.

The whole review gives the commands and checks for both arguments.
The examination covers the mathematics, including the cutoffs and
exceptional cases. It does not certify any third-party software.
