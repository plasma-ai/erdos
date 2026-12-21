---
name: factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares
desc: |
  States that n! + 1 is a square only for n = 4, 5, 7, lists the factorials
  that are products of two or of three consecutive integers, and states that
  the least spread f(n) of Problem 393 is n - O(log n) with n - f(n)
  unbounded; deduced from a height inequality in OpenAI's Lean development for
  Beal's conjecture. All 18 Lean targets passed an offline replay.
  Four graded reviews cover the statements of 13 targets.
license: CC-BY-4.0
created: 2026-12-18T22:31:35Z
updated: 2026-12-21T03:10:44Z
---

# factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares

[[factorials_binomials/_index|..]]

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/corollary_8_7|corollary_8_7]]: States that the equation a! b! = c! has only finitely many solutions in
integers with 2 <= a <= b <= c - 2, the case of two factorials of Problem
373, with no explicit bound; deduced from the paper's upper bound for the
gap n - f(n) of Problem 393.

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/_index|evidence/]]: The complete Lean tree at the pinned commit, the script that rebuilds
and replays it, the macOS and Linux receipts for all 18 targets and
four graded reviews covering 13 of their statements.

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/proposition_9_3|proposition_9_3]]: States that for every n at least e^27 the radical of n(n+1) has logarithm at
least 0.1596 log n - 6.31 and the largest prime factor of n(n+1) is at least
0.1596 log n - 6.32; deduced on paper from a height inequality taken from
OpenAI's Lean development for Beal's conjecture.

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_a|theorem_a]]: States that n! + 1 = m^2 in nonnegative integers holds only for (n, m) =
(4, 5), (5, 11) and (7, 71), the Brocard-Ramanujan statement, deduced from a
height inequality taken from OpenAI's Lean development for Beal's conjecture
and a residue check of the n up to 7,981.

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_d|theorem_d]]: States that the least spread f(n) of Problem 393 equals 1 exactly for n = 2
and 3 and equals 2 exactly for n = 4, 5, 6 and 7, so that f(n) is at least 3
for every n from 8 on; deduced from the paper's Theorems A, B and C.

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_f|theorem_f]]: States that for every K the factorial n! is, for all large n, not a product
of two or more distinct integers in an interval of length K, so that the
least spread f(n) of Problem 393 tends to infinity, with f(n) at least
(1/23 - o(1)) log n; deduced from a three-term height bound.

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_i|theorem_i]]: States that the least spread f(n) of Problem 393 satisfies f(n) = n -
O(n^(1 - c_1) log n) with c_1 = 0.13067/1.464, so that f(n)/n tends to 1,
and that f(n) is at least 0.98 n for n at least 10^100; deduced from a
three-term height bound and a count of the powers of 2 in n!.

[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_j|theorem_j]]: States that the gap n - f(n) of Problem 393 is at least k whenever k is at
least 3 and k! divides n + 1 with quotient 1 or at least k + 1, so that it
is unbounded, and that it is at most 2 log_2 n + log_2 log_2 n + 1 for all
large n, so that f(n) = n - O(log n).

***

Jonathan S. Hartley, *Resolving Brocard–Ramanujan and Erdős 393: factorials
near squares and products of nearby integers*, preprint (23 pp.), dated 17
December 2026. It is published in the repository
[jon-hartley/brocard-ramanujan-erdos393](https://github.com/jon-hartley/brocard-ramanujan-erdos393),
with its Lean development and the programs behind its computations, and as the
Zenodo record
[10.5281/zenodo.25368731](https://doi.org/10.5281/zenodo.25368731). Labels and
pages below are those of the edition read, the repository's
`paper/Brocard393_Hartley.pdf` at commit
`7d7d3e3ba82236373fbac559b00749d7db461d8e`, of 18 December 2026 (17:18 UTC).

**Dates.** The print and the publication field of the Zenodo record say 17
December 2026. GitHub's record of the repository, read on 2026-12-18, gives its
creation as 18 December 2026 (02:48 UTC); the commit that adds the paper is
dated 02:55 UTC that day, and the Zenodo record was created at 05:14 UTC. The
earliest posting these records document is therefore 18 December 2026.

**Local artifacts.** The selected file is the
[repository's PDF at the commit above](hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares.pdf),
the edition read and cited. Its
[transcription](hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares.md)
was made from the paper's TeX source at that commit and compared with the
print; it is a reading aid. The
[archive](evidence/assets/erdos_393_formalization.tar.gz) in the evidence
folder is the repository's whole tree at the later commit
`d2b5a0b45561d0caf55f986a0fe3ad4dd3765498`, of 19 December 2026 (01:39 UTC),
which adds one Lean file and changes no other: the Lean development, the
paper's source and the programs. One earlier state of the paper is not
held: the repository's PDF of 18 December 2026 (04:27 UTC), which is the file
of the Zenodo record. It differs from the edition read only in the first
paragraph and the first item of Appendix A, where the earlier text says that
the Lean build is against Lean 4.34.1 and takes Theorem A from Tariolle's Lean
proof, and the later that it is at Lean `v4.35.0-rc2` and proves Theorem A
itself. No theorem statement, printed proof or label differs between the two.

**Standing.** A preprint that has not been peer reviewed; no outside review of
it was found. Its Acknowledgements (p. 22) say that the arguments, computations
and text were developed with Anthropic's Claude Opus 5.5, which also wrote and
ran the verification programs and the Lean code, and that the author is
responsible for the content. Most of its results use a height inequality from
OpenAI's Lean development for Beal's conjecture, which is itself unrefereed;
Theorem J(a) and Propositions 8.3 and 8.4 are elementary and do not. The
result pages distinguish the printed claims from the checked Lean statements.

Four graded reviews of statements of the paper's Lean tree are filed in the
evidence folder. They are reviews of Lean statements and not of the paper. Each
review's index page states its exposures and the grader's rulings. The graders
ruled immaterial the sentences on priority, on a proof sketch and on other
routes that the first three reviewed cuts carried, and the comments of the Lean
statement file. Each grader, in checking the cut against the pages, saw the
pages' own standing and review sentences, and the grader of the second Problem
393 review saw the first review's verdict there; each records that it set them
aside. Searches also returned rule text outside the permitted sections.
Each reviewer's and grader's context held a general instruction file on
writing style and tools. An independent grader found the disclosed exposures
immaterial in all four cycles
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/exposure_ruling|exposure ruling]]).

**The input.** The paper calls Proposition 2.1 its one deep input (p. 4). It is
a height inequality for a single algebraic point, which the paper names
`Cyclic.Global`, from the Lean development that OpenAI published with its
manuscript on Beal's conjecture ([openai/math](https://github.com/openai/math),
read at commit `d8a83e95f2784780115951f4e26343f0de305676`, of 15 December 2026,
07:46 UTC, whose `lean/lean-toolchain` pins Lean `v4.34.1`). In that
development `Global` is a definition, the inequality written as a proposition
(`OAI/NumberTheory/Beal/Cyclic/Global.lean`); the theorem `global_of_spectral`
(`Cyclic/Bridge.lean`) derives it from two hypotheses, of types
`SpectralInequality` and `LocalBridge`, and `inequality` in
`SpectralBound/Inequality.lean` has the first type. The paper uses the
inequality in two forms, and proves neither in print.

- Proposition 2.1 (p. 5), cited as Proposition 2 of A. Berish's note on the
  Brocard–Ramanujan equation, bounds a weighted sum over the primes of $X$ and
  $X-1$ by $\tfrac13\log|X|+5$. The paper reports a check of four constants
  against the Lean source and gives no proof.
- Proposition 8.1 (p. 10) is a bound of the same kind for a coprime triple
  $u+d=v$. The paper gives a proof outline (p. 11) and refers to the Lean
  theorem `height3` of its own tree for the rest.

**Results** (pp. 3--4 unless a page is given). For $n\ge2$, $f(n)$ is the least
$m\ge1$ such that $n!$ is a product of distinct positive integers whose least
and greatest differ by $m$.

- Theorem A: $n!+1=m^2$ only for $n=4,5,7$ (result page
  [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_a|theorem_a]]).
- Theorem B: $n!=x(x+1)$ only for $n=2,3$. Theorem C: $n!=x(x+1)(x+2)$ only
  for $n=3,4,5,6$.
- Theorem D: $f(n)=1$ exactly for $n\in\{2,3\}$ and $f(n)=2$ exactly for
  $n\in\{4,5,6,7\}$ (result page
  [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_d|theorem_d]],
  which also states Theorems B, C and G).
- Corollary E: the only solution of $a!\,b!=c!$ with $1\le a\le b\le c-2$ and
  $c-b\le4$ is $(6,7,10)$.
- Theorem F: $f(n)\to\infty$, with $f(n)\ge(1/23-o(1))\log n$ (result page
  [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_f|theorem_f]],
  which also states Proposition 8.1).
- Theorem G: $f(n)\ne3$ and $f(n)\ne5$ for every $n$, and $f(n)=4$ only for
  $n=8$.
- Theorem H: $f(n)\ge(0.0892-o(1))\,n$, and $f(n)>n/100$ for $n\ge10^{13}$.
- Theorem I: $f(n)=n-O(n^{1-c_1}\log n)$ with $c_1=0.13067/1.464$, so
  $f(n)/n\to1$ (result page
  [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_i|theorem_i]],
  which also states Theorem H and Proposition 8.3).
- Theorem J: (a) for $k\ge3$, $f(n)\le n-k$ when $k!$ divides $n+1$ with
  quotient $1$ or at least $k+1$, so $n-f(n)$ is unbounded; (b)
  $n-f(n)\le2\log_2n+\log_2\log_2n+1$ for all large $n$ (result page
  [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_j|theorem_j]],
  which also states Proposition 8.4).
- Theorem K: every solution of $n!+a^2=y^2$ in positive integers has
  $n<\max(8040,6a)$; there are $310$ solutions with $a\le10^4$.
- Theorem L: $P(n!\pm1)\ge(0.159-o(1))\,n\log n$ for the largest prime factor
  $P$, and $P(n!\pm1)>2n$ for $n\ge80{,}599$.
- Corollary 8.7 (p. 16): $a!\,b!=c!$ has finitely many solutions with
  $2\le a\le b\le c-2$ (result page
  [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/corollary_8_7|corollary_8_7]],
  which also states Corollary E).
- Proposition 8.10 (p. 17), a computation: $f(2^r)=2^r-2$ for $r=4$ and
  $6\le r\le14$. Conjectures 8.8 and 8.11 (p. 17): $n-f(n)=O(\log n/\log\log
  n)$, and $f(2^r)=2^r-2$ for every $r\ge6$.
- Proposition 9.3 (p. 20): the largest prime factor of $n(n+1)$ is at least
  $0.1596\log n-6.32$ for $n\ge e^{27}$ (result page
  [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/proposition_9_3|proposition_9_3]]).

**The proofs, by section.**

- Sections 2 to 4 (pp. 5--6) turn Proposition 2.1 into a bound for a product
  $X(X-1)$ that depends only on the multiplicities of its primes (Lemma 3.1),
  and write the loss for a factorial as a combination of eleven differences of
  Chebyshev's function (Lemma 4.1), so that the bound fails from an explicit
  cutoff on (Proposition 4.2).
- Sections 5 and 6 (pp. 7--8) clear the ranges below the cutoffs by residues
  modulo primes above the range and deduce Theorems A to D and Corollary E.
- Section 7 (pp. 8--10) treats the windows of width $3$, $4$ and $5$ shape by
  shape (Theorem G), with residue sieves up to $2\cdot10^9$.
- Section 8 (pp. 10--17) outlines the three-term bound, deduces Theorems F and
  H by pairing the factors of a window, adds a count of the powers of $2$ to
  get Theorem I, and then an argument with $\binom bn$ and Kummer's theorem to
  get Theorem J(b) and Corollary 8.7. Theorem J(a) is an elementary
  construction.
- Section 9 (pp. 18--20) proves Theorems K and L and Proposition 9.3.
- Appendix A (pp. 20--22) says which statements have Lean proofs.

**What the paper says is machine-checked.** Appendix A lists as formalized:
Theorems A, B and C with the cutoffs $10^6$, $10^6$ and $50{,}000$ in place of
$7{,}981$, $7{,}981$ and $26{,}053$, by a height bound for a consecutive pair
in place of Proposition 2.1 and kernel-checked scans of the finite ranges;
Theorem D and Corollary E; Proposition 8.1; the first sentence of Theorem F;
the limit $f(n)/n\to1$ of Theorem I; Theorem J(a); Theorem J(b) in the form
$n-f(n)\le(2+\delta)\log_2n$; Corollary 8.7; Propositions 8.3 and 8.9; and
asymptotic forms of Theorems K and L, the latter with the constant $0.12$. It
lists as proved on paper only: Proposition 2.1 with its constants; the cutoffs
$7{,}981$ and $26{,}053$ and the rate $1/23$; Theorems G and H; the error term
of Theorem I; the exact form of Theorem J(b); the thresholds and constants of
Theorems K and L; Proposition 9.3; and the computations, among them the
searches behind Theorem G and Proposition 8.10. The appendix says that A. V.
Sutherland has replayed OpenAI's development at the commit above with several
kernels, citing his page as updated on 15 December 2026. The
[[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/_index|card of that development]]
records what that page reports: checks of the Beal and Fermat challenge
statements of OpenAI's release, not of this paper's proofs.

**Formal evidence.** The
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/_index|evidence folder]]
holds the repository's tree at commit
`d2b5a0b45561d0caf55f986a0fe3ad4dd3765498`, of 19 December 2026 (01:39 UTC).
As fetched on 2026-12-18 the repository had no file for the module
`BrocardErdos.PairHeight`, which five modules import and which holds the step
from OpenAI's inequality to the height bound for a pair of consecutive
integers; that commit adds the file and changes nothing else. By a reading of
the tree at that commit, every import of one of the tree's own modules names a
file that is present, and `Solution.lean` holds the proofs of all 18 theorems
of `Challenge.lean`. On 21 December 2026 Plasma AI rebuilt the tree
at Lean `v4.35.0-rc2` offline on Linux. Comparator accepted all 18 theorems
with Lean's kernel and NanoDa. Each dependency closure replayed from an
empty environment with exactly `propext`, `Classical.choice` and `Quot.sound`.
The [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/replay_receipt_2|Linux receipt]]
records the check. The
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/replay_receipt|macOS receipt]]
records a separate run with Comparator's sandbox disabled.
Four graded statement reviews were made on 20 December, one for each of
Problems 398 and 373 and two for Problem 393. Each reviewer and grader
worked in a fresh context. The target
for Theorem A was found to state the theorem and to answer Problem 398 in full
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity/grade|grade]]).
The two targets for Corollaries 8.7 and E were found faithful, covering
Problem 373 in part
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_3/grade|grade]]).
Of the ten targets for Problem 393, eight were found faithful and two, those
for Theorem J(b) and Proposition 8.3, weaker than the paper's statements, so
that the review's verdict on the ten as put to it is refuted-as-stated; the
limit $f(n)/n\to1$ is among the eight
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_2/grade|grade]]).
A second review, on the pages as that grade corrected them and with the two
targets put in their weaker forms, found all ten faithful and Problem 393
answered in full on the reading its claim page gives, with the verdict
refutation-failed
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_4/grade|grade]]).
Plasma AI accepts the Lean proofs of Problem 398, the leading asymptotic
$f(n)\sim n$ for Problem 393 and the two-factor case of Problem 373.
The preprint's stronger bounds remain unverified here.
Two of the grades required corrections of wording in six
places of the reviewed pages, among them the first Covers sentence of the
Problem 373 claim page; the evidence folder lists the six.
The evidence folder also records what a reading found: the challenge
and the solution state the same 18 theorems, and the vendored OpenAI files
match their source apart from six listed lines.

An earlier version of the proofs, a folder `lean/` that the repository's
default branch held until its commit of 18 December 2026 (17:18 UTC), is
written for Lean 4.34.1 and takes Theorem A from F. Tariolle's Lean proof. It
carries the author's record of a run of 17 December 2026 that names only the
three standard axioms. It is not held and was not built here; the evidence
folder describes it.

**Registry.** Palomar registered Hartley's 18 theorems on 20 December
2026 as
[PALOMAR-2026-12-20-000080, version 1](https://data.palomar-registry.org/entries/PALOMAR-2026-12-20-000080-v1.json).
The record, read on 2026-12-21, reports checks by con-ron and NanoDa on
Lean `v4.35.0-rc2` at
[commit `e7309fdd31d43af9bf713ee5cbfb9cfec960f097`](https://github.com/jon-hartley/brocard-ramanujan-erdos393/tree/e7309fdd31d43af9bf713ee5cbfb9cfec960f097/palomar).
The SHA-256 digests it gives for `Challenge.lean` and `Solution.lean`
match both that commit and the held archive. The registered tree splits
the certificates for Theorems B and C into smaller parts. The only other
changes are to the generator and the README. The local replay covers the
held tree alone. Proposition 9.3 on Problem 368 has no target in either
tree.

The following entries record related claims on the same problems.

- `PALOMAR-2026-12-15-000042`, M. V. Prizmic, published 15 December 2026
  (14:28 UTC), from `markprizmic1-source/erdos393-lean`: the theorems
  `Erdos393.erdos_393`, that $f(n)\to\infty$, and
  `Erdos393.erdos_393.variants.infinitely_often_one`, which states that
  $f(n)=1$ for only finitely many $n$.
- `PALOMAR-2026-12-15-000022`, M. V. Prizmic, published 15 December 2026
  (07:13 UTC), from `markprizmic1-source/erdos373-lean`, and
  `PALOMAR-2026-12-15-000036`, M. Guillabert, published 15 December 2026
  (12:34 UTC), from `max-otc/crx-erdos-373`: each the theorem
  `Erdos373.erdos_373`, the whole of Problem 373.
- `PALOMAR-2026-12-18-000163`, A. Berish, published 18 December 2026 (18:45
  UTC), from `alex-berish/maths`: the theorems `Brocard.indices` and
  `Brocard.pairs`, for $n!+1=m^2$.
- `PALOMAR-2026-12-18-000178`, F. Tariolle, published 18 December 2026 (21:13
  UTC), from `Tariolle/brocard-ramanujan`: the theorem `Erdos398.erdos_398`.
- `PALOMAR-2026-12-19-000145`, S. Mahajan, for the
  [[factorials_binomials/mahajan_2026_suranyi_conjecture/suranyi|two-factor case of Problem 373]].
- `PALOMAR-2026-12-19-000203`, C. Tavolieri, for
  [[factorials_binomials/tavolieri_2026_factorial_separation_from_perfect_powers_in_lean_4/brocard_pairs|the three Brocard pairs]].
- `PALOMAR-2026-12-19-000260`, S. Kearney, for
  [[factorials_binomials/kearney_2026_how_close_can_the_factors_of_a_factorial_be/theorem_1|divergence and finiteness at width one]].
- `PALOMAR-2026-12-19-000329`, D. Goel, for a
  [[factorials_binomials/goel_2026_brocards_1876_problem_solved_only_three_solutions_exist/_index|conditional Lean reduction]]
  of the Brocard equation.

The four entries of 19 December were read on 2026-12-20. The registry's
checks of these related claims were not replayed here.

The Lean statements were compared with the paper, and several are narrower
than the printed theorems, as the result pages say. `f393 n` is the least $K$
such that some interval $[a,a+K]$ with $a\ge1$ contains a set of at least two
distinct natural numbers with product $n!$; for $n\ge2$ this is the $f(n)$ of
Problem 393, since the least and greatest elements of such a set give an exact
spread at most $K$. It is $0$ for $n\le1$, where no such set exists. That
comparison is the card's own; the graded statement reviews are in the
evidence folder.

**Relation to earlier work.** The public records named below were read on
2026-12-18. Each work that has a card here is linked to it, and the card says
what was read; the proofs in the others were not read. A commit date is the
date its author recorded, not a date of public posting.

- *The input.* In OpenAI's repository the merge that adds a Lean proof of the
  abc conjecture
  ([[diophantine_problems/openai_2026_abc_conjecture_lean/_index|card]]) is
  dated 12 December 2026 (17:28 UTC), and the merge that adds the Lean proof
  of Beal's conjecture
  ([[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/_index|card]]),
  with the height inequality, 15 December 2026 (07:46 UTC); the paper gives
  14 December, the date in that merge's title.
- *Theorem A.* The paper credits Berish, Hotta and Tariolle with earlier
  arguments from the same inequality (p. 1). Berish's three Zenodo records
  were created on 15 December 2026: a note (09:21 UTC) that assumes a dihedral
  height comparison and local estimates of OpenAI's manuscript and reaches
  $n<10^7$; a Lean development (11:25 UTC) by a different, cyclic comparison,
  with $n<49{,}152$, certificates for the smaller $n$, and Lean 4.34.1 named as
  its toolchain; and version 2 of the note (12:34 UTC), which replaces the
  dihedral argument by the cyclic one
  ([[factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/_index|note]],
  [[factorials_binomials/berish_2026_lean_4_proof_brocard_ramanujan_problem_erdos_398/_index|Lean development]]).
  Tariolle's repository, whose first commits are dated 15 December 2026,
  holds a Lean proof with the cutoff $10^6$, also on Lean 4.34.1
  ([[factorials_binomials/tariolle_2026_lean_proof_brocard_ramanujan_conjecture_erdos_398/_index|card]]).
  Hotta's preprint, the paper's reference [19], was registered on 15 December
  2026 (13:26 UTC); it is a paper proof with the cutoff $8000$
  ([[factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/_index|card]]).
  Three further records claim the same three solutions.
  D. Goel's Zenodo record of that day (12:52 UTC), which the paper cites for
  $n!+A=y^2$ with $1\le|A|\le10$, uses a twelfth-root construction over
  $\mathbb Q(\sqrt3)$ and rests on a theorem of OpenAI's manuscript on the
  Erdős–Mollin–Walsh conjecture; its Lean proof takes a corollary of that
  theorem and of further results of the manuscript as one of three
  hypotheses
  ([[factorials_binomials/goel_2026_brocards_1876_problem_solved_only_three_solutions_exist/_index|card]]).
  Minh Khoa Pham's manuscript *Spectral Height Bounds for Kummer Shifts*, in
  the repository
  [robertkohahimn/kummer-spectral-diophantine](https://github.com/robertkohahimn/kummer-spectral-diophantine),
  whose first commit is dated 15 December 2026 and names no author in its
  source, was posted to Hexagon as
  [2612.03202](https://hexagonmath.org/2612.03202) on 17 December 2026 (03:30
  UTC); it states its results under that theorem and further lemmas of the
  same manuscript. Mark Stander's Hexagon manuscript
  [2612.02337](https://hexagonmath.org/2612.02337), *A spectral approach to
  the Brocard–Ramanujan problem*, first posted on 15 December 2026 (11:46
  UTC), states the same three solutions under an assumed spectral height
  inequality, by its abstract as read on 2026-12-18. The paper cites neither
  of these two manuscripts, and neither was read.
- *Theorems B and K.* The paper says (p. 4) that Theorem B also follows from
  Proposition 4.2 of Hotta's preprint, which does not state it
  ([[factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/proposition_4_2|result page]]),
  and that Hotta's Theorem 1.6 reports the same $310$ solutions with
  $a\le10^4$
  ([[factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/theorem_1_6|result page]]).
- *Theorem F.* The paper credits Luca with $f(n)\to\infty$ under the abc
  conjecture and Kosters with its Lean derivation from OpenAI's abc theorem.
  Kosters's repository
  ([[factorials_binomials/kosters_2026_formal_conjectures_proofs/_index|card]])
  has a theorem `erdos_393`, in a commit dated 14 December 2026 (UTC), that
  takes an explicit abc bound as a hypothesis, and a separate file
  `bridge/Bridge.lean`, in a commit of the same day, that fills the
  hypothesis from the statement of `explicit_abc_bound` in OpenAI's challenge
  file, where its proof is a placeholder; with the imports as written, the
  bridge does not rest on OpenAI's proof of that theorem. The paper does not
  cite M. V. Prizmic's
  repository `erdos393-lean`
  ([[factorials_binomials/prizmic_2026_erdos_problem_393_unconditionally_lean_4/_index|card]]),
  whose one commit is dated 12 December 2026 (21:53 UTC); it states
  $f(n)\to\infty$ in Lean, in the form of the Formal Conjectures statement
  file, from OpenAI's proof of abc and D. Veljjanoski's Lean proof of Luca's
  implication.
- *Theorems I and J(b).* Under the abc conjecture, Terence Tao sketched
  $f(n)=n-O(\log n)$ in the problem's thread in September 2025, and D.
  Turturean's write-up of 3 May 2026 claims $n-O(\log n)\le f(n)\le n-2$
  ([[../wiki/problems/factorials_binomials/E0393/claims/2026_05_03_turturean|claim page]]);
  the paper cites neither. Theorem J(b) states that bound with no hypothesis
  and with the constant $2$. Kearney's
  [[factorials_binomials/kearney_2026_how_close_can_the_factors_of_a_factorial_be/theorem_3|Theorem 3]]
  of 12 December claims $f(n)\sim n$ using OpenAI's abc theorem. His
  [[factorials_binomials/kearney_2026_radicals_gaps_and_consecutive_products/theorem_8|Theorem 8]]
  of 14 December claims the logarithmic estimate with leading constant
  $1$ by the same input. Hartley's proof avoids abc.
- *Corollary 8.7.* The paper credits Prizmic and max-otc with Lean
  derivations of all of Problem 373 from OpenAI's abc theorem (pp. 4, 16).
  It cites Luca's paper of 2002 for the deduction; the deduction for Problem
  373 is in Luca's paper of 2007
  ([[../wiki/problems/factorials_binomials/E0373/claims/2007_11_01_luca|claim page]]).
  Prizmic's Zenodo record was created on 12 December 2026 (19:51 UTC) and
  carries the publication date 13 December; the first commit of his repository
  `erdos373-lean` is dated 12 December 2026 (19:49 UTC)
  ([[factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/_index|card]]).
  The first commit of the repository `max-otc/crx-erdos-373`, whose README is
  signed by Max Guillabert, is dated 12 December 2026 (21:02 UTC)
  ([[factorials_binomials/guillabert_2026_crx_erdos_373/_index|card]]).
- *Theorem L.* The paper credits Kosters with $P(n!+1)/n\to\infty$ in Lean
  from abc, and Prizmic's Zenodo record lists the same statement. The
  manuscript on Kummer shifts named above states, under its hypothesis,
  $\liminf P(n!\pm1)/(n\log n)\ge(5-\sqrt{10})/9$, about $0.204$, a larger
  constant than the $0.159$ of Theorem L.
- *Proposition 9.3.* The paper says (p. 20) that OpenAI's abc theorem gives
  $F(n)\ge(1-o(1))\log n$ with a constant that is only existential. The same
  release also holds an effective estimate, `log_radical_bound` and
  `explicit_abc_bound` in `OAI/NumberTheory/ABC/Effective/Main.lean`, with an
  explicit height threshold, which the paper does not mention.

The search of 2026-12-18 covered arXiv, Zenodo, erdosproblems.com's pages for
Problems 368, 373, 393, 398 and 977 and the works the paper cites, and that of
2026-12-19 the Palomar registry. It found no earlier statement of the list in
Theorem C, of Theorem G, of the construction in Theorem J(a), or of the bound of
Proposition 9.3.
It does not establish that none exists.

**What it does not give.** No threshold for Theorem J(b), which holds for all
sufficiently large $n$, and no bound on the finitely many solutions of
Corollary 8.7. No lower bound for $n-f(n)$ above $2$ that holds for all large
$n$, and no decision between the orders $\log n/\log\log n$ and $\log n$ for
its upper envelope. Nothing on
[[../wiki/problems/factorials_binomials/E0373/_index|Problem 373]] with three
or more factorials. Its Theorem L is titled the factorial case of Problem 977;
[[../wiki/problems/arithmetic_functions/E0977/_index|Problem 977]] asks about
$P(2^n-1)$, which Stewart settled, and Theorem L concerns the separate
question about $P(n!\pm1)$.

**License.** `paper/LICENSE` in the repository, read 2026-12-18 at the commit
above, puts the paper's source and PDF under the Creative Commons Attribution
4.0 International License, "© 2026 Jonathan S. Hartley", and the Zenodo
record, read the same day, names the same license; so the term is CC-BY-4.0.
The repository's root `LICENSE` puts the code under the Apache License 2.0.

**Read status.** Claims checked for Theorems A to L, Corollaries E and 8.7 and
Propositions 2.1, 8.1, 8.3, 8.4 and 9.3, read clause by clause on the print.
The proofs were read for their structure and their explicit constants, and no
finite computation of the paper was rerun for this card. That reading found no
counterexample to a statement about products of two or more factors. It found
places where the printed derivation does not deliver an explicit constant,
threshold or clause as stated, which the result pages
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_i|theorem_i]]
and
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_j|theorem_j]]
set out. It checked neither Proposition 2.1 nor Proposition 8.1 against the
Lean source they are taken from. The results are recorded as stated, not as
verified here.

Source: <https://github.com/jon-hartley/brocard-ramanujan-erdos393>.

**Bears on.**

- [[../wiki/problems/factorials_binomials/E0393/_index|#393]]: Theorems D, F,
  I and J are the paper's claimed answer, $f(n)\sim n$ with $n-f(n)$ unbounded
  and $O(\log n)$.
- [[../wiki/problems/factorials_binomials/E0398/_index|#398]]: Theorem A is
  the problem's statement with the answer yes.
- [[../wiki/problems/factorials_binomials/E0373/_index|#373]]: Corollary 8.7
  is the case of two factorials, and Corollary E the solutions with
  $c-b\le4$.
- [[../wiki/problems/arithmetic_functions/E0368/_index|#368]]: Proposition 9.3
  is an explicit lower bound of order $\log n$ for the largest prime factor
  of $n(n+1)$.
