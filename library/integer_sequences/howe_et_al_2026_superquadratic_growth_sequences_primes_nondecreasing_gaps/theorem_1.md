---
name: integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/theorem_1
title: Theorem 1 on finite prime sequences with nondecreasing gaps
desc: |
  Gives a uniform lower bound for the last prime of a list with
  nondecreasing gaps, exceeding its squared index by a growing factor.
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T05:43:51Z
---

***

**Statement.**
[[integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/_index|Howe, Huffman, Kohlmeyer and Kruer]],
Theorem 1 and the sentence after it,
[printed p. 1](https://github.com/H0W4RD-dev/erdos-455-proof/blob/14023e55a424db58dac5ff6bae5b9e09c34f60a9/Erdos455.pdf),
`Erdos455.tex`, lines 63–70. There is an absolute $N_0$ such that
for every $N\ge N_0$ and all primes $q_0<\cdots<q_N$ with
$q_{i+2}-q_{i+1}\ge q_{i+1}-q_i$ for $0\le i\le N-2$,

$$
q_N>N^2(\log\log N)^{1/16}.
$$

Logs are natural. Taking the first $n$ terms of a sequence indexed
from 1 gives $N=n-1$. Dividing by $n^2$ gives a lower bound
$(1-1/n)^2(\log\log(n-1))^{1/16}$ tending to infinity, as required
in [[../wiki/problems/integer_sequences/E0455/_index|Problem 455]].

## Proof

Assume there are arbitrarily large $N$ and lists with
$q_N\le N^2 L^{1/16}$, where $L=\log\log N$. Monotonicity bounds the
gaps $d_i=q_{i+1}-q_i$ on an interior range by $O(N L^{1/16})$.
The nonnegative second differences $c_i=d_{i+1}-d_i$ then have mean
$O(L^{1/16})$ there by telescoping. Comparison with a geometric law
of the same mean gives $H(c_i)\le(\log L)/16+O(1)$ at a uniform
interior index.

For each band of small primes the authors observe a shifted block
of second differences and two offsets. Together they rule out
residue pairs $(d_i,q_i)$ that would give a multiple of a small prime
among the terms of the sequence. Proposition 2 uses affine lines to
bound the number of pairs ruled out too rarely. In that argument
the sample of short offsets is common to all primes. The set of
origins giving a fixed record stays independent of the prime even
when a representative for an exceptional set depends on it.

Two determinant estimates control concentration of the residue
distributions in Lemma 3. The proof reduces concentration on curves
to concentration on rational graphs of degree at most two. The
sieve in Lemma 7 excludes the latter by the root counts in
[[integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/lemma_6|Lemma 6]]
and (30), with the nonvanishing input specified there.

Long runs of a common gap force divisibility of that gap by too
many small primes. The resulting bound on repetitions, together
with Proposition 2, gives a lower bound on the information about
the residue pairs. In (12) the sum of the conditional mutual
informations over the bands, each divided by its block length,
is at least $(801/10900-o(1))\log L$. In (16) the shifts and
successive block lengths permit telescoping, giving the upper
bound $(\log L)/16+O(1)$ for the same sum. Since $801/10900>1/16$,
these estimates contradict one another uniformly in the list.

## Scope

**Lean.** `Bounty.uniform_sixteenth` in `Lean/SharpResult.lean` uses only
the hypotheses through $N$. The infinite statement is `Bounty.target` in
`Lean/Theorem455.lean`. Both use `Bounty.inputs`, which supplies the
nonvanishing theorem and three complex analysis estimates.

**Read status.** Proof verified on 22 December 2026 with the
substitution in Lemma 6. The
[review](evidence/verify/whole_claim/review.md) and
[grade](evidence/verify/whole_claim/grade.md) cover §§1–5,
the strict uniform bound and the limit. They do not verify the
authors' printed zero-free citation or the formal proofs.
