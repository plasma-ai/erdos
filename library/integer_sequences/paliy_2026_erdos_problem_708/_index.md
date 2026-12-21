---
name: integer_sequences/paliy_2026_erdos_problem_708
desc: |
  Denis Paliy claims that at most $2n-1$ selections always suffice and that
  the saving from $2n$ has order $\sqrt n$.
license: unstated
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# integer_sequences/paliy_2026_erdos_problem_708

[[integer_sequences/_index|..]]

[[integer_sequences/paliy_2026_erdos_problem_708/strict_cover_signed|strict_cover_signed]]: States that every nonempty set of n distinct integers in [2,M] has a
cover of at most 2n − 1 elements in every interval of length M.

[[integer_sequences/paliy_2026_erdos_problem_708/unrestricted|unrestricted]]: Claims that the difference between twice the number of inputs and the
worst minimum cover size has order the square root of that number.

***

Denis Paliy, *Erdős Problem 708*, AI-assisted preprints and Lean files,
[DenisUkranian/erdos-708-research](https://github.com/DenisUkranian/erdos-708-research/tree/5017d6d7d9e848d15a00579adc0751a67d37785e),
12 December 2026. The README identifies Paliy. The first draft of *An
integral bound for Erdős Problem 708* has no byline. The companion paper
*A square-root deficit for the Erdős–Surányi interval product problem*
names him.

**The results.** The
[[integer_sequences/paliy_2026_erdos_problem_708/strict_cover_signed|strict bound]]
uses a minimal divisor that fails the covering condition to control the
cost of rounding a fractional cover. The
[[integer_sequences/paliy_2026_erdos_problem_708/unrestricted|square-root bound]]
uses the same comparison to restrict the prime factors of inputs in a
putative extremal example.

**License.** The repository tree and README showed no license on
2026-12-20. No file of this source is held.

**Read status.** Claims checked against the first pages of both papers and
the Lean statements and definitions. Proof outlines and final applications
were read. Neither the papers nor the formalizations were verified here.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0708/_index|#708]], both bounds
  in the modified Statement and the size of the saving.
