---
name: integer_sequences/poletti_2026_eventual_sharpness_divisibility_sets_intermediate_arity
desc: |
  States that, for r = 13, 14 and 15, a subset of {1,...,N} in which no
  member divides a sum of exactly r larger members has at most the ceiling of
  N/(r+1) members once N passes an explicit threshold, with the sets that
  attain the bound; the proof rests on 861 rational certificates in seven
  banks.
license: CC-BY-4.0
created: 2026-12-07T23:58:46Z
updated: 2026-12-07T23:58:46Z
---

# integer_sequences/poletti_2026_eventual_sharpness_divisibility_sets_intermediate_arity

[[integer_sequences/_index|..]]

[[integer_sequences/poletti_2026_eventual_sharpness_divisibility_sets_intermediate_arity/evidence/_index|evidence/]]: Checks, in exact rational arithmetic and by a program written from the
proof's text, that each record of the seven certificate banks the paper
names satisfies what the proof of Lemma 4 asks of it, and that the records
cover the ratios n/a from r to 85 for r = 13 and to 68 for r = 14 and 15.

[[integer_sequences/poletti_2026_eventual_sharpness_divisibility_sets_intermediate_arity/lemma_4|lemma_4]]: States, for r = 13, 14 and 15, that in a set with property P_r, maximum n
at least 2 * 10^8 r^4 and every suffix of density at least a fixed number
below 1/(r+1), every member that the trimming of Lemma 2 keeps is larger
than n/r; the proof settles the ratios n/a up to 85 for r = 13 and up to 68
for r = 14 and 15 by 861 rational certificates in seven banks.

[[integer_sequences/poletti_2026_eventual_sharpness_divisibility_sets_intermediate_arity/theorem_1|theorem_1]]: States, for r = 13, 14 and 15 and an explicit threshold M_*(r), that a set
with property P_r, maximum M at least M_* and nearly M/(r+1) members lies
in (M/2, M], that a subset of [1, N] with property P_r has at most the
ceiling of N/(r+1) members once N is at least (r+1) M_*, and which sets
attain the bound.

***

Pablo Poletti, *Eventual sharpness for divisibility sets of intermediate
arity*, preprint (11 pp.), Zenodo, version 1.0, DOI 10.5281/zenodo.24946919,
published 7 December 2026. The edition read is that record's PDF; labels and
pages below are its own, and the PDF prints no date. The record names alphaXiv
as publisher and says that the paper is identical to
<https://www.alphaxiv.org/abs/2612.intermediate-arity-divisibility-sets>; that
copy was not compared here.

**Standing.** An AI-assisted preprint that has not been peer reviewed. Its
closing section, "Use of AI tools" (p. 10), says that ChatGPT, Codex and
Claude "assisted in the mathematical investigation, proof development,
computational verification, adversarial auditing and manuscript drafting", and
adds: "The manuscript has not undergone independent human peer review."
Section 6 (p. 10) says: "No complete Lean formalization or independent
academic peer review is claimed." The description of the Zenodo record (read
2026-12-07) says the same. The paper claims no solution of Problem 13 as
posed, which concerns two summands: "We do not claim the original two-summand
problem or the general additive-error problem as a new solution" (p. 1). The
results below are therefore what the preprint states.

The paper concerns the version of
[[../wiki/problems/integer_sequences/E0013/_index|Problem 13]] with $r$
summands. A finite set $A$ of positive integers has property $\mathcal P_r$
when no member of $A$ divides a sum of exactly $r$ strictly larger members of
$A$, repetitions allowed (Section 1, p. 1). Throughout, $r$ is 13, 14 or 15
and $c=1/(r+1)$. The author's first preprint
([[integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/_index|card]])
gives the exact bound $\lceil M/(r+1)\rceil$ for a set with maximum $M$ that
lies in the upper half $(M/2,M]$, and his second
([[integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets/_index|card]])
removes that restriction for $r\ge16$. This paper removes it for
$r=13,14,15$.
[[integer_sequences/poletti_2026_eventual_sharpness_divisibility_sets_intermediate_arity/theorem_1|Theorem 1]]
(pp. 1--2) has an explicit threshold $M_\star=M_\star(r)$ and a gap
$\varepsilon_r>0$ and states five things: a set with property $\mathcal P_r$,
maximum $M\ge M_\star$ and at least $(c-\varepsilon_r)M$ members lies in
$(M/2,M]$; every set with the property and maximum $M\ge M_\star$ has at most
$\lceil M/(r+1)\rceil$ members; at a fixed maximum $M\ge M_\star$ the sets
with that many members are the two families of the first preprint; a set in
the density range of the first statement that has $d$ members fewer than the
bound misses at most $2d+1$ of the integers from its least member to $M$; and
for every integer $N\ge(r+1)M_\star$ the largest subset of $[1,N]$ with
property $\mathcal P_r$ has $\lceil N/(r+1)\rceil$ members. Section 6 (p. 10)
prints the three thresholds $(r+1)M_\star(r)$, integers of 42, 42 and 43
decimal digits, and says: "No optimality is claimed." Combining the theorem
with the second preprint, the paper concludes that the same bound holds for
every fixed $r\ge13$ and all large $N$ (p. 10).

The proof has two parts. The first is a local exclusion,
[[integer_sequences/poletti_2026_eventual_sharpness_divisibility_sets_intermediate_arity/lemma_4|Lemma 4]]
(pp. 3--7): in a set with maximum $n\ge10^6rE$, where $E=200r^3$, whose every
suffix has density at least $\theta=(1-c-1/(200r^2))(1/r+1/E)$, a number below
$c$, at most $E$ members are at most $n/r$. Its proof compares counts of the
residues that later members occupy modulo a small member $a$, with the ratio
$p=n/a$ as its parameter. For $p\ge85$ ($r=13$) and $p\ge68$ ($r=14,15$) the
comparison is made by hand (p. 7); for the smaller $p$ it is made by 861
records of rational numbers in seven banks (table, p. 6), which the paper does
not print: six JSON files and four weights, in a supplement that the paper
names with its verifier programs and identifies by the SHA-256 digest of its
manifest (Section 6, p. 10). The second part (Section 5, pp. 7--9) puts an
induction in the place of the second preprint's descent: every subset of
$[1,N]$ with property $\mathcal P_r$ has at most $cN+CN^{4/5}$ members, with
$C=356$, $378$ and $400$ (Lemma 7, p. 8; the values, p. 10). This coarse
bound, the local exclusion and Theorems 1, 2 and 4 of the first preprint give
Theorem 1 (p. 9). Besides those theorems the paper uses Kneser's theorem and
tools that it says are "adapted from Jordan's proof [5] and [7]" (p. 2), [5]
being a Lean proof recorded at Conjectures.io, which the paper describes as
"an additive-error bound for the general repeated-summand version" (p. 1), and
[7] the second preprint: residue trimming (Lemma 2), exit inequalities
(Lemma 3), repeated cores and a capacity bound (Lemma 5). It proves these
again for the three values of $r$ and uses no theorem of the second preprint;
its abstract says that the result is reached "without assuming the
unrestricted additive-error theorem" (p. 1).

Section 6 (p. 10) also says that "The finite certificate component of [7] has
been independently reproduced by the Erdős Problems AI project". That is this
corpus's check of the second preprint's certificate file, recorded on
[[integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets/evidence/_index|that card's evidence page]];
as the paper adds, "This check concerns the companion paper, not the present
manuscript."

The paper states nothing for $3\le r\le12$. A closing remark (p. 10) applies
Theorem 1 to the counting formulas of a further preprint of the author's, on
near-extremal sets in the upper half; the paper says of it: "This observation
is not an input to the proofs above." The remark was not checked here.

**License.** The file prints no notice. The Zenodo record,
<https://doi.org/10.5281/zenodo.24946919>, read 2026-12-07, carries a rights
notice, `LICENSES.md`, by which the author makes available under the Creative
Commons Attribution 4.0 International license "The version 1.0 manuscript (PDF
and LaTeX), when publicly released with this notice", the six certificate
banks and the file `weights197.json` of the supplement, and the documentation
of the release; so the term is CC-BY-4.0. The same notice licenses the
author's five verifier scripts under the Apache License 2.0; they are not held.
It adds: "Existing third-party rights and notices remain applicable." The
alphaXiv copy that the record names was not read, so no term was read there.
The paper (p. 10) and the record also point to the supplement in the author's
repository, <https://github.com/PabloPoletti/Erdos-13>, at commit
`ceb8257a245cadb57dcc03e8112b088296c026c3`, folder `paper-4/release-supplement`;
the repository was not read here, and the files held are those of the Zenodo
record. The library holds the PDF and its transcription, which was made from
the author's LaTeX source of the same edition, a file of the same record, and
compared with the print; the certificate files are held under
[evidence/](evidence/_index.md), beside the check that reads them.

**Read status.** Claims checked for Theorem 1 and Lemma 4, read clause by clause
on the print on 2026-12-07. The proof was read step by step on 2026-12-07 by two
readers working apart, each recomputing every explicit constant, and no error
was found; that reading is not a filed check, so the results are recorded as
stated, not as verified here. One reader also rebuilt parts of the finite
calculation from the paper's text alone, without the author's files: the
analytic tails and the envelope window of $r=13$, where the paper's printed
margins were obtained exactly, and certificates of the aggregate kind, found
anew, with positive margins on the whole of $[16,85]$ for $r=13$ and of
$[15,68]$ for $r=15$, and on $[14,68]$ for $r=14$ except on the open cell
$(15,31/2)$, where the search succeeded only after the cell was cut in three.
The finite calculation is rechecked under
[evidence/](evidence/_index.md): the certificate files the author published,
held there, have the digests listed in the supplement's manifest, whose own
digest is the one the paper prints, and a program written here from the text of
the proof confirms that each of the 861 records satisfies what the proof asks of
it, in exact rational arithmetic, and that the records cover the ranges the
proof assigns to them. That check covers the calculation only, not the
deductions that lead to it or follow from it.

Source: <https://doi.org/10.5281/zenodo.24946919>.

**Bears on.** [[../wiki/problems/integer_sequences/E0013/_index|#13]]

**Results.**

- Lemma 4 (pp. 3--7): the local exclusion for $r=13,14,15$, with the place
  where the certificate files enter (result page
  [[integer_sequences/poletti_2026_eventual_sharpness_divisibility_sets_intermediate_arity/lemma_4|lemma_4]]).
- Theorem 1 (pp. 1--2): for $r=13,14,15$ and $N\ge(r+1)M_\star(r)$, a subset
  of $[1,N]$ with property $\mathcal P_r$ has at most $\lceil N/(r+1)\rceil$
  members, with the stability statement, the sets that attain the bound at a
  fixed maximum and the count of missing integers (result page
  [[integer_sequences/poletti_2026_eventual_sharpness_divisibility_sets_intermediate_arity/theorem_1|theorem_1]]).
