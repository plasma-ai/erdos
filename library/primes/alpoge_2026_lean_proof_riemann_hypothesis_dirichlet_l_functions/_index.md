---
name: primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions
title: "Alpöge: Lean proof of the Riemann hypothesis and of GRH for Dirichlet L-functions"
desc: |
  A Lean 4 development released on 20 November 2026 with a short untitled
  announcement and no paper, proving the Riemann hypothesis and the
  generalized Riemann hypothesis for every Dirichlet L-function. Accepted on
  published kernel checks, an independent rebuild and a joint certification,
  without a rebuild here; it covers no other L-functions.
license: unstated
created: 2026-11-25T05:15:46Z
updated: 2026-12-05T03:47:43Z
---

# Alpöge: Lean proof of the Riemann hypothesis and of GRH for Dirichlet L-functions

[[primes/_index|..]]

[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/_index|evidence/]]: The statement-fidelity record of the five Lean theorems, with the
assignment and the frozen extraction the review read; no proof, build or
axiom report is held here.

[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|l_function_eq_zero_re]]: For every modulus N >= 1 and every Dirichlet character chi mod N, primitive
or not, every zero of L(s, chi) with 0 < Re s < 1 has real part 1/2.

[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re_of_is_primitive|l_function_eq_zero_re_of_is_primitive]]: For every modulus N >= 1 and every primitive Dirichlet character chi mod N,
every zero of L(s, chi) with 0 < Re s < 1 has real part 1/2: the primitive
case of LFunction_eq_zero_re.

[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_ne_zero_of_half_lt_re|l_function_ne_zero_of_half_lt_re]]: For every modulus N >= 1, every Dirichlet character chi mod N and every s
with Re s > 1/2, L(s, chi) is nonzero, except for the trivial character at
its pole s = 1; in particular no Dirichlet L-function has a real zero in
(1/2, 1).

[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/linnik|linnik]]: A conditional premise, not accepted for use: an inner declaration of the
development, not one of the five theorems, whose statement was read at the
pinned commit and which no check of its own has accepted, so a result that
uses it holds only on the condition that it does. It states that there are
real C, L > 0 with p(a, q) <= C q^L whenever a, q >= 1 and gcd(a, q) = 1,
where p(a, q) is the least prime p = a mod q; no value of C or L is stated.

[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|riemann_hypothesis]]: Every zero of the Riemann zeta function other than the trivial zeros
-2, -4, -6, ... has real part 1/2: Mathlib's RiemannHypothesis, proved.

[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_zeta_eq_zero_re|riemann_zeta_eq_zero_re]]: Every zero s of the Riemann zeta function with s not equal to -2(n+1) for
any integer n >= 0 and s not equal to 1 has real part 1/2: the Riemann
hypothesis with Mathlib's definition unfolded.

[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/siegel_walfisz|siegel_walfisz]]: A conditional premise, not accepted for use, each of two inner declarations
of the development that are not among the five theorems: its statement was
read at the pinned commit, no check of its own has accepted it, and a result
that uses it holds only on the condition that it does. They state
|psi(x, chi) - delta_chi x| <= C x exp(-c sqrt(log x)) for every Dirichlet
character chi mod q with q <= (log x)^A, and |L(1, chi)| >= c q^(-eps) for
every real nonprincipal chi mod q.

***

Levent Alpöge, a Lean 4 development proving the Riemann hypothesis and the
generalized Riemann hypothesis for Dirichlet $L$-functions, released on 20
November 2026 as a fourteen-part archive,
<https://alpo.ge/lean.tar.gz.part01> to
<https://alpo.ge/lean.tar.gz.part14>, with a four-page announcement,
<https://alpo.ge/remark.pdf>. There is no paper: the announcement says its
author chose to present only the Lean development. No file of this source is
held: no license on record permits its redistribution, and the card cites
the versions it names below.

## Source and versions

**Authorship.** The announcement prints no title and no author line. It is
hosted on the author's domain, alpo.ge, and the joint statement of the Lean
FRO and the Mathlib Initiative cited below says that Levent Alpöge "released
a proof of the Riemann Hypothesis as a Lean library". The announcement's
author writes that he believes he discovered the proof "working with Claude"
and that "Claude and I have also formalized the arguments".

**Name of this card.** The work has no title. This card names it by what it
proves, the Riemann hypothesis and the generalized Riemann hypothesis for
Dirichlet $L$-functions, so that its name claims nothing beyond the five
theorems below.

**The unmodified archive.** Commit
`40e56bab026552e089d7afcfeff08d2defb9c005` of
[leanprover-community/riemann-hypothesis](https://github.com/leanprover-community/riemann-hypothesis),
the head of its branch `original` (20 November 2026), holds the submission's
175,187 Lean modules with their Lake configuration, pinned to Lean
`v4.33.1` and Mathlib `v4.33.1`; the repository's README calls it the
unmodified copy of the submission. Sutherland's verification page gives the
SHA-256 of the joined archive `lean.tar.gz` as
`9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`. The
verification records below examined this content.

**The cleanup.** The same repository's `main` at commit
`fcb6eac7534875d32d68030967e2deae6d686151` (25 November 2026) is a community
cleanup on Lean `v4.37.0-rc1` that merges and renames files. The five
theorems keep their names and types, and the four definitions in
`src/Statements.lean` that state them are unchanged from the archive.
Declaration names and paths cited in this library are read at this commit;
since paths differ between the two commits, every citation names a
declaration.

**Terms.** The announcement prints no license or rights notice
(<https://alpo.ge/remark.pdf>, read on 2026-11-25). The repository's README,
at the cleanup commit, section "License", says that the submission "belongs
to its author and was published without a license" and is mirrored so that
it can be checked, and that the declarations in its `comparator/` folder
copied from formal-conjectures are under the Apache License 2.0; this
library cites none of them. The term recorded is therefore `unstated`.
Result pages quote each theorem's header and the header of the definition its
type names, apart from Mathlib's `RiemannHypothesis`, quoted in full under
Mathlib's Apache License 2.0, and state each definition in mathematical words;
the pages on the development's inner declarations do the same.

## Standing

The five theorems are accepted in this library as the named exception of
`docs/anatomy.md` "Tiers": on the two public verification records below, in
place of a local rebuild and kernel replay, neither of which this repository has
made. The exception covers exactly these five theorems, not the development's
other declarations, and confers no tier. A declaration of the development other
than the five theorems is a conditional premise wherever a page uses it, its
statement read and its proof not, until a check of its own accepts it, under the
rule of `docs/anatomy.md` "Tiers".

- Andrew Sutherland's verification page, <https://math.mit.edu/~drew/grh/>
  (last updated 2026-11-24 05:25 UTC, read on 2026-11-25), reports for the
  archive that every module compiles; that Lean's default and paranoid
  kernels, nanoda, con-leche, con-ron and lean4lean accept it; that the five
  theorems depend only on the axioms `propext`, `Classical.choice` and
  `Quot.sound`; and that a sandboxed independent rebuild reproduced the
  kernel export byte for byte. It also records that the build step of its
  Comparator `v4.33.0` run was satisfied by a stub, and that the end-to-end
  `lake comparator` run had not finished its default-kernel stage. The page
  says its checks were run with Claude Code.
- The Lean FRO and the Mathlib Initiative, in their joint statement
  [Lean verification of the Riemann Hypothesis](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)
  (21 November 2026, read on 2026-11-25), certify "that both the statement
  and the proof of the Riemann Hypothesis are correct". The certification
  rests on four checks: the statement is Mathlib's `RiemannHypothesis`; the
  development compiles, as many have reproduced; Comparator and con-leche
  match the proved theorem to a statement file that imports only Mathlib;
  and several proof checkers, Lean's kernel among them, accept the exported
  proof. It does not discuss the Dirichlet theorems, whose standing here
  rests on the checks of Sutherland's page.

Read status: claims checked. The five theorems and the four definitions in
`src/Statements.lean` were read at both commits and against Mathlib's
definitions of `RiemannHypothesis`, `riemannZeta`,
`DirichletCharacter.LFunction` and `DirichletCharacter.IsPrimitive`; the
plain readings on the result pages are this library's own. No proof was read
and nothing was built here.

A statement-fidelity review of 2026-11-25 by a fresh-context reviewer charged to
refute compared the five theorems at both commits with the readings on the
result pages and with this card's account of what they are and what they
cover. Its verdict is refutation-failed for each, and a distinct fresh-context
grader passed it; reviewer and grader are each a fresh-context instance of
Claude Opus 5.5
([evidence/verify/statement_fidelity/](evidence/verify/statement_fidelity/_index.md)).
It assesses statements only, not any proof, build or axiom report. It found two
wording weaknesses, on the `riemannZeta_eq_zero_re` and
`LFunction_ne_zero_of_half_lt_re` pages, that need no correction, and one
overstated Scope sentence. The last two sentences of the Scope paragraph differ
from the reviewed text: the sentence beginning "For Dedekind zeta functions" is
the grade's replacement, and the sentence after it is a rewording that the grade
does not cover. The Statement sections of the four result pages other than
`riemannHypothesis` also differ from the reviewed text: their quoted Lean is cut
to the theorem's and the definition's headers, and the sentence introducing it
is reworded. The statements in words are unchanged apart from that of
`riemannZeta_eq_zero_re`, whose Statement section and description write "every
integer $n\ge0$" where the reviewed text wrote "every natural number $n$": the
review accepted that wording because the Lean the page quoted showed that $n$
ranges over Lean's natural numbers, which start at 0, and the page does not
quote that line. The grade does not cover the changed sentences. That review
read neither of the two pages on inner declarations, which quote header lines in
the same way. The record's
quotations of the bodies of the four definitions of `src/Statements.lean`, Lean
published without a license, are not reproduced: the record names each
definition with its file and the pinned commit, gives its header line and states
it in ordinary mathematics, and its full text is to be read at the source; the
record's index lists these edits.

## Scope

The theorems concern the Riemann zeta function and the Dirichlet
$L$-functions $L(s,\chi)$ of every modulus and every character, primitive or
not, and nothing else. Through the classical factorization of the Dedekind
zeta function of an abelian number field into Dirichlet $L$-functions, they
also place the zeros of those zeta functions in the critical strip on
$\operatorname{Re}s=1/2$. For Dedekind zeta functions of non-abelian number
fields, Hecke $L$-functions of number fields other than $\mathbb Q$, and
Artin, Hasse--Weil and other automorphic $L$-functions, they place on
$\operatorname{Re}s=1/2$ only the zeros in the critical strip of such a
function's Dirichlet $L$-function factors, and so all its zeros there where
it is a product of Dirichlet $L$-functions. A result whose hypothesis concerns
any other zero of such a function stays conditional.

## The five theorems

All five are declared in `src/Main.lean`, with the propositions they prove
defined in `src/Statements.lean` or, for the first, in Mathlib.

- [[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|riemannHypothesis]]:
  every zero of $\zeta$ other than $-2,-4,-6,\ldots$ has real part $1/2$.
- [[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_zeta_eq_zero_re|riemannZeta_eq_zero_re]]:
  the same statement with Mathlib's definition written out.
- [[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_ne_zero_of_half_lt_re|LFunction_ne_zero_of_half_lt_re]]:
  no Dirichlet $L$-function vanishes in $\operatorname{Re}s>1/2$, apart from
  the pole of the trivial character at $s=1$.
- [[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|LFunction_eq_zero_re]]:
  every zero of a Dirichlet $L$-function with $0<\operatorname{Re}s<1$ has
  real part $1/2$.
- [[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re_of_is_primitive|LFunction_eq_zero_re_of_isPrimitive]]:
  the same for primitive characters.

## Inner statements

Three inner statements of the development, read at the cleanup commit, are
recorded in this library as conditional premises. They are not among the five
theorems, and the exception confers nothing on them:

- [[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/linnik|linnik]]:
  Linnik's theorem on the least prime in a progression.
- [[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/siegel_walfisz|siegelWalfisz and siegelLower]]:
  the Siegel--Walfisz theorem for each Dirichlet character, and Siegel's lower
  bound for $L(1,\chi)$.

## Bears on

Each row says what the theorems or the inner statements change on the
problem's page; each problem's standing rests on its own claim pages.

- [[../wiki/problems/additive_bases/E0010/_index|Problem 10]]: Johnston and
  Trudgian's preprint claims two primes and six powers of $2$ under a
  hypothesis its proof uses only for Dirichlet $L$-functions, and so claims
  them without hypothesis; its proof was not checked here. The problem asks
  for one prime, so nothing is decided.
- [[../wiki/problems/additive_bases/E0030/_index|Problem 30]]: the note
  results/0030 of Manan Gupta's erdos-notes collection states
  $h(N)>\sqrt N-\frac2\pi(N+1)^{1/4}\log(N+1)$ for every $N\ge3$, from Bose's
  construction and Dudek's form of Cramér's bound under the Riemann
  hypothesis, and so states it without hypothesis; its proof was not checked
  here. The route, and the form with $\epsilon$ in place of the logarithm,
  are older, as O'Bryant's survey and his 2022 paper record, and the bound
  settles no instance of the question.
- [[../wiki/problems/primes/E0233/_index|Problem 233]]: Cramér's and
  Selberg's bounds for the squared prime gaps hold unconditionally; neither
  reaches $N(\log N)^2$.
- [[../wiki/problems/arithmetic_functions/E0420/_index|Problem 420]]: the
  note results/0420 of the same collection states, from Cully-Hugill and
  Dudek's form of Selberg's mean-value estimate under the Riemann
  hypothesis, and so without hypothesis, that $F(g(n)(\log n)^2,n)\to\infty$
  outside a set of density zero for every $g\to\infty$; its proof was not
  checked here. It counts the primes in $(n,n+g(n)(\log n)^2]$, as van
  Doorn's remark does under Cramér's conjecture for every $n$, and as
  Erdős, Graham, Ivić and Pomerance's proof of their Theorem 6 does, from
  the same input, for another statement. It is a density-one form of the
  first question, which asks for all $n$.
- [[../wiki/problems/primes/E0428/_index|Problem 428]]: the note
  results/0428 of the same collection states
  $\liminf A(x)/\pi(x)\le1/2$ for every set with the problem's property,
  from Büthe's form of Schoenfeld's bound under the Riemann hypothesis, and
  so states it without hypothesis; its proof was not checked here. The note
  calls the bound a consequence of Sawin's and Fan's forum argument, with
  which Fan reached $17/30$ without hypothesis, and the bound settles no
  instance of the question.
- [[../wiki/problems/primes/E0462/_index|Problem 462]]: Cramér's bound
  $p_{n+1}-p_n\ll\sqrt{p_n}\log p_n$, proved under the Riemann hypothesis,
  holds unconditionally and puts a prime in every window of the
  erdosproblems.com wording for large $x$, a summand equal to one, a pending
  full claim; the composite-only reading stays open.
- [[../wiki/problems/diophantine_problems/E0676/_index|Problem 676]]:
  Zeraoulia's preprint claims that only finitely many integers lack the form,
  under the generalized Riemann hypothesis for Dirichlet $L$-functions, and
  so claims it without hypothesis; its derivation is disputed and was not
  checked here. It is a pending full claim, so the problem's derived standing
  is claimed.
- [[../wiki/problems/factorials_binomials/E0683/_index|Problem 683]]:
  Carneiro, Milinovich and Soundararajan's prime in every interval
  $[x,x+\frac{22}{25}\sqrt x\log x]$ with $x\ge4$, proved under the Riemann
  hypothesis, holds unconditionally. Through it Plasma AI's pending partial
  claim, its native claim L297 at tier 1, proves the inequality for every $c$
  when $1+\frac{22}{25}\sqrt n\log n\le k\le n/2$; the problem stays open.
- [[../wiki/problems/factorials_binomials/E0685/_index|Problem 685]]: Younis's
  preprint claims its Theorem 1.3 under the Riemann hypothesis, and so claims it
  without hypothesis; with it Jake Weatherhead's preprint states the asymptotic
  for $\sqrt n<k<n^{17/30}$, a pending partial claim, beside the account
  shoonya's pending partial claim for $n^{17/30+\delta}\le k\le n^{1-\delta}$
  from Younis's Theorem 1.1, which the preprint claims without any hypothesis.
  None of these arguments was checked here. Schoenfeld's explicit form of von
  Koch's bound, which his Corollary 1 (p. 339) proves under the hypothesis,
  holds unconditionally. Through it, after Tao's and shoonya's reduction, Plasma
  AI's native claim L298, at tier 1, proves the narrower range
  $n^{2/3+\epsilon}\le k\le n^{1-\epsilon}$ from one refereed literature input.
  The deduction under the Riemann hypothesis is Younis's, after Hildebrand's:
  §7.2 of his unrefereed preprint carries out Hildebrand's count under the
  hypothesis, an argument not checked here, and L298's written proof, with
  Schoenfeld's explicit bound and explicit constants, is Plasma AI's. L298
  extends the refereed $k\ge n^{12/17+\delta}$ of Hildebrand's theorem and adds
  no range to the claims above. The problem stays open.
- [[../wiki/problems/arithmetic_functions/E0694/_index|Problem 694]]: the
  axiom `linnik_dvd` that two outside Lean files of the problem declare, in
  the accounts Shashi456 and Jayyhk, follows in one step, at statement
  level, from Linnik's theorem as this development states it, an inner
  statement that is a conditional premise, not accepted for use
  ([[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/linnik|its page]]
  writes out the step). The two have not been joined in one build, and their
  toolchains differ. The problem's standing rests on the accepted note that
  answers it, which uses Linnik's published theorem; it does not change.
- [[../wiki/problems/integer_sequences/E0695/_index|Problem 695]]: Lamzouri,
  Li and Soundararajan's bound $(\varphi(q)\log q)^2$ for the least prime in a
  reduced residue class modulo $q>3$, proved under the generalized Riemann
  hypothesis for Dirichlet $L$-functions and the Riemann hypothesis, holds
  unconditionally. With it, Erdős's and Ford, Konyagin and Luca's deduction
  for the chain of least primes gives $\log p_k=O(2^k)$, in place of the
  exponent from Linnik's theorem; the page records the arithmetic, with no
  native claim, and the bound answers neither question.
- [[../wiki/problems/discrete_geometry/E0769/_index|Problem 769]]: Korsky's
  manuscript claims the polylogarithmic form of its upper bound, a pending
  partial claim, under the generalized Riemann hypothesis for Dirichlet
  $L$-functions, and so claims it without hypothesis; its proof was not
  checked here.
- [[../wiki/problems/integer_sequences/E0770/_index|Problem 770]]: the notes
  of Korsky's proof-claim post state, under the generalized Riemann
  hypothesis for Dirichlet $L$-functions, a bound that answers the third
  question for every fixed $\epsilon>0$, and the note results/0770 of Manan
  Gupta's erdos-notes collection claims it with every constant $A>4$, under
  that hypothesis and the Riemann hypothesis, crediting the deduction to
  Korsky; both hypotheses are theorems, so both are pending partial claims
  without hypothesis, on unrefereed arguments. The argument is credited to
  Korsky for the subgroup and product-counting argument and to Lamzouri, Li
  and Soundararajan's Theorem 1.1 for the analytic input. By the dates, the
  product count with a character-nonresidue bound is Korsky's; the subgroup
  step is in Erdős's 1974 lemma and Zeng's claim of 24 July 2026. Following
  the note's argument, Plasma AI's native claim L293, at tier 1, proves the
  note's bound from that refereed theorem, part (2), with `LFunction_eq_zero_re`
  and `riemannHypothesis`. Plasma AI's text of 12 October 2026
  ([[../wiki/problems/integer_sequences/E0770/claims/2026_10_12_plasma_ai|its claim page]])
  and a Zenodo note of 24 October 2026 under the name Dr Vengy
  ([[../wiki/problems/integer_sequences/E0770/claims/2026_10_24_dr_vengy|its claim page]])
  state the weaker bound $\max\{P(n),\lceil C(\log n)^8\rceil\}$, and so the
  third question, assuming that no Dirichlet $L$-function vanishes in
  $\operatorname{Re}s>7/8$, which `LFunction_ne_zero_of_half_lt_re`
  contains; neither argument was checked here. Dillon MacKenzie's preprint
  of 21 November 2026
  ([[../wiki/problems/integer_sequences/E0770/claims/2026_11_21_mackenzie|its claim page]])
  states the answer yes to the third question by another route, a bound for
  the least prime primitive root under the generalized Riemann hypothesis
  for Dirichlet $L$-functions, which it says Alpöge's proof supplies; its
  proof was not checked here. Steven Enamakel's repository erdos-770
  ([[../wiki/problems/integer_sequences/E0770/claims/2026_11_24_enamakel|its claim page]])
  states $h(n)\le\max\{P(n),\lceil420(\log n)^2\rceil\}$ for every $n\ge2$
  and the third question, with a Lean proof, not built here, that in one
  form applies `LFunction_ne_zero_of_half_lt_re`.
- [[../wiki/problems/integer_sequences/E0820/_index|Problem 820]]: Fan and
  Pollack's golden-ratio bound holds unconditionally, a pending partial claim
  on the lower growth constant.
- [[../wiki/problems/primes/E0852/_index|Problem 852]]: the note results/0852 of
  the same collection states
  $h(x)\le4\sqrt2\,x^{1/4}(\log x)^{3/4}+12\log x+140$ for $x\ge50$, from
  Theorem 1.1 of Dudek, Grenié and Molteni under the Riemann hypothesis, which
  is a theorem, so the bound holds without hypothesis if the note's proof is
  right; the note itself makes no claim about dropping the hypothesis, and its
  proof was not checked here. It credits its template to two posts in the
  problem's thread, the later of which states $h(x)\ll x^{0.2625+o(1)}$ without
  hypothesis, and the bound answers neither particular question.
- [[../wiki/problems/primes/E0855/_index|Problem 855]]: the range that
  Chahal, Elma, Fellini, Vatwani and Vo proved under the Riemann hypothesis
  holds unconditionally. Axler's preprint claims a range under that
  hypothesis, and so claims it without hypothesis; its proof was not checked
  here. Granville's interval constructions assume infinitely many Siegel
  zeros. That hypothesis is false: this Lean proof is accepted in this record
  and gives the generalized Riemann hypothesis for Dirichlet $L$-functions,
  under which no Dirichlet $L$-function has a real zero above $1/2$, so there
  are no Siegel zeros. Granville's results are therefore true and decide
  nothing about [[../wiki/problems/primes/E0855/_index|Problem 855]]. The
  problem stays open.
- [[../wiki/problems/integer_sequences/E0879/_index|Problem 879]]: the note
  results/0879 of the same collection states $G(n)\ge H(n)-6n^{5/4}\log n$
  for all large $n$, by Hall's theorem and Büthe's form of Schoenfeld's
  bound under the Riemann hypothesis, and so states it without hypothesis;
  its proof was not checked here. Its exponent $5/4$ is below the $3/2$ that
  erdosproblems.com reads in Erdős's report, and the bound settles no
  instance of the first question.
- [[../wiki/problems/primes/E0950/_index|Problem 950]]: Schoenfeld's
  explicit form of von Koch's bound, which he proved under the Riemann
  hypothesis as Corollary 1 of his 1976 paper (p. 339), holds
  unconditionally. Through it Plasma AI's native claim L296, at tier 1, gives
  $\liminf f(n)\ge1/2$; it settles no instance of the three questions.
- [[../wiki/problems/diophantine_problems/E0969/_index|Problem 969]]: Liu's
  $E(x)\ll x^{11/35+\varepsilon}$ holds unconditionally, a pending partial
  claim; the order of magnitude stays open.
- [[../wiki/problems/integer_sequences/E0985/_index|Problem 985]]: McGown,
  Treviño and Trudgian's Theorem 1, proved under the generalized Riemann
  hypothesis, holds unconditionally: every prime $p>2791$ has a prime
  primitive root below $\sqrt p-2$. With a direct check of the odd primes
  through $2791$ it answers the modified Statement, a pending full claim.
- [[../wiki/problems/primes/E1184/_index|Problem 1184]]: Younis's preprint
  claims its Theorem 1.3 under the Riemann hypothesis, and so without
  hypothesis; with it the asserted asymptotic would follow for every $\alpha<2$,
  an observation of the problem page for which no claim of priority is made, and
  no outside claim on the problem is known. Schoenfeld's explicit form of von
  Koch's bound, which his Corollary 1 (p. 339) proves under the hypothesis,
  holds unconditionally, and through it Plasma AI's native claim L298, at
  tier 1, proves the asymptotic for every fixed $\alpha$ in $(1,3/2)$. The
  deduction under the Riemann hypothesis is Younis's, after Hildebrand's: §7.2
  of his unrefereed preprint carries out Hildebrand's count under the
  hypothesis, an argument not checked here, and L298's written proof, with
  Schoenfeld's explicit bound and explicit constants, is Plasma AI's. L298
  extends the refereed $17/12$ of Hildebrand's theorem and adds no range to
  Younis's theorems, which would give more. The problem stays open.
- [[../wiki/problems/integer_sequences/E1204/_index|Problem 1204]]: the
  hypothesis of Granville's accepted conditional claim, infinitely many
  Siegel zeros, is false (see the Problem 855 row), so that claim decides
  nothing.

The rows for Problems 683, 685, 770, 950 and 1184 name native claims of this
corpus. For each, a search of 2026-11-25 for earlier statements covered the
corpus's own library and the problem's sources, the cached
erdosproblems.com pages and threads, arXiv, the formal-conjectures files,
the community database and public repositories of AI-assisted work, and for
Problem 770 GitHub's public repositories and code on the problem; it did
not cover MathSciNet, zbMATH, books or the survey literature outside the
library. On Problems 685 and 770 it found the outside claims these rows
name, which came first; on Problem 1184 it found no earlier statement of
the asymptotic, and Younis's theorems and the assertions of two surveys,
which the problem page records, would reach further; on Problem 683 it found
no statement of L297's range, and on Problem 950 no explicit constant below
$\liminf f(n)$. The cards of L293, L296, L297 and L298 record what each
search found. No claim of priority is made for any of the four native claims.
