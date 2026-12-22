---
name: problems/divisors/E0018
title: Problem 18
desc: |
  Every integer from $1$ to $n!$ is a sum of at most
  $C(\log n)^3\log\log(n+16)$ distinct positive divisors of $n!$ for
  an absolute $C$ and all $n\ge2$. This answers all three questions
  about the number of divisors needed.
tags:
- Number theory
- Divisors
- Factorials
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:32:36Z
---

# Problem 18

[[problems/divisors/_index|..]]

[[problems/divisors/E0018/claims/_index|claims/]]: The 6 claim pages of Problem 18, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** We call $m$ practical if every integer $1\leq n<m$ is the sum of
distinct divisors of $m$. If $m$ is practical then let $h(m)$ be such that
$h(m)$ many divisors always suffice.

Are there infinitely many practical $m$ such that

$$
h(m) < (\log\log m)^{O(1)}?
$$

Is it true that $h(n!)<n^{o(1)}$? Or perhaps even $h(n!)<(\log n)^{O(1)}$?

**Status.** Yes to all three questions. The account
[[problems/divisors/E0018/claims/2026_11_26_vinnor|vinnor]]
proves $h(n!)\ll(\log n)^3\log\log(n+16)$. The factorials themselves
give infinitely many practical $m$ with $h(m)<(\log\log m)^4$.
[[problems/divisors/E0018/claims/2026_09_16_jenw1n|Kruer and Kohlmeyer (JenW1N)]]
proved $h(n!)<n^{o(1)}$ earlier. Howe, Huffman, Kohlmeyer and Kruer
made the first claim of a polylogarithmic factorial bound, with
exponent nine.

**Source.** [erdosproblems.com/18](https://www.erdosproblems.com/18), accessed
2026-09-27 (OPEN; last edited 11 April 2026; Comments (7); Proof claims (3): the
Conjectures.io result posted by erdosproblems.com owner on 27 September 2026 as
unverified, van Doorn 16 September 2026, Price 24 July 2026), and the
Conjectures.io record
[conjectures.io/results/e93a2766-4c70-4564-b565-d0c556f35929](https://conjectures.io/results/e93a2766-4c70-4564-b565-d0c556f35929),
accessed 2026-09-28 (Lean Verified 16 September 2026; Review Approved 16
September 2026; Certified 17 September 2026; Reward Paid). Cite as: T. F. Bloom,
Erdős Problem #18, https://www.erdosproblems.com/18, accessed 2026-09-27.

**References.**

- [Er81h] Erdős, P., Some problems and results on additive and multiplicative
  number theory. Analytic number theory (Philadelphia, Pa., 1980) (1981),
  171-182.
- [ErGr80] Erdős, P. and Graham, R. L., Old and new problems and results in
  combinatorial number theory. Monographies de L'Enseignement Mathématique
  28, Université de Genève, Geneva, 1980; pp. 37--38 (cited from Hughes 2026
  for $h(n!)\le n$ and the two factorial questions).
- [Vo85] Vose, Michael D., Egyptian fractions. Bull. London Math. Soc. (1985),
  21-24.
- [Vo84] Vose, M. D., Integers with consecutive divisors in small ratio. J.
  Number Theory 19 (1984), no. 2, 233--238 (the van Doorn note's citation for
  the $(\log m)^{1/2}$ construction, where erdosproblems.com cites [Vo85]; the
  attribution is not resolved).
- [Yo92] Yokota, H., On a sum of divisors. Canad. Math. Bull. 35 (1992), no.
  3, 423--430 (Corollary 1, cited from the van Doorn note).
- [TeYo90] Tenenbaum, G. and Yokota, H., Length and denominators of Egyptian
  fractions, III. J. Number Theory 35 (1990), 150--156 (Lemma 4; cited from
  Hughes 2026).
- [Yo95] Yokota, H., On a knapsack problem involving divisors of $n!$. Res.
  Bull. Hiroshima Inst. Tech. 29 (1995), 25--28 (cited from Hughes 2026).
- [Hu26] Hughes, S. D., Sums of distinct divisors of factorials.
  Integers 26 (2026), A140, as listed in the
  [arXiv record](https://arxiv.org/abs/2609.10902v2) of 9 December 2026.
  The
  [[../library/divisors/hughes_2026_sums_distinct_divisors_factorials/_index|library card]]
  covers version 1 of 9 September 2026.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/18.lean)
as `Erdos18.erdos_18a`, `erdos_18b` and `erdos_18c` (all `research open` in the
file at the linked commit of 18 September 2026, on 2026-09-27 the last to touch
the file on the default branch; the docstring of `erdos_18c` attaches the prize
to the third question, whereas erdosproblems.com attaches it to the first).
There `practicalH n` is the supremum over $1\le m\le n$ of the least size of a
set of divisors of $n$ with $m$ among its subset sums, a fresh set for each $m$.
Part (b) is proved in Lean: the Conjectures.io file closes
`Bounty.target : fcTypeOfName% "Erdos18.erdos_18b"`, whose type is
`True ↔ ∀ (ε : ℝ), 0 < ε → ∀ᶠ (n : ℕ) in Filter.atTop, ↑(Erdos18.practicalH n.factorial) < ↑n ^ ε`
(Conjectures.io's source type hash check passed; permitted axioms `propext`,
`Quot.sound`, `Classical.choice`; a single kernel, the Nanoda second kernel not
run); details on
[[../library/divisors/jenw1n_2026_lean_proof_erdos_problem_18b/target|its result page]].
Part (a) has an author-side Lean formalization,
`SDS.infinitely_many_divisor_representable` (van Doorn, formalized by Aristotle,
`import Mathlib`, Lean v4.28.0), whose statement implies the right side of
`erdos_18a` with $C=3$. An
[outside build record](https://isitsolved.com/lean/receipts/5b50ade54562)
of 29 November 2026 reports a Lean deduction with copied definitions.
Howe and coauthors give Lean statements for all three parts, also with
copied definitions. In Lean the account vinnor proves two bounds
directly for each target sum,
[[../library/divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/erdos18_alpha5|the fifth-power bound]]
and
[[../library/divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/theorem_1_1|the prime-field bound]].
The deductions for $h$ are given below. DarkWingMcQuack's Lean
submission imports formal-conjectures and addresses `erdos_18c`.

## Current assessment

**All three questions.** For each $n\ge2$ and $1\le t\le n!$,
vinnor constructs a set of positive divisors of $n!$ with sum $t$.
The set may depend on $t$. Taking the maximum of the minimum sizes
over the targets gives

$$
h(n!)\le C(\log n)^3\log\log(n+16)=o((\log n)^4).
$$

Thus $h(n!)<(\log n)^4$ for all sufficiently large $n$, giving (c).
Every fixed power of $\log n$ is $o(n^\varepsilon)$ for every
$\varepsilon>0$, giving (b). The representations prove practicality.
Since $2^{n-1}\le n!\le n^n$, we have $\log\log(n!)\sim\log n$.
Hence $h(m)<(\log\log m)^4$ for all sufficiently large factorials
$m=n!$, giving (a).

**The question.** The erdosproblems.com formulation (accessed 2026-09-27; last
edited 11 April 2026) defines $h(m)$ for practical $m$ and asks three things:
(a) are there infinitely many practical $m$ with $h(m)<(\log\log m)^{O(1)}$; (b)
is $h(n!)<n^{o(1)}$? (c) is even $h(n!)<(\log n)^{O(1)}$?
Two erdosproblems.com clarifications fix the reading. The discussion of
3 February 2026 (a comment of 11:51 answered at 12:16) settles that a
fresh set of divisors may be chosen for each target $m$,
which is how the formal definition reads; erdosproblems.com's range $1\le n<m$
differs from the formal $1\le m\le n$ only by the one-divisor representation of
$m$ itself. The prize remark wavered: the discussion of 30 and 31 October 2025
and 8 December 2025 debated whether the prize of [Er81h] concerns the first
question or $h(n!)$, and on 11 April 2026 the page went through two hedged
versions within twenty seconds (the first rendering the target as $h(n!)$, the
second attaching the prize to the first question while noting that the
attribution was unclear and pointing to the comments) before the current text,
which attaches the prize to the first question without a hedge; the
formal-conjectures docstring that attaches it to the third question reflects the
earlier reading.

**Part (b): fidelity and acceptance.** The statement Conjectures.io verified is
the formal-conjectures `erdos_18b` with its answer marker filled as `True`: for
every real $\varepsilon>0$, for all sufficiently large $n$ (`∀ᶠ … in atTop`),
$h(n!)<n^{\varepsilon}$ with a real power of the cast. `practicalH` is $h$ under
the fresh-set reading, so this is exactly question (b), and it says nothing
about $(\log n)^{O(1)}$ or about general practical $m$. In the accepted file,
`theorem exact_target_type` at line 4 proves by reflexivity that the target type
is this proposition; `theorem target` at line 14040 closes it by applying
`erdos18b_of_weighted_dyadic_mixing` to `weighted_dyadic_mixing`, where
`WeightedDyadicMixing` (line 2472) is a Fourier-decay property of product
measures built from sets of odd integers on the cyclic groups $\mathbb Z/2^J$,
`erdos18b_of_weighted_dyadic_mixing` (line 2580) derives the target from it and
`weighted_dyadic_mixing` (line 14011) proves it in the same file. The
14,043-line file contains no `import`, `sorry`, `axiom`, `native_decide`,
`set_option`, `unsafe`, `implemented_by` or `opaque`; it has 806 theorems and 99
definitions, and of the formal-conjectures names it uses only
`Erdos18.practicalH`, `Erdos18.factorial_isPractical` (proved without `sorry` in
the formal-conjectures file) and the target name. The accepted file is the
record's solution download, `Main.lean`, which the task bundle wraps into the
`Solution.lean` and `Bounty.target` that the verification report names; its
provenance is on
[[../library/divisors/jenw1n_2026_lean_proof_erdos_problem_18b/jenw1n_2026_lean_proof_erdos_problem_18b|the JenW1N source record]].
The definitions of `subsetSums` and `fcTypeOfName%` are among those the replay
below found identical to the task's; the two formal-conjectures commits that the
task bundle and the run pin are not reachable in the public repository;
Conjectures.io builds the task's commit from a public formal-conjectures commit
and an audit patch, which this corpus's replay reproduced exactly.
Conjectures.io's reviewers state that no fresh Lean replay was performed, and
its verdict rests on a single kernel; its kernel check, review, certification
and payment are reported, not counted. Acceptance rests on this corpus's rebuild
of the file on the repository's pinned toolchain (Lean v4.34.1), its kernel
replay of everything the target depends on with only `propext`,
`Classical.choice` and `Quot.sound`, as for the Conjectures.io proofs recorded
for Problems 14, 96, 653 and 859, and a graded fresh-context review of
2026-11-29 that found the target to be the second question; no refereed
publication exists, and the erdosproblems.com curator's post of 27 September
2026 on the erdosproblems.com proof-claims tab is explicitly not a verification.
The result is recorded as an accepted partial claim on
[[problems/divisors/E0018/claims/2026_09_16_jenw1n|its claim page]].

**Part (a) with a quadratic bound.** Price and, separately, van Doorn
and GPT-6 Astra Pro claim a stronger estimate for infinitely many
practical numbers, without requiring them to be factorials.
(i) Price, 24 July 2026 (made with GPT-5.6 Sol Pro,
as the claim states): $h(n)\ll(\log\log n)^2$ for infinitely many practical $n$;
the write-up sits behind an Overleaf read link whose text this corpus does not
have; per the comment of 6 August 2026 the argument rests on Bourgain's
arbitrary-modulus multilinear exponential-sum theorem (J. Anal. Math. 106
(2008), Theorem (**), whose size hypothesis the CRAS announcement omits) and a
modular-lifting lemma, and that comment reports a third-party Lean certification
of the elementary layer (repository `scottdhughes/erdos18-lean-certification`,
Lean v4.32.2, 15 theorems) whose README states that it does not certify a
solution. Card:
[[../library/divisors/price_2026_sparse_divisor_sums/_index|price_2026_sparse_divisor_sums]].
(ii) van Doorn and GPT-6 Astra Pro, 16 September 2026:
[[../library/divisors/doorn_2026_practical_numbers_egyptian_fractions/theorem_1_1|Theorem 1.1]],
infinitely many practical $n$ with $h(n)\le c_0(\log\log n)^2$, $c_0=14/\log2$,
via
[[../library/divisors/doorn_2026_practical_numbers_egyptian_fractions/proposition_4_1|Proposition 4.1]]
(for every $x\ge x_0$ and odd prime $p_*$ a practical $n\in[x,x^2)$ with
$2^E\parallel n$, $p_*\nmid n$ and $h(n)\le c_0(\log\log x)^2-1$), an elementary
route (a Cauchy–Schwarz and Plancherel character-sum criterion in place of
Bourgain) that the note, by its own account 80–90% AI-generated, presents as a
simplification of (i); this corpus has not built the Lean file
(`import Mathlib`, Lean v4.28.0, formalized by Aristotle, `#print axioms` lines,
no `sorry`). The erdosproblems.com discussion (25 July 2026) notes that such a
bound would improve Problems 293 and 304, and the note claims those improvements
(below). erdosproblems.com showed OPEN and no outside acceptance is documented;
Plasma AI's internal review graded the van Doorn proof sound (Proof coverage
below);
[[problems/divisors/E0018/claims/2026_09_16_van_doorn|van Doorn's claim page]]
stays claimed until Plasma AI signs off, as does
[[problems/divisors/E0018/claims/2026_07_24_price|Price's claim page]]; both are
partial claims covering the first question only.

**Part (c).** The earliest claim of a polylogarithmic bound on $h(n!)$ is
[[problems/divisors/E0018/claims/2026_11_01_howe_et_al|Howe and coauthors' ninth-power estimate]]
of 1 November 2026. They use harmonic shifts to combine short sums of
divisors modulo powers of two. On 26 November
[[problems/divisors/E0018/claims/2026_11_26_vinnor|vinnor]]
posted a proof of $h(n!)\ll(\log n)^5$ and on 27 November the sharper
bound above. The sharper proof represents digits by matching residues
in a product of prime fields. Each digit costs
$O((\log n)^2\log\log(n+16))$ summands. A mixed-radix expansion uses
$O(\log n)$ digits and a final quotient handled by recursion.
Also on 27 November
[[problems/divisors/E0018/claims/2026_11_27_darkwingmcquack|DarkWingMcQuack]]
claimed a fifth-power estimate using shifted families of binary digits.

The bound in (b) improves the earlier estimates $h(n!)<n$ (the
erdosproblems.com remark, attributed by Hughes to [ErGr80], pp. 37--38),
$h(n!)\ll_\eta n/(\log n)^{1/2-\eta}$ ([TeYo90], Lemma 4, and [Yo95])
and $h(n!)\le(2\log2+o(1))\,n/\log n$
([[../library/divisors/hughes_2026_sums_distinct_divisors_factorials/theorem_1|Hughes, Theorem 1]],
version 1, 9 September 2026). The lower bound $h(n!)\gg(\log n)^2$
([[../library/divisors/hughes_2026_sums_distinct_divisors_factorials/remark_6|Hughes, Remark 6]])
shows that any answer to (c) has exponent at least $2$.

**A dyadic route to part (c).**
[[theory/number_theory/L63_polylogarithmic_dyadic_representatives/_index|L63]]
proves, at tier 0, that polylogarithmically short representatives modulo
$2^k$ in a factorial with index $k(\log k)^{O(1)}$ and polylogarithmic
height exponent would imply $h(n!)=(\log n)^{O(1)}$. Its proof handles
lifting and distinctness. The accepted construction for part (b) has a
larger factorial index; shrinking its separated-digit construction to the
required index loses every fixed positive nonconcentration exponent, by
the author-recorded counting result
[[theory/number_theory/L64_factorial_digit_entropy/_index|L64]]. The
[[research/erdos_18/dyadic_representative_route|editable route]] records
this obstruction and the unproved local construction.
[[theory/number_theory/L66_divisor_residue_spread/_index|L66]] gives an
elementary concentration bound for the full odd-divisor law and proves
that polynomial quantitative bounds in the weighted mixing theorem would
suffice. Those parameter bounds remain unproved.
[[theory/number_theory/L53_divisor_product_collision_criterion/_index|L53]]
gives a bilinear alternative to the source's exponential Fourier conversion,
conditional on a collision estimate modulo powers of two for
products of a few odd divisors of a factorial, which is unproved and does
not follow from nonconcentration alone. These tier-0 results do not settle
part (c). Howe and coauthors discuss L63, L64 and L66 in Section 1.
Their proposed additive argument lets the entropy rate tend to zero.

**Search scope, 2026-09-27 to 2026-09-28.** erdosproblems.com: the problem page,
its history page, the discussion (7 comments), the proof-claims tab (3 claims)
with the comment panels of the three claims, and the proof-claims tabs of
Problems 304 and 293 (both empty); the community database (entry 18: status
open, last update 2025-08-31, formalized 2026-03-15, prize recorded as none);
conjectures.io: the results list (no other Problem 18 entry), the problem
listing (no 18-a or 18-c task), the problem page, the record, its solution page
and download, the task bundle files in `conjectures-tasks`, the contribution
index and the blog index; formal-conjectures `main` and the GitHub API for the
two pinned commits; GitHub `Woett/ChatGPT-s-note-on-Erdos18` (PDF, TeX, Lean;
four commits, all 2026-09-16) and `scottdhughes/erdos18-lean-certification`;
arXiv HTML searches for "practical numbers" (25 newest) and "distinct divisors"
with practical, author searches for van Doorn and Price (neither note is on
arXiv) and the abstract pages 2609.10902 and 2609.25446. Not searched:
MathSciNet, zbMATH, Google Scholar, Crossref, X, the OEIS page A005153.

**Standing on 2026-10-06.** erdosproblems.com showed OPEN with seven comments
and three proof claims (Price, van Doorn, and erdosproblems.com owner's
unverified repost of the Conjectures.io result), none with a claim comment after
6 August 2026; the Conjectures.io record was Lean verified, review approved,
certified and paid; formal-conjectures held `erdos_18a`, `erdos_18b` and
`erdos_18c` as `research open`; the community database recorded the problem
open; no Palomar entry and no conjectures.io task existed for parts (a) or (c).

**November submissions.** The comparison on 2026-12-20 covered the
Justin Sun Prize and LeftToSolve submissions, the two GitHub projects,
the Hexagon abstracts and the outside build record for part (a). The
[[problems/divisors/E0018/claims/2026_11_26_vinnor|claim page for vinnor]]
records the checks of both quantitative Lean theorems. The proofs
by Howe and coauthors and by DarkWingMcQuack remain unverified here.

**Proof coverage.** Author-recorded reconstructions of Hughes's Theorem 1 and
Remark 6 and of the van Doorn note's chain from Lemma 3.1 to Theorem 1.1 (the
latter labeled claimed) are filed in
[[research/erdos_18/_index|the Problem 18 research folder]]. Each
reconstruction page, as it stood on 2026-09-28, has a focused independent
review, and a distinct grade of the same date passed all ten reviews
([[research/erdos_18/evidence/verify/_index|the review records]]): every page
was found faithful to its source, five of them with corrections that were then
applied, and every argument sound as reconstructed, the later van Doorn steps
taking the earlier ones as claimed inputs. These internal reviews assign no
tier. The six van Doorn reviews together cover the note's proof of Theorem 1.1,
every step graded sound; van Doorn's claim stays claimed until Plasma AI signs
off. Plasma AI rebuilt JenW1N's proof of part (b) on Lean v4.34.1
and replayed the target in the kernel from an empty environment.
Acceptance is independent of Conjectures.io's check and review.
The local criterion and counting obstruction for part (c) are
author-recorded, outside those reviews' scope. The folder's
[[research/erdos_18/connections|connections page]] holds author-recorded
research on carrying the reconstructed mechanisms to Problems 304, 293 and 1099
and on the limits of the note's extension step; it is not a claim. The route
through the erdosproblems.com discussion's proposed divisor-gap bound for
$\mathrm{lcm}(1,\dots,x)$ is
[[research/leads/lcm_divisor_gap_greedy_route/_index|the divisor-gap lead]],
whose hypothesis no result proves and no claim settles.

## Known results

- Part (b), proved: for every $\varepsilon>0$, $h(n!)<n^{\varepsilon}$ for
  all sufficiently large $n$
  ([[../library/divisors/jenw1n_2026_lean_proof_erdos_problem_18b/target|the accepted target]]);
  a Lean proof accepted by Conjectures.io (record `e93a2766-…`, solver
  handle JenW1N, kernel-verified 16 September 2026, review approved 16
  September, certified 17 September 2026, bounty paid; axioms `propext`,
  `Quot.sound`, `Classical.choice`; a single kernel; no write-up; rebuilt
  and replayed in the kernel by this corpus). Scope: the second question
  only; claim page
  [[problems/divisors/E0018/claims/2026_09_16_jenw1n|JenW1N 2026]].
- Part (a), claimed, graded sound by Plasma AI's internal review with its
  sign-off pending: infinitely many practical $n$ with
  $h(n)\le c_0(\log\log n)^2$, $c_0=14/\log2$
  ([[../library/divisors/doorn_2026_practical_numbers_egyptian_fractions/theorem_1_1|van Doorn and GPT-6 Astra Pro, Theorem 1.1]],
  16 September 2026, from
  [[../library/divisors/doorn_2026_practical_numbers_egyptian_fractions/proposition_4_1|Proposition 4.1]];
  author-side Lean formalization, not built by this corpus), simplifying and
  making explicit the claim $h(n)\ll(\log\log n)^2$ of
  [[../library/divisors/price_2026_sparse_divisor_sums/_index|Price, 24 July 2026]]
  (AI-generated, Overleaf read link, resting on Bourgain's exponential-sum
  theorem; elementary layer kernel-checked by a third party on 6 August 2026).
  Either would answer the first question affirmatively and improve Vose's
  $(\log m)^{1/2}$; the erdosproblems.com label was OPEN. Claim pages:
  [[problems/divisors/E0018/claims/2026_09_16_van_doorn|van Doorn and GPT-6 Astra Pro 2026]]
  and [[problems/divisors/E0018/claims/2026_07_24_price|Price 2026]].
- Applications of the same construction, claimed and not accepted:
  $N(b)\le2c_0(\log\log b)^2$ for all large $b$
  ([[../library/divisors/doorn_2026_practical_numbers_egyptian_fractions/theorem_1_2|Theorem 1.2]],
  Problem 304) and $v(k)\ge\exp\exp\sqrt{k/(2c_0)}$ for all large $k$
  ([[../library/divisors/doorn_2026_practical_numbers_egyptian_fractions/theorem_1_3|Theorem 1.3]],
  Problem 293); the erdosproblems.com proof-claims tabs of 304 and 293 were
  empty on 2026-09-27.
- Part (c) and its consequences for (a) and (b). On 1 November 2026
  [[../library/divisors/howe_et_al_2026_harmonic_dyadic_shifts_short_sums_factorial_divisors/theorem_1|Howe and coauthors]]
  claimed $h(n!)\ll(\log n)^9$. The account vinnor proved
  [[../library/divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/erdos18_alpha5|a fifth-power bound]]
  on 26 November and
  [[../library/divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/theorem_1_1|the sharper bound]]
  $h(n!)\ll(\log n)^3\log\log(n+16)$ on 27 November.
  [[../library/divisors/darkwingmcquack_2026_short_sums_distinct_divisors_factorial/factorial_fifth|DarkWingMcQuack]]
  also claimed $h(n!)\ll(\log n)^5$ on 27 November.
- Earlier bounds on $h(n!)$ include $h(n!)<n$ (erdosproblems.com remark;
  [ErGr80], pp. 37--38, per Hughes 2026); $h(n!)\ll_\eta n/(\log n)^{1/2-\eta}$
  ([TeYo90], Lemma 4; [Yo95]; both cited from Hughes);
  $h(n!)\le(2\log2+o(1))\,n/\log n$
  ([[../library/divisors/hughes_2026_sums_distinct_divisors_factorials/theorem_1|Hughes, Theorem 1]],
  arXiv:2609.10902v1, 9 September 2026), all superseded as bounds
  by part (b). Lower bound: $h(n!)\gg(\log n)^2$
  ([[../library/divisors/hughes_2026_sums_distinct_divisors_factorials/remark_6|Hughes, Remark 6]]).
- Vose: infinitely many practical $m$ with $h(m)\ll(\log m)^{1/2}$
  (erdosproblems.com statement citing [Vo85]; the van Doorn note cites [Vo84]
  for the construction); per the van Doorn note, [Yo92], Corollary 1, gives
  $h(n)\asymp(\log n)^{1/2}$ on Vose's sequence.
- Unverified finite data from the erdosproblems.com discussion (leads only):
  $h(n!)$ for $n=3,\dots,11$ equals $2,3,4,5,5,6,7,7,7$ (comment of 10 June
  2026, computed by dynamic programming with erdosproblems.com's $1\le k<m$
  range); exact $h(\mathrm{lcm}(1,\dots,x))=4,5,5,6,6,7,7$ at
  $x=5,7,9,11,13,17,19$ and greedy upper bounds $8,9,10,11,11,12$ at
  $x=19,29,37,43,53,61$ (comment of 14 September 2026, which also reduces
  $h(\mathrm{lcm}(1,\dots,x))=O((\log x)^2)$ to a divisor-gap bound it does not
  prove).
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_bases/erdos_1981_problems_results_additive_multiplicative_number_theory/_index|erdos_1981_problems_results_additive_multiplicative_number_theory]]
- [[../library/additive_bases/erdos_1981_problems_results_additive_multiplicative_number_theory/display_1_3|erdos_1981_problems_results_additive_multiplicative_number_theory / display_1_3]]
- [[../library/divisors/darkwingmcquack_2026_short_sums_distinct_divisors_factorial/_index|darkwingmcquack_2026_short_sums_distinct_divisors_factorial]]
- [[../library/divisors/doorn_2026_practical_numbers_egyptian_fractions/_index|doorn_2026_practical_numbers_egyptian_fractions]]
- [[../library/divisors/doorn_2026_practical_numbers_egyptian_fractions/proposition_4_1|doorn_2026_practical_numbers_egyptian_fractions / proposition_4_1]]
- [[../library/divisors/doorn_2026_practical_numbers_egyptian_fractions/theorem_1_1|doorn_2026_practical_numbers_egyptian_fractions / theorem_1_1]]
- [[../library/divisors/doorn_2026_practical_numbers_egyptian_fractions/theorem_1_2|doorn_2026_practical_numbers_egyptian_fractions / theorem_1_2]]
- [[../library/divisors/doorn_2026_practical_numbers_egyptian_fractions/theorem_1_3|doorn_2026_practical_numbers_egyptian_fractions / theorem_1_3]]
- [[../library/divisors/howe_et_al_2026_harmonic_dyadic_shifts_short_sums_factorial_divisors/_index|howe_et_al_2026_harmonic_dyadic_shifts_short_sums_factorial_divisors]]
- [[../library/divisors/howe_et_al_2026_harmonic_dyadic_shifts_short_sums_factorial_divisors/theorem_1|howe_et_al_2026_harmonic_dyadic_shifts_short_sums_factorial_divisors / theorem_1]]
- [[../library/divisors/hughes_2026_sums_distinct_divisors_factorials/_index|hughes_2026_sums_distinct_divisors_factorials]]
- [[../library/divisors/hughes_2026_sums_distinct_divisors_factorials/lemma_4|hughes_2026_sums_distinct_divisors_factorials / lemma_4]]
- [[../library/divisors/hughes_2026_sums_distinct_divisors_factorials/remark_6|hughes_2026_sums_distinct_divisors_factorials / remark_6]]
- [[../library/divisors/hughes_2026_sums_distinct_divisors_factorials/theorem_1|hughes_2026_sums_distinct_divisors_factorials / theorem_1]]
- [[../library/divisors/hughes_2026_sums_distinct_divisors_factorials/theorem_2|hughes_2026_sums_distinct_divisors_factorials / theorem_2]]
- [[../library/divisors/jenw1n_2026_lean_proof_erdos_problem_18b/_index|jenw1n_2026_lean_proof_erdos_problem_18b]]
- [[../library/divisors/jenw1n_2026_lean_proof_erdos_problem_18b/target|jenw1n_2026_lean_proof_erdos_problem_18b / target]]
- [[../library/divisors/price_2026_sparse_divisor_sums/_index|price_2026_sparse_divisor_sums]]
- [[../library/divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/_index|vinnor_2026_elementary_carry_free_proof_erdos_18]]
- [[../library/divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/erdos18_alpha5|vinnor_2026_elementary_carry_free_proof_erdos_18 / erdos18_alpha5]]
- [[../library/divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/theorem_1_1|vinnor_2026_elementary_carry_free_proof_erdos_18 / theorem_1_1]]

<!-- END problem library links -->
