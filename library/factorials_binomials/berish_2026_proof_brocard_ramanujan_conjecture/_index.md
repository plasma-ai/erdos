---
name: factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture
desc: |
  A note in two versions stating that n! + 1 is a square only for n = 4, 5
  and 7. Version 2, the edition cited, deduces it from the cyclic height
  inequality of OpenAI's Lean development for Beal's conjecture, a cutoff
  n < 49,152 and a modular certificate; version 1 assumed a dihedral
  comparison from OpenAI's manuscript and reached n < 10^7.
license:
  berish_2026_proof_brocard_ramanujan_conjecture.pdf: CC-BY-4.0
  berish_2026_proof_brocard_ramanujan_conjecture_v1.pdf: CC-BY-4.0
created: 2026-12-19T00:25:48Z
updated: 2026-12-20T00:18:20Z
---

# factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture

[[factorials_binomials/_index|..]]

[[factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/proposition_2|proposition_2]]: States that a weighted sum G(X) over the primes of X and X - 1, which
rewards high powers in X - 1 and charges primes of low power in X, is at
most (1/3) log |X| + 5 for every integer X with log |X| at least 27;
derived on paper from the cyclic height inequality of OpenAI's Lean
development for Beal's conjecture.

[[factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/theorem_1|theorem_1]]: States that n! + 1 = m^2 in nonnegative integers holds exactly for (n, m) =
(4, 5), (5, 11) and (7, 71), deduced from a height inequality of OpenAI's
Lean development for Beal's conjecture, a cutoff n < 49,152 and a modular
certificate for the smaller n.

***

Alex Berish, *A Proof of the Brocard–Ramanujan Conjecture*, preprint (8 pp.),
Azerite Labs, dated 15 December 2026. It is version 2 of the Zenodo record
[10.5281/zenodo.25237706](https://doi.org/10.5281/zenodo.25237706), whose file
`BrocardRamanujanSigned.pdf` is the edition read; labels and pages below are
those of that edition unless version 1 is named. Version 1, *A Proof of the
Brocard–Ramanujan Conjecture from a Dihedral Height Estimate* (5 pp.,
Azerite, dated 15 December 2026), is the record
[10.5281/zenodo.25230146](https://doi.org/10.5281/zenodo.25230146), with the
file `BrocardRamanujan.pdf`. The two records share the concept DOI
[10.5281/zenodo.25230145](https://doi.org/10.5281/zenodo.25230145). The note
prints no report number. Hartley's paper
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|card]])
cites version 2 as "Azerite Labs AZL-2026-002"; that number appears in
neither print, neither TeX source, no Zenodo record and neither archive of
Berish's read for this card. The word "Signed" in the file name of version 2
refers to its signed points $U$ and $-V$; the PDF carries no digital
signature.

**Dates.** Both prints, and the publication field of both records, say 15
December 2026. Zenodo created version 1 at 09:21 UTC and version 2 at 12:34
UTC that day; Berish's Lean record
([[factorials_binomials/berish_2026_lean_4_proof_brocard_ramanujan_problem_erdos_398/_index|card]])
was created between them, at 11:25 UTC. The metadata of the two PDFs give
their creation as 08:42 UTC (version 1) and 12:17 UTC (version 2) on 15
December 2026. The earliest posting these records document is version 1, 15
December 2026 (09:21 UTC).

**Local artifacts.** Two files are held; their transcriptions were made from
the TeX source in each record and compared with the print, and are reading
aids.

- [Version 2](berish_2026_proof_brocard_ramanujan_conjecture.pdf), the
  selected edition, read and cited, with its
  [transcription](berish_2026_proof_brocard_ramanujan_conjecture.md). The PDF
  carries hidden links: the OpenAI declarations it names point to
  [openai/math](https://github.com/openai/math) at commit
  `d8a83e95f2784780115951f4e26343f0de305676`, and its Section 6 and
  reference [2] to the repository
  [alex-berish/maths](https://github.com/alex-berish/maths) at commit
  `0e0f23c6a772f68363a1fffc1942779c53d31ef4`.
- [Version 1](berish_2026_proof_brocard_ramanujan_conjecture_v1.pdf), with its
  [transcription](berish_2026_proof_brocard_ramanujan_conjecture_v1.md). Its
  hidden links point to the TeX source of OpenAI's manuscript at the same
  OpenAI commit.
- Not held: the two TeX sources and version 1's supplement
  `BrocardRamanujan-supplement.zip`, which were read; the supplement is
  described under **What it says is machine-checked.**

**Standing.** An unrefereed preprint; neither record reports a review. The
print gives the author's affiliation as Azerite Labs (version 2) and Azerite
(version 1), and prints no email address. Version 2's Acknowledgement (p. 8)
says that "OpenAI Codex assisted with the mathematical argument, the Lean
formalization and the preparation of this paper". Version 1's says that
"OpenAI’s Codex assisted with the mathematical argument, the formalization
and the preparation of this note" (p. 5), and its record says that
"Advanced AI was used in the preparation of the manuscript." Version 2 rests
on OpenAI's Lean development for Beal's conjecture, itself unrefereed;
version 1 rested on OpenAI's manuscript. The results below are what the note
states, not results verified here.

**The input.** Proposition 2 (p. 2) is the step that uses OpenAI's work. The
paper derives it in Section 2 (pp. 2--4) as a specialization of a height
inequality in OpenAI's Lean development
([openai/math](https://github.com/openai/math), cited at revision
`d8a83e95f278`, the commit above, which is dated 15 December 2026, 07:46 UTC).
In that development `Cyclic.Global`
(`OAI/NumberTheory/Beal/Cyclic/Global.lean`) is a definition, the inequality
written as a proposition about a predicate of local estimates;
`Cyclic.global_of_spectral` (`Cyclic/Bridge.lean`) derives
`Global Shape.Local` from the two theorems `Spectral.inequality`
(`SpectralBound/Inequality.lean`) and `Cyclic.localBridge`
(`Cyclic/LocalEstimate.lean`). The paper uses the hexagonal case of degree
$3$ with $q=31/8$, applied to a square root $z$ of $X$, and two local tests
of `Shape.Local` (`Cyclic/Local.lean`): the inactive test where
$v_p(X-1)<3$, and the paired test `Fiber.Input.gain` with its criterion
`Fiber.Valid` (`Cyclic/FiberLocal.lean`) where $v_p(X-1)\ge3$. It takes two
numerical facts, `Fiber.valid_six` and `Fiber.expense_six`
(`Cyclic/FiberNumbers.lean`), and the jet bounds `JBound.intCast` and
`JExact.intCast` (`Jets/Cast.lean`) from the same development. It does not
use the conclusion of Beal's conjecture.

**Results** (version 2).

- Theorem 1 (p. 1): $n!+1=m^2$ in nonnegative integers exactly for
  $(n,m)=(4,5),(5,11),(7,71)$ (result page
  [[factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/theorem_1|theorem_1]]).
- Proposition 2 (p. 2): a weighted sum $G(X)$ over the primes of $X$ and
  $X-1$ is at most $\tfrac13\log|X|+5$ when $\log|X|\ge27$ (result page
  [[factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/proposition_2|proposition_2]]).
- Lemma 3 (p. 5): if $n\ge49{,}152$, $4UV=n!$ and $U=V+1\ge2$, then
  $\tfrac{19}{150}\log(UV)\le C(n)+16$, where $C(n)$ sums a weight $W$ of
  period twelve against the von Mangoldt function.
- Proposition 4 (p. 6): every solution has $n<49{,}152$.

**The proof, by section.**

- Section 1 (p. 1). For a solution put $U=(m+1)/2$ and $V=(m-1)/2$. Taking
  $X=U$ and $X=-V$ in Proposition 2 swaps the roles of $|X|$ and $|X-1|$,
  so the sum of the two estimates has, at each prime, a coefficient that
  depends only on $v_p(UV)$, which is known from $n!$.
- Section 2 (pp. 2--4) derives Proposition 2 from the inequality above, with
  constant $4.002$ in place of $5$.
- Section 3 (pp. 4--5) chooses $W$ as a combination of $\lfloor k/a\rfloor$
  for $a\mid12$, nonnegative and covering the loss at exponents below
  $12$ (both read off one period in a printed table), and derives Lemma 3.
- Section 4 (pp. 5--6) writes $C(n)$ as a combination of six values of
  $\log(\lfloor n/a\rfloor!)$ whose main terms cancel and bounds it by
  $1.23n+6(1+\log n)$, which gives Proposition 4. No estimate for the
  primes is used.
- Section 5 (pp. 6--7) excludes each other $i<49{,}152$ by a modulus
  $d\equiv3\pmod4$ and an integer $t$ with $(i!+1)t^2+1\equiv0\pmod d$, which
  a square $i!+1$ cannot satisfy. It prints a Python program that finds the
  witnesses with $18$ moduli between $49{,}171$ and $49{,}523$, of which $17$
  are used, and the count each excludes.
- Section 6 (p. 8) points to the Lean development.

**Version 1.** Version 1 states the same Theorem 1 under a hypothesis: "the
dihedral comparison and local estimates" of OpenAI's manuscript *Beal’s
conjecture and primes of order three* (Sections 3 to 6) "specified in
Section 2". That hypothesis is its inequality (1) (p. 2): for consecutive
$U=V+1$ with $v_2(UV),v_3(UV)\ge4$, and either ordering of $U$ and $-V$, a sum
over the primes of $UV$ with two unequal tabulated rates is less than
$\tfrac16\log U+1$. Section 2 deduces (1) by hand from the manuscript's
height comparison over the dihedral cover $D$, its constant $f_D=-.256040$
and its Lemmas 3.1, 4.1, 5.2, 5.3, 6.1 and 6.4; the note does not prove
those. Averaging the two orderings (Section 3) and a Chebyshev bound
$.90x\le\psi(x)\le1.11x$ for $x\ge2{,}500{,}000$ (Lemma 2, Section 4) give
$n<10^7$ (Section 5), and a sieve with $25$ moduli $10^7+d$, for listed
offsets $d$ from $19$ to $481$, leaves $\{4,5,7\}$ below $10^7$. The record
of version 1
says that "The deduction of (1) is given in the paper, not formalized in
this supplement". Version 2 replaces the dihedral comparison by the cyclic
one of the Lean development, the averaged rates by the weight $W$, the
Chebyshev bound by the cancellation of Section 4, and the sieve by the
certificate; its record says it "uses the proved cyclic comparison from
OpenAI’s work on Beal’s conjecture in place of the dihedral argument of
version 1."

**Labels across the versions.**

- Theorem 1 has the same number and conclusion in both; in version 1 it
  carries the hypothesis above.
- Equation (1) differs: in version 1 the ordered dihedral inequality, in
  version 2 the bound of Proposition 2. Version 1's (2) is its averaged loss
  inequality, unrelated to version 2's (2), the cyclic comparison.
- Version 2's Proposition 2 and Lemma 3 have no counterpart in version 1;
  version 1's Lemma 2 (the Chebyshev bound) has none in version 2.
- Version 2's Proposition 4 ($n<49{,}152$) corresponds to the unnumbered
  bound $n<10^7$ in Section 5 of version 1, and version 2's Section 5 to
  version 1's "Finite verification" paragraph.

**What it says is machine-checked.** Section 6 of version 2 (p. 8) says that
the Lean 4.34.1 development of Berish's Lean record proves Theorem 1 as
`Brocard.pairs` and its set form, the Formal Conjectures statement of
Problem 398, as `Brocard.indices`; that `signed_of_global` gives Proposition
2 with the sum restricted to $p\le n$ when $|X|$ and $|X-1|$ divide $n!$;
and that the kernel checks the certificate in $64$ blocks of $768$ indices,
joined by `Brocard.Cert.join`. That development, its pins and its token scan
are on the
[[factorials_binomials/berish_2026_lean_4_proof_brocard_ramanujan_problem_erdos_398/_index|Lean card]].

Version 1's supplement, read as text, holds thirteen files:
`Factorial.lean`, `Cheb.lean`, `Loss.lean`, `Bridge.lean`, `Sieve.lean`,
`Classification.lean`, `sieve.c`, `sieve.out`, `lean-toolchain`,
`lakefile.toml`, `README.md`, `audit.txt` and `SHA256SUMS`, whose checksums
match the other twelve. `lean-toolchain` pins `leanprover/lean4:v4.24.0` and
`lakefile.toml` requires Mathlib at the tag `v4.24.0`; there is no lake
manifest. Its main theorem takes the hypothesis as an argument:

```lean
theorem classification (hD : DihedralComparison) (n m : ℕ) :
    n.factorial + 1 = m^2 ↔
    (n = 4 ∧ m = 5) ∨ (n = 5 ∧ m = 11) ∨ (n = 7 ∧ m = 71)
```

`DihedralComparison` (`Bridge.lean`) is a definition, inequality (1) for all
consecutive $U=V+1$ with $v_2(UV),v_3(UV)\ge4$ and both orderings; no file
proves it, and its docstring cites a file `PROOF.md` that the archive does
not hold. `Sieve.lean` treats the finite range up to $10^7$ with
`native_decide` (one use, and one mention in a comment), so the README says
that "Lean's compiler and runtime are trusted here". `audit.txt`, the
author's record of a replay dated 15 December 2026 on Lean 4.24.0, reports
that `Brocard.classification` depends on `propext`, `Classical.choice`,
`Lean.ofReduceBool`, `Lean.trustCompiler` and `Quot.sound`, and that the C
program's output matched `sieve.out`. A text search of the six Lean files
finds no `sorry`, `unsafe`, `implemented_by`, `@[extern]`, `@[csimp]` or
`ofReduceBool`; `axiom ` occurs once, in a comment of `Sieve.lean`, and
`extern` once, inside the word "external" there. Nothing of the supplement
was built here.

**Relation to the other work of the same week.** Only what Berish's own
files and records say is recorded here. Both versions build on OpenAI's
release: version 1 on the manuscript, dated 14 December 2026 in its
references, and version 2 on the Lean development at revision
`d8a83e95f278` and the manuscript. Version 2 cites version 1 as "the
dihedral argument" from which its proof differs, and Berish's Lean record
as its formalization; it cites Bloom's page for Problem 398 (accessed 15
December 2026) and the Formal Conjectures statement `Erdos398.erdos_398` at
revision `91804c04e56b`. The README of version 1's supplement adds that
OpenAI's scope guide for the Lean development "states that the formal Beal
proof differs from the manuscript", so that it "does not certify our use of
the manuscript estimates". No file or record of Berish's names Hotta,
Tariolle, Goel, Hartley or any other work of that week on this equation;
the Lean card records the one outside Lean development its README cites.

**What it does not give.** No proof of OpenAI's inequality: version 2 takes
`Spectral.inequality`, `Cyclic.localBridge` and `Cyclic.global_of_spectral`
from OpenAI's development, and Proposition 2 is a specialization written out
on paper. In version 1 the main input is an assumption that neither the
note nor its supplement proves. Nothing on any other Erdős problem and no
other equation of the form $n!+A=m^2$.

**License.** The license field of both Zenodo records, 25230146 and
25237706, read on 2026-12-18, is `cc-by-4.0`, the Creative Commons
Attribution 4.0 International License. Neither PDF nor either TeX source
prints a license notice. The README of version 1's supplement, read the same
day, says "The PDF and LaTeX source are distributed separately with this
archive under CC BY 4.0", and the `NOTICE` of the Lean archive says that the
dihedral preprint "is not included in this software release. Its licence is
unchanged." So the term for both held PDFs is CC-BY-4.0.

**Read status.** Claims checked for Theorem 1, Proposition 2, Lemma 3 and
Proposition 4 of version 2 and for Theorem 1, inequality (1) and Lemma 2 of
version 1, read clause by clause on the print and the TeX source. The proofs
were read for their structure. Their explicit arithmetic was recomputed
here, by programs that are not retained: the tables of $\Delta$ and $W$, the
coefficient $1.23$ and the margin $0.004$ of Proposition 4, the constant
$3.002$ and the values $J(5)\ge0.44$ and $J(12)\ge0.46$ of Section 2, the
certificate counts (which sum to $49{,}149$) and, in version 1, the averaged
rates, the Chebyshev constants and the coefficient $.242505$. The OpenAI
declarations that version 2 names were found at the lines its links give,
but its specialization of them was not checked against the Lean source. No
program of the note or its archives was run and nothing was built: neither
the finite computations nor the Lean files. The results are recorded as
stated, not as verified here.

Source: <https://doi.org/10.5281/zenodo.25237706>.

**Bears on.**

- [[../wiki/problems/factorials_binomials/E0398/_index|#398]]: Theorem 1 is
  the problem's statement with the answer yes, resting in version 2 on
  OpenAI's Lean development and in version 1 on an assumed inequality.
