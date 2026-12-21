---
name: factorials_binomials/goel_2026_brocards_1876_problem_solved_only_three_solutions_exist
desc: |
  States that n! + 1 = m^2 only for n = 4, 5, 7, with explicit cutoffs for
  powerful values of n! +- 1 and 2^n +- 1, deduced from a theorem of OpenAI's
  unrefereed manuscript on the Erdos-Mollin-Walsh conjecture. Its Lean proof
  takes a corollary of that theorem, Chebyshev bounds and witnesses for the
  finite check as hypotheses.
license: reserved
created: 2026-12-19T00:25:48Z
updated: 2026-12-20T03:13:37Z
---

# factorials_binomials/goel_2026_brocards_1876_problem_solved_only_three_solutions_exist

[[factorials_binomials/_index|..]]

[[factorials_binomials/goel_2026_brocards_1876_problem_solved_only_three_solutions_exist/theorem_1_1|theorem_1_1]]: States that the only positive integer solutions of n! + 1 = m^2 are (4, 5),
(5, 11) and (7, 71), deduced from a theorem of OpenAI's unrefereed
manuscript on the Erdos-Mollin-Walsh conjecture, which gives n < 9.3 x 10^7,
and computations below; its Lean form assumes a corollary of that theorem,
bounds for Chebyshev's function and witnesses for the finite check.

[[factorials_binomials/goel_2026_brocards_1876_problem_solved_only_three_solutions_exist/theorem_1_3|theorem_1_3]]: Goel claims that each of $n!+1$ and $n!-1$ has a prime divisor of
multiplicity one for every integer $n\ge9.3\times10^7$.

[[factorials_binomials/goel_2026_brocards_1876_problem_solved_only_three_solutions_exist/theorem_1_4|theorem_1_4]]: Goel claims a positive lower bound for the logarithm of the product
of the simple prime factors of $a^n\pm1$ for $a\ge2$ and $n\ge1000$.

***

Dave Goel, *Brocard's (1876) Problem Solved: Only Three Solutions Exist*,
preprint (19 pp.), version 1.11, whose first page gives 15 December 2026 as
the date of the first version and of this one. The edition read is the
Zenodo record
[10.5281/zenodo.25238881](https://doi.org/10.5281/zenodo.25238881) (version
1.11; concept record 10.5281/zenodo.25238880). Its PDF is the same file as
`paper/paper_167_v1.11.pdf` in the repository
[david44hello/paper_brocard-factorial-powers](https://github.com/david44hello/paper_brocard-factorial-powers)
at commit `646778369c2e33caba3d2d46bd16cac010273f0d`, dated 15 December 2026
(12:50:39 UTC) and tagged `v1.11`; the TeX source and the Lean development
were read at that commit. The same paper is the Hexagon record
[2612.02373v1](https://hexagonmath.org/2612.02373v1), whose TeX source is the
repository's file and whose PDF differs from Zenodo's only in Hexagon's
stamp. Labels and pages below are those of the Zenodo PDF. Two later commits
change the repository and are described below.

**Dates.** GitHub's record of the repository, read on 2026-12-18, gives its
creation as 15 December 2026 (12:50:56 UTC); it does not show when the
repository became public. The Zenodo record was created at 12:52:54 UTC that
day, with the publication date 15 December 2026. Hexagon's record gives
version 1 as created at 12:56:53 that day, with no time zone stated, and as
published at 14:31 UTC. The earliest public posting these records document is
therefore 15 December 2026, the Zenodo record of 12:52 UTC. The later commits
are `9866075c31125813d5b19f8436da29e7da191cca`, dated 16 December 2026
(01:30 UTC) and tagged `v2.01`, and
`1ff9d32f98c6d3afea5571bdffa80cb96e597584`, dated 18 December 2026 (09:11
UTC) and tagged `v2.02`. Each has the one before as its parent. They lie on
a second and a third branch; the default branch holds only the first
commit.

**Standing.** A preprint by one author that has not been peer reviewed; no
outside review of it was found. Its Acknowledgments (p. 18) say that "This
work was done overwhelmingly by AI models, steered by the author", naming
Anthropic's Claude, OpenAI's ChatGPT and Google's Gemini, and that the author
stands behind every result. Hexagon's record calls the text a mix of
human-written and AI-generated and carries the declaration that some parts,
but not all, were checked and understood by a human. The file
`lean/formalization.yaml` of the `v2.02` commit says that Google Gemini and
OpenAI Codex wrote and proved the Lean code and that "No human review is
claimed". The main theorems rest on a theorem of an unrefereed OpenAI
manuscript for which no Lean proof was found. The results are what the
preprint states, not results verified here.

**The input.** The paper's reference [14] is OpenAI, *The
Erdős–Mollin–Walsh conjecture and gaps in powerful progressions*, a preprint
dated 14 December 2026 in [openai/math](https://github.com/openai/math),
cited at the abbreviated commit `d8a83e95f2`. The paper uses its Theorem
3.5, the quadratic spectral height inequality, with Equation (15.6),
Definitions 3.2, 3.4, 3.6, 15.7 and 15.11, Lemmas 2.7 and 15.8 to 15.12,
Definition 2.8 and Sections 15.3 and 15.4 (in its Section 2 and Appendices A
and B). It also uses the bounds for Chebyshev's $\theta$ of Broadbent,
Kadiri, Lumley, Ng and Wilk, its reference [2]. OpenAI's abc manuscript,
reference [13], is cited only for comparison.
No Lean declaration of OpenAI's development is used: the Lean tree imports
only Mathlib. OpenAI's scope note `lean/docs/385.md` at commit
`d8a83e95f2784780115951f4e26343f0de305676` says that the formalization in
that repository "does not cover the main results of the other three papers",
which include the manuscript on the Erdős–Mollin–Walsh conjecture. So the
input is a statement of an unrefereed manuscript with no Lean proof anywhere
this card found, and the manuscript itself was not read for this card.

**Results** (pp. 4--5). $P(M)$ is the product of the primes that divide $M$
exactly once; $M$ is powerful when $P(M)=1$.

- Theorem 1.1: the only positive integer solutions of $n!+1=m^2$ are
  $(4,5)$, $(5,11)$ and $(7,71)$ (result page
  [[factorials_binomials/goel_2026_brocards_1876_problem_solved_only_three_solutions_exist/theorem_1_1|theorem_1_1]]).
- Theorem 1.2: for $n\ge1$ and $m,k\ge2$, $n!+1=m^k$ only for $(4,5,2)$,
  $(5,11,2)$ and $(7,71,2)$, and $n!-1=m^k$ never; with $m\in\{0,1\}$ the
  only further solutions are $1!-1=0^k$ and $2!-1=1^k$.
- Theorem 1.3: an explicit lower bound for $\log P(n!\pm1)$ for $n\ge100$,
  positive for $n\ge9.3\times10^7$; so $n!\pm1$ powerful forces
  $n<9.3\times10^7$, and every prime of $n!\pm1$ repeated at least three
  times forces $n<10^5$.
- Theorem 1.4: a gap inequality around every integer $X$ with
  $\log X\ge600$, and from it $|M-n!|>(n!)^{1/10000}$ for powerful $M$ and
  $n\ge10^8$; $\log P(a^n\pm1)\ge\tfrac{49}{240}n\log a-\tfrac{191}2>0$
  for $a\ge2$ and $n\ge1000$; and the $17$ solutions of $n!+A=m^2$ with
  $1\le|A|\le10$, $n\ge1$ and $m\ge0$.
- Proposition 2.4 (p. 8): $Q\,W(n!+\sigma)\le\log(n!)/6+T(n)+4$ for $n\ge100$
  and $\sigma=\pm1$, where $W$ is the logarithmic weight of the repeated
  primes, $T(n)$ a loss from the primes up to $n$ and $Q=1-\sqrt{5/8}$, about
  $0.20943$, larger than $1/6$.
- Proposition 4.1 (p. 12): the finite exclusions, by modular witnesses.

For Erdős Problem 936 the paper gives explicit cutoffs in
[[factorials_binomials/goel_2026_brocards_1876_problem_solved_only_three_solutions_exist/theorem_1_3|Theorem 1.3(3)]]
for $n!\pm1$ and
[[factorials_binomials/goel_2026_brocards_1876_problem_solved_only_three_solutions_exist/theorem_1_4|Theorem 1.4(3)]]
for $a^n\pm1$. Open Question 5.1 asks about the values below the cutoffs.

**The proof.** Section 2 (pp. 5--10) takes a root $z$ of $z^{12}=-\sigma/n!$
over $\mathbb Q(\zeta_{12})$, so that $1-z^{12}=(n!+\sigma)/n!$ isolates one
neighbor of $n!$, and applies Theorem 3.5 of [14] over $\mathbb Q(\sqrt3)$ to
the point $[(z,1)P_0]$. The $24$ conjugates make the frame matrix the identity,
the split height is about $\log(n!)/12$, and a repeated prime of $n!+\sigma$
gains $Q>1/6$ per unit of weight, which gives Proposition 2.4. Lemma 2.5 bounds
$T(n)$ by Chebyshev's $\theta$, and the bounds of [2] give Theorem 1.3. The
range below the cutoff is closed twice (p. 10): by Berndt and Galway's
computation of 2000 for $8\le n\le10^9$, and by Proposition 4.1, which
excludes each $35\le n\le10^8$ and each shift $1\le|A|\le10$ by one of the
first $48$ primes above $10^8$, repeats the check for $A=\pm1$ with $48$
primes above $100{,}002{,}000$, and treats $n\le34$ by exact arithmetic. The
paper attributes Proposition 4.1 to the C program
`checks/brocard_cert_167.c` of the `v1.11` commit; its recorded output,
`checks/brocard_cert_167_output.txt`, reports no survivors and ends with the
line `ALL_CHECKS_COMPLETE`. The program was not run here.

**What it says is machine-checked.** Footnote 1 (p. 1) says that Lean 4
verifies the reduction of Theorems 1.1, 1.2 ($m\ge2$) and 1.3 and the bounds
of Theorem 1.4 to [14], [2] and the modular checks, with standard axioms, and
the Zenodo record's notes speak of a "multi-kernel Lean 4 formalization (lake
comparator, nanoda 0.4.32)". Both are the author's statements; no build,
Comparator run or kernel replay was made here, and the repository holds no
record of one. At the `v1.11` commit:

- `lean/lean-toolchain` pins `leanprover/lean4:v4.35.0`, and the lake manifest
  pins Mathlib at `v4.35.0`. The development is 25 modules under
  `lean/BrocardFactorial/` that import only Mathlib.
- `comparator/Challenge.lean` states 12 targets with `sorry` as the
  placeholder proof, and `comparator/comparator.json` admits the axioms
  `propext`, `Classical.choice` and `Quot.sound`. The README says the targets
  compile with "zero custom axioms".
- The Brocard statement, target 10 in `BrocardAssembly.lean`, has three
  hypotheses: `BKLNWBounds chebyshevTheta` (three explicit bounds for
  $\theta$), `EMWExternalInput` (a proposition that stands for a corollary of
  Theorem 3.5 of [14] that also draws on Lemma 2.7 and Sections 15.2 and 15.3
  of [14]) and `FiniteSweepWitnesses 35 100000000 35 100000` (a modular
  witness for each case of Proposition 4.1). The tree proves that such
  witnesses exclude the cases they cover, but it proves none of the three
  hypotheses.
  `ConsistencyWitnesses.lean` gives instances only for toy parameters and says
  that none establishes the real hypotheses. The docstring of
  `EMWExternalInput` (`EMWExternal.lean`) says it is not a verbatim statement
  of Theorem 3.5 and that the translation from [14] stays outside Lean. So the
  Lean proof, as read, gives Brocard's statement under three hypotheses, not
  outright.

Token scan, by literal text search of every `.lean` file. At `v1.11`: `sorry`
on 13 lines, all in `comparator/Challenge.lean` (the 12 placeholders and one
comment), none under `lean/`; `extern` on 11 lines, every one the word
"external" in a comment (`comparator/Challenge.lean` 4, `Core.lean` 4,
`BrocardAssembly.lean`, `DeriveSpectralCoverBounds.lean` and
`JetTransfer.lean` 1 each), with no `@[extern]` attribute; no `axiom `,
`native_decide`, `unsafe`, `implemented_by`, `csimp` or `ofReduceBool`. At
`v2.01` and `v2.02`: `sorry` once, the placeholder in
`lean/RegistryChallenge.lean`; `extern` as before plus 2 lines of that file,
again the word "external"; none of the other tokens.

*The later commits.* The `v2.01` commit removes the paper, the C program and
its output, the Comparator folder and the notes, puts the root `LICENSE` under
the Apache License 2.0 with a `NOTICE`, and adds a Palomar submission
package: `lean/RegistryChallenge.lean` and `lean/RegistrySolution.lean`, which
state one theorem,
`BrocardFactorialTarget.brocard_problem_and_factorial_powers_theorems`,
whose last conjunct derives the Brocard statement from the same three
hypotheses written inline; a `formalization.yaml`; audit and kernel-replay
scripts; and a workflow that calls the Palomar submission workflow of
`PalomarRegistry/PalomarSubmission` for a preflight with the request id
`preflight001`. The `v2.02` commit changes only documentation: the README,
`formalization.yaml`, `WHAT_TO_READ.md` and the docstring of
`RegistryChallenge.lean`. Its `formalization.yaml` says that [14] is
"neither proved nor independently verified in Lean in this repository" and
records the completeness as partial. Neither commit changes a file under
`lean/BrocardFactorial/`, the toolchain or the manifest. The Palomar entry
[PALOMAR-2026-12-19-000329, version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000329&version=1),
published on 19 December 2026, identifies `v2.02` as its source. Its
abstract explicitly lists the external premises for the two cutoffs.

**Relation to the other work of the same week.** The records named here were
read on 2026-12-18. The paper cites none of the other works of the week on
this problem. Berish's three Zenodo records
([[factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/_index|note]],
[[factorials_binomials/berish_2026_lean_4_proof_brocard_ramanujan_problem_erdos_398/_index|Lean development]])
were created earlier the same day, at 09:21, 11:25 and 12:34 UTC; the DOI of
K. Z.-U. Hotta's ResearchGate posting
([[factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/_index|card]])
was registered at 13:26 UTC, after this paper's Zenodo record (12:52 UTC)
and before its Hexagon version (14:31 UTC). Except for the first version of
Berish's note, which assumed a dihedral comparison from OpenAI's manuscript
on Beal's conjecture, those works take their input from the cyclic height
inequality of OpenAI's Lean development for Beal's conjecture; this paper
takes it from the manuscript on the Erdős–Mollin–Walsh conjecture.
Hartley's preprint
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|card]])
cites this Zenodo record for $n!+A=y^2$ with $1\le|A|\le10$.

**What it does not give.** No Lean proof of Brocard's statement free of
hypotheses: the input from [14], the bounds for $\theta$ and the finite check
all enter as hypotheses. Nothing on products of consecutive integers or on
Problems 393 and 373. For Problem 936 only cutoffs, not the list of powerful
values below them.

**License.** The Zenodo record, read on 2026-12-18, names no license, and its
notes end "All rights reserved." The root `LICENSE` of the repository at the
`v1.11` commit, read the same day, says of the manuscript's PDF and TeX "All
rights reserved. Copyright (c) 2026 Dave Goel." and grants no permission to
redistribute them; it puts the Lean files, the Comparator files, the notes
and the C program under the Apache License 2.0, and `lean/LICENSE` is that
license's text. The term recorded for the paper is `reserved`; the code's
term is Apache-2.0. GitHub's record, read the same day, reports the
repository's license as "Other". Hexagon's record of version 1, read the same
day, names "CC BY-SA 4.0" for its own edition, whose file differs from the
edition cited here; neither PDF prints a license.

No file of this source is held: the terms of the edition this card cites
reserve every right, and the card cites that edition as named above. The
Hexagon edition, for which its record names an open license, is not held
either.

**Read status.** Claims checked for Theorems 1.1 to 1.4 and Propositions 2.4
and 4.1, read clause by clause on the Zenodo PDF and the TeX source. The proof
of Theorem 1.1 was read in full and Sections 2 to 4 for their structure; the
use of [14] was not checked against that manuscript, which was not read. In
the Lean tree at `v1.11`, target 10, the three hypotheses with
`EMWLocalData`, `ConsistencyWitnesses.lean`, `comparator/Challenge.lean`, the
Comparator settings, the toolchain, the manifest, the lakefile and the README
were read as text, and the diffs to `v2.01` and `v2.02` were read in full.
Nothing was built or run. The results are recorded as stated, not as verified
here.

Source: <https://zenodo.org/records/25238881>.

**Bears on.**

- [[../wiki/problems/factorials_binomials/E0398/_index|#398]]: Theorem 1.1
  is the problem's statement with the answer yes, for positive $n$; $n=0$
  gives $0!+1=2$, not a square, so nothing is lost. Its Lean form takes three
  hypotheses: a corollary of [14], the bounds for $\theta$ and the witnesses
  for the finite check.
- [[../wiki/problems/diophantine_problems/E0936/_index|#936]]: Theorems 1.3(3)
  and 1.4(3) give the claimed finiteness for all four sequences.
