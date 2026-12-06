---
name: integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets
desc: |
  States that, for r at least 16, a subset of {1,...,N} in which no member
  divides a sum of exactly r larger members has at most the ceiling of
  N/(r+1) members once N passes an explicit threshold, with the sets that
  attain the bound; the proof rests on a file of 177 rational certificates.
license: CC-BY-4.0
created: 2026-12-06T00:41:31Z
updated: 2026-12-06T05:03:37Z
---

# integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets

[[integer_sequences/_index|..]]

[[integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets/evidence/_index|evidence/]]: Checks, in exact rational arithmetic and by a program written from the
proof's text, that each row of the certificate file the paper names
satisfies what the proof of Lemma 3 asks of it, and that the rows cover the
range from 1/60 to 1/16.

[[integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets/lemma_3|lemma_3]]: States that in a set with property P_r, maximum n at least 2 * 10^8 r^4 and
every suffix of density at least a fixed number below 1/(r+1), a member
whose later residues are few is larger than n/r; the proof settles the
ratios a/n between 1/60 and 1/16 by a file of 177 rational certificates.

[[integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets/theorem_7|theorem_7]]: States, for r at least 16 and an explicit threshold M_0(r), that a set with
property P_r, maximum M at least M_0 and nearly M/(r+1) members lies in
(M/2, M], that a subset of [1, N] with property P_r has at most the ceiling
of N/(r+1) members once N is at least (r+1) M_0, and which sets attain the
bound.

***

Pablo Poletti, *Effective density descent and eventual sharpness for
large-arity divisibility sets*, preprint (10 pp.), which the author's list of
his preprints dates 4 December 2026. The edition read is the file
`Poletti-density-descent-R4.pdf` in the folder `paper-2` of the author's
repository, <https://github.com/PabloPoletti/Erdos-13>, at commit
`9ab412dfaed22fb486024634d29e3e467d10ec2d` (5 December 2026); labels and pages
below are its own, and the PDF prints no date. The same file, byte for byte,
was read at alphaXiv on 2026-12-04.

**Standing.** An AI-assisted preprint that has not been peer reviewed. Its
closing section, "Use of AI tools" (p. 9), says that generative AI tools
(ChatGPT, Codex and Claude) were used in developing the mathematical
arguments, checking calculations, auditing proofs and drafting and revising
the manuscript. The author's repository (read 2026-12-06) says of his
preprints that they "have undergone AI-assisted mathematical and computational
audits, not independent academic peer review" and that "No complete Lean proof
is claimed for these papers". The paper itself says that its proof "does not
assert a new Lean kernel verification" (Section 6, p. 9). It claims no
solution of Problem 13 as posed, which concerns two summands. The results
below are therefore what the preprint states.

The paper concerns the version of
[[../wiki/problems/integer_sequences/E0013/_index|Problem 13]] with $r$
summands. A finite set $A$ of positive integers has property $\mathcal P_r$
when no member of $A$ divides a sum of exactly $r$ strictly larger members of
$A$, repetitions allowed (Section 2, p. 2). Throughout, $r\ge16$ is fixed and
$c=1/(r+1)$. The author's first preprint
([[integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/_index|card]])
gives the exact bound $\lceil M/(r+1)\rceil$ for a set with maximum $M$ that
lies in the upper half $(M/2,M]$. This paper removes that restriction for
$r\ge16$.
[[integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets/theorem_7|Theorem 7]]
(pp. 7--8) constructs an explicit threshold $M_0=M_0(r)$ and a gap
$\varepsilon_0=\varepsilon_0(r)>0$ and states three things: a set with
property $\mathcal P_r$, maximum $M\ge M_0$ and at least $(c-\varepsilon_0)M$
members lies in $(M/2,M]$; for every integer $N\ge(r+1)M_0$ a subset of
$[1,N]$ with property $\mathcal P_r$ has at most $\lceil N/(r+1)\rceil$
members, and the bound is attained; and at a fixed maximum $M\ge M_0$ the sets
with $\lceil M/(r+1)\rceil$ members are the two families of the first
preprint. A remark after the proof (p. 9) gives $\log M_0=O(r^2(\log r)^2)$
and calls the thresholds sufficient, not optimal.

The proof has two parts. The first is a local exclusion,
[[integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets/lemma_3|Lemma 3]]
(pp. 3--5): in a set whose every suffix has density at least
$\theta''=(1-2943/50000)(1/r+1/(200r^3))$, a number below $c$, at most
$200r^3$ members are at most $n/r$, where $n$ is the maximum. Its proof
compares two counts of the residues that later members occupy modulo a small
member $a$. For $a/n\le1/60$ the comparison is made by hand; for
$1/60\le a/n\le1/16$ it is made by a file of 177 rows of rational numbers,
`certificates149.json`, which the paper names with a verifier program and
identifies by SHA-256 digests (Section 6, p. 9). The second part (Sections 4
and 5, pp. 5--8) is a descent: a set of density above $c$ by a fixed margin
yields a set of smaller maximum whose density is larger by a fixed factor
(Lemma 6, p. 7), which cannot be repeated beyond a bounded number of times;
the resulting coarse bound, with the theorems of the first preprint, gives
Theorem 7. Besides those theorems the paper uses Kneser's theorem and three
tools that it restates and proves again from a Lean proof recorded at
Conjectures.io of the bound $N/(r+1)+C_r$: residue trimming (Lemma 1),
translation exits (Lemma 2) and repeated cores (Lemma 4). It says that it does
not assume that bound, and adds an alternative transfer (p. 9) that would
give the same conclusions from it with a threshold depending on $C_r$.

The paper does not treat fewer than sixteen summands: "Extension to smaller
arities requires an appropriate local exclusion and is not inferred from this
argument" (p. 9).

**License.** The file prints no notice. The author's repository carries a rights
notice, `RIGHTS.md`, read 2026-12-06 at commit
`710af5b8e0a7310f219c14868b021037ea5a96df`, by which the author makes available
under the Creative Commons Attribution 4.0 International license "Paper 2: the
published preprint, including the exact R4 PDF and LaTeX source in paper-2/",
and which adds: "The grant covers these identified editions, including their
identical copies at earlier commits." The PDF at that commit is byte for byte
the edition read, so the term is CC-BY-4.0. The notice says that the publication
platforms' own terms remain applicable; the alphaXiv page of the paper, read
2026-12-04, shows that site's non-exclusive distribution license. A second
notice in the repository, `paper-2/LICENSES.md`, licenses by file name the
certificate file under the same license and the author's verifier under the
Apache License 2.0. The library holds the PDF and its transcription, which was
made from the author's LaTeX source of the same edition and compared with the
text of the PDF; the certificate file is held under
[evidence/](evidence/_index.md), beside the check that reads it.

**Read status.** Claims checked for Theorem 7 and Lemma 3, read clause by clause
on the print on 2026-12-06. The whole paper was read step by step on 2026-12-04
and the proof of Lemma 3 again on 2026-12-06, each inequality recomputed, and no
error was found; that reading is not a filed check, so the results are recorded
as stated, not as verified here. The finite calculation is rechecked under
[evidence/](evidence/_index.md): the certificate file the author published, held
there, has the digest the paper prints, and a program written here from the text
of the proof confirms that each of its 177 rows satisfies what the proof asks of
it, in exact rational arithmetic. That check covers the calculation only, not
the deductions that lead to it or follow from it.

Source: <https://github.com/PabloPoletti/Erdos-13/tree/9ab412dfaed22fb486024634d29e3e467d10ec2d/paper-2>.

**Bears on.** [[../wiki/problems/integer_sequences/E0013/_index|#13]]

**Results.**

- Lemma 3 (pp. 3--5): the local exclusion, with the place where the
  certificate file enters (result page
  [[integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets/lemma_3|lemma_3]]).
- Theorem 7 (pp. 7--8): for $r\ge16$ and $N\ge(r+1)M_0$, a subset of $[1,N]$
  with property $\mathcal P_r$ has at most $\lceil N/(r+1)\rceil$ members,
  with the stability statement and the sets that attain the bound at a fixed
  maximum (result page
  [[integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets/theorem_7|theorem_7]]).
