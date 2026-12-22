---
name: integer_sequences/xu_2026_erdos_689_lean
title: "Erdős 689: eventual double covering by prime residue classes"
desc: |
  Linmiao Xu proves Chojecki's two-fold covering theorem in Lean. The proof
  counts prime triples by Fourier analysis and uses a greedy matching to
  cover pairs of integers with one class.
license: MIT
created: 2026-12-22T03:23:44Z
updated: 2026-12-22T03:39:11Z
---

# Erdős 689: eventual double covering by prime residue classes

[[integer_sequences/_index|..]]

[[integer_sequences/xu_2026_erdos_689_lean/eventual_double_cover|eventual_double_cover]]: For each sufficiently large $n$, one class per prime $p\le n$ suffices
to cover every integer from $1$ through $n$ at least twice.

[[integer_sequences/xu_2026_erdos_689_lean/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 689.

***

**Source.** Linmiao Xu, *Erdős 689: eventual double covering by prime
residue classes*,
[linrock/math-proofs](https://github.com/linrock/math-proofs/tree/54f272582dd71321ab9d458663d675edd3d0a463/erdos-689),
`erdos-689/`, registered on 20 September 2026 as
[PALOMAR-2026-09-20-000002 v1](https://palomar-registry.org/entry?id=PALOMAR-2026-09-20-000002&version=1).
The registry and `formalization.yaml` name Xu as author and maintainer.
The latter records AI assistance under Xu's direction and credits the
argument to Theorem 1.1 of Przemek Chojecki's
[working manuscript](https://www.ulam.ai/research/erdos689.pdf)
of 27 April 2026.

**Held source.** The
[archive](evidence/assets/erdos_689_formalization.tar.gz) contains the
entire tree at `54f272582dd71321ab9d458663d675edd3d0a463`. The root
`LICENSE` gives the MIT License for Xu's work. The included sources
listed in `erdos-689/THIRD_PARTY.md` retain their MIT and Apache-2.0
terms, with licenses and notices under `erdos-689/third_party/`
(read 22 December 2026). The
[replay script](evidence/util/replay.sh) fetches the pinned dependencies
and checks the proof offline.

**Digest.** The
[[integer_sequences/xu_2026_erdos_689_lean/eventual_double_cover|double covering theorem]]
uses a reserve of primes whose multiples in $[1,n]$ already lie in
two classes at other primes. Changing the class at a reserve prime
can cover two integers still short of hits. Xu counts such pairs by
Fourier analysis in place of the manuscript's appeal to Green--Tao.
Sieve bounds control how many pairs can use a given integer or prime.
This gives a large enough matching to finish the cover.

**Read status.** Proof verified for `Erdos689.Palomar.eventual_double_cover`
by the
[[integer_sequences/xu_2026_erdos_689_lean/evidence/verify/replay_receipt|kernel replay]]
on Lean `v4.33.1`. The
[[integer_sequences/xu_2026_erdos_689_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 compares the challenge with the question and
Chojecki's claim. It does not assess the manuscript's proof.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0689/_index|Problem 689]].
  The theorem gives the two-fold cover for every sufficiently large $n$.
