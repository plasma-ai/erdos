---
name: problems/integer_sequences/E0770
title: Problem 770
desc: |
  Asks about the densities and growth of $h(n)$, the least $h$ with
  $\gcd(2^n-1,3^n-1,\ldots,h^n-1)=1$.
tags:
- Number theory
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-12-04T01:53:06Z
---

# Problem 770

[[problems/integer_sequences/_index|..]]

[[problems/integer_sequences/E0770/claims/_index|claims/]]: The 7 claim pages of Problem 770, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $h(n)$ be minimal such that $2^n-1,3^n-1,\ldots,h(n)^n-1$
are mutually coprime.

Does, for every prime $p$, the density $\delta_p$ of integers with $h(n)=p$
exist? Does $\liminf h(n)=\infty$? Is it true that if $p$ is the greatest
prime such that $p-1\mid n$ and $p>n^\epsilon$ then $h(n)=p$?

**Statement (modified).** Let $h(n)$ be minimal such that
$2^n-1,3^n-1,\ldots,h(n)^n-1$ are relatively prime, that is,
$\gcd(2^n-1,3^n-1,\ldots,h(n)^n-1)=1$.

Does, for every prime $p$, the density $\delta_p$ of integers with $h(n)=p$
exist? Does $\liminf h(n)=\infty$? Is it true, for every $\epsilon>0$ and all
sufficiently large $n$, that if $p$ is the greatest prime such that
$p-1\mid n$ and $p>n^\epsilon$ then $h(n)=p$?

**Notes.** The erdosproblems.com wording admits two degenerate readings. First,
"mutually coprime" in its usual sense, every pair coprime, is met vacuously by
the one-term list $2^n-1$, so $h(n)=2$ for every $n$: the smallest instance is
$n=2$, where the collective gcd gives $h(2)=3$ and the pairwise reading gives
$h(2)=2$. On that reading the three questions are trivial, and
erdosproblems.com's own remark that $h(n)=n+1$ if and only if $n+1$ is prime
fails at every $n\ge2$ with $n+1$ prime. Second, the third question carries no
quantifiers; read for one fixed $\epsilon$ and every $n$, it fails at $n=3$ for
every $\epsilon<\log2/\log3$ ($P(3)=2$, $h(3)=3$) and at $n=86$ for every
$\epsilon<\log3/\log86$ ($P(86)=3$, $h(86)=5$, the example Zeng's listing
gives), where $P(n)$ is the greatest prime $p$ with $p-1\mid n$. Both values of
$h$ were checked by direct computation of the gcds. The change replaces
"mutually coprime" by "relatively prime, that is,
$\gcd(2^n-1,3^n-1,\ldots,h(n)^n-1)=1$" and inserts "for every $\epsilon>0$ and
all sufficiently large $n$" in the third question; nothing else changes. The
evidence is the poser's own text,
[[../library/number_theory/erdos_1974_remarks_problems_number_theory/_index|Erdős (1974)]],
Part II. On printed p. 199 Erdős defines $h(n)$ as "the smallest integer for
which the numbers $\{2^n-1,3^n-1,\ldots,h(n)^n-1\}$ are relatively prime" and
says at once that $h(n)=n+1$ when $n+1$ is prime and conversely, which holds
only for the collective gcd; the unnumbered lemma on the same page, "The set of
integers $k^n-1$, $2\le k\le n+1$ is relatively prime", uses the phrase for the
collective gcd, since for $n\ge3$ the list contains $2^n-1$ and $4^n-1$, and the
first divides the second. The erdosproblems.com commentary states the same
equivalence. On printed p. 200 the third question reads "It is possible that if
$A(n)$ is large (say $>n^\varepsilon$) then $A(n)=h(n)$": the hypothesis is that
$A(n)=P(n)$ be large, with $n^\epsilon$ for a fixed $\epsilon>0$ as the example
of largeness, so the statement concerns large $n$. The first defect is
erdosproblems.com's ("mutually coprime" for Erdős's "relatively prime"); the
missing quantifiers are already in Erdős's text. The formal-conjectures
statement file, which counts with erdosproblems.com, reads the problem the same
way. No result about either degenerate reading is recorded.

**Formulation.** With the collective gcd, only at $n=1$ does it matter
whether a one-term list counts: $h(1)=2$ if it does, and $3$ under the
formal-conjectures convention $M>2$. The page takes $n\ge2$. For an integer
$n\ge2$,

$$
h(n)=\min\{M\ge2:\gcd(2^n-1,3^n-1,\ldots,M^n-1)=1\},
\qquad
P(n)=\max\{p:p\text{ prime},\ p-1\mid n\}.
$$

The gcd is taken over the entire list. This does not require every pair
in the list to be coprime. For $n\ge2$ the term $2^n-1>1$ forces
$h(n)\ge3$. The three questions are:

1. For each prime $p$, does the natural density
   $\delta_p=\lim_{x\to\infty}x^{-1}\#\{2\le n\le x:h(n)=p\}$ exist?
2. Is $\liminf_{n\to\infty}h(n)=\infty$?
3. For every fixed $\epsilon>0$, is it true for all sufficiently large $n$
   that $P(n)>n^\epsilon$ implies $h(n)=P(n)$?

Two readings are not adopted. Read pairwise, $h(n)=2$ for every $n$, so
$\delta_2=1$ and $\delta_p=0$ for $p>2$, $\liminf h(n)=2$, and the third
implication fails at every $n=q-1$ with $q$ prime and $q>2$. Read with "for
some $\epsilon>0$" in place of "for every $\epsilon>0$", the third question
would be answered yes by Zeng's claimed bound below, taking any
$\epsilon>1/2$; the first two questions are open under either reading, so
the standing does not depend on the choice.

**Status.** The erdosproblems.com label was OPEN (page last edited 24 September
2025). The standing derives from the claim pages. The seven claim pages are
partial, so the problem's standing is open, with no pending full claim; all
are pending and concern the third question. In the order of their dates: the
partial claim
[[problems/integer_sequences/E0770/claims/2026_07_24_zeng|Zeng 2026]] claims
the third implication for every fixed $\epsilon>1/2$, but not for every
positive $\epsilon$. The notes of Samuel Korsky's 5 August 2026 proof-claim
post on Problem 769, recorded under Current assessment, claim to extend that
implication to every fixed $\epsilon>1/(4\sqrt e)$ unconditionally. Their
polylogarithmic bound is claimed under the generalized Riemann hypothesis for
Dirichlet $L$-functions, which is a theorem
([[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|the
Lean proof of the Riemann hypothesis for every Dirichlet $L$-function]]), so,
on the unrefereed argument of Korsky's manuscript as applied in the notes,
their bound would answer the third question for every fixed $\epsilon>0$, as
recorded, unreviewed, on
[[problems/integer_sequences/E0770/claims/2026_08_05_korsky|a partial claim page]].
Plasma AI's text of 12 October 2026 states the weaker bound
$\max\{P(n),\lceil C(\log n)^8\rceil\}$ and the third question for every
fixed $\epsilon>0$ assuming OpenAI's zero-free half-plane
$\operatorname{Re}s>7/8$, with a sketched argument that was not reviewed here
([[problems/integer_sequences/E0770/claims/2026_10_12_plasma_ai|a partial claim page]]).
A note posted to Zenodo on 24 October 2026 under the name Dr Vengy states
the same bound under that half-plane and credits the implication to Plasma
AI
([[problems/integer_sequences/E0770/claims/2026_10_24_dr_vengy|a partial claim page]]).
Dillon MacKenzie's preprint of 21 November 2026 claims the third question
for every fixed $\epsilon>0$ through a bound for the least prime primitive
root under the generalized Riemann hypothesis
([[problems/integer_sequences/E0770/claims/2026_11_21_mackenzie|a partial claim page]]).
The note results/0770 of Manan Gupta's erdos-notes collection, first public
on 23 November 2026, claims Korsky's bound with every constant $A>4$ in
place of $C$, crediting the deduction to Korsky
([[problems/integer_sequences/E0770/claims/2026_11_23_gupta|a partial claim page]]),
and Plasma AI's native claim L293, at tier 1, proves that bound from
Lamzouri, Li and Soundararajan's refereed Theorem 1.1, part (2), following
the note's argument; it has no claim page of its own. Steven Enamakel's
repository erdos-770, public on GitHub from 24 November 2026, states in Lean
the bound with the constant $420$ for every $n\ge2$ and the third question,
under hypotheses that the generalized Riemann hypothesis gives and with the
riemann-hypothesis repository's proof imported
([[problems/integer_sequences/E0770/claims/2026_11_24_enamakel|a partial claim page]]).
These address only the third question; the first two stay open. The
historical bounds and unboundedness below do not answer the three questions.
Erdős expected infinitely many $h(n)=3$, which would give a negative answer to
the second question. That infinitude is itself unresolved in the sources this
page cites.

**Source.** [T. F. Bloom, Erdős Problem #770](https://www.erdosproblems.com/770),
accessed 5 September 2026, and
[[../library/number_theory/erdos_1974_remarks_problems_number_theory/_index|Erdős's original 1974 discussion]],
printed pp. 199–200.

**Formalization.** See “Formalization” below for the formal-conjectures
statement file and its `sorry` placeholders; no local Lean build is
claimed.

## Current assessment

Seven recorded partial claims, all pending, address the third question. The
claim page
[[problems/integer_sequences/E0770/claims/2026_07_24_zeng|Zeng 2026]]
addresses only the range $\epsilon>1/2$. The other six, below in the order
of their dates, cover every fixed $\epsilon>0$: Korsky's notes, MacKenzie's
preprint, the note results/0770 and Enamakel's repository through the
generalized Riemann hypothesis for Dirichlet $L$-functions, and Plasma AI's
claim and Dr Vengy's note through OpenAI's half-plane
$\operatorname{Re}s>7/8$, which that hypothesis contains; the library
accepts
[[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|the
Lean proof of the Riemann hypothesis for every Dirichlet $L$-function]]. By
their dates, among the claims recorded here, Korsky's notes are the first on
the route through the generalized Riemann hypothesis and the first to state
the range $\epsilon>1/(4\sqrt e)$ without hypothesis, and Plasma AI's text is
the first on the route through the half-plane $\operatorname{Re}s>7/8$.

For Zeng's claim, the result page
[[../library/integer_sequences/zeng_2026_collective_coprimality_threshold/partial_threshold_theorem|ordinary
proof]] reconstructs the complete proof and its five elementary lemmas from the
Notes of Zeng's public listing (author-recorded).

Zeng's claim does not settle the endpoint $\epsilon=1/2$, the smaller positive
exponents, the density limits for $h$, or its limit inferior. Zeng's public
listing itself calls the result partial and leaves novelty and priority
undetermined. The listing's appearance on erdosproblems.com does not imply an
erdosproblems.com correctness review.

Search scope: the original Erdős source, the
[[../library/integer_sequences/bugeaud_corvaja_zannier_2003_gcd_upper_bound/_index|BCZ fixed-base gcd theorem]],
the
[[../library/integer_sequences/ailon_2004_torsion_points_curves_common_divisors/_index|Ailon–Rudnick polynomial and matrix analogues]],
the argument of Zeng's public claim, and, beyond erdosproblems.com, arXiv,
bibliographic indexes, author and formula searches, and public GitHub code and
issue records. The search found no separate claim manuscript, formal
certificate, publication, named community acceptance, or public Lean source or
reproduced verification for Zeng's formalization assertion; access limits and
search absence do not establish nonexistence. Neither the subexponential
fixed-base gcd bound nor the polynomial analog proves integer coprimality
infinitely often.

An earlier [19 September 2025 discussion
comment](https://www.erdosproblems.com/forum/thread/770#post-609) connects #770
to #820 and suggests the final implication for $\epsilon>1/3$. It gives no proof
and predates the July 2026 submission, so that stronger range is not asserted
here.

The OpenAI mathematics release of September and October 2026 names no Erdős
problem in connection with this one. Three of its manuscripts, each held in
this library, touch the third question only as inputs; the first is the
input of Plasma AI's claim, below. *The Quasi-Riemann Hypothesis:
A Zero-Free Half-Plane Re(s)>7/8* (30 September 2026; its
[[../library/primes/openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/_index|card]])
states that no Dirichlet $L$-function, and no finite-order Hecke
$L$-function over $\mathbb Q(\sqrt{-3})$, has a zero in
$\operatorname{Re}s>7/8$, and deduces in its Corollary 1.2 a bound
$(\log p)^{A}$ for the least quadratic nonresidue modulo an odd prime $p$.
*The Quasi-Riemann Hypothesis* (5 October 2026; its
[[../library/primes/openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_11_12/_index|card]])
gives a different proof of the weaker half-plane $\operatorname{Re}s>11/12$
and states the same nonresidue consequence with a citation and no proof.
*Uniform exclusion of Landau-Siegel zeros* (1 October 2026; its
[[../library/primes/openai_2026_uniform_exclusion_landau_siegel_zeros/_index|card]])
states a gap $1-\beta\ge c/\log q$ for every real zero $\beta$ of every
primitive nonprincipal real Dirichlet $L$-function of conductor $q\ge3$. The
release's Lean catalog lists comparator statements for the $7/8$ half-plane
(for $\zeta$, for Dirichlet $L$-functions and for the Hecke family) and for
the Siegel-zero gap, none of the applications among them; the 5 October
manuscript has no Lean entry; nothing of the family was built or audited in
this repository, and the cards record the claims as the release states them.
The release's results do not by themselves sharpen Zeng's partial claim. In
Zeng's argument the least-nonresidue lemma $n(q)<\sqrt q+1$ enters only
the branch with $n$ odd, where $P(n)=2$ and the third question is vacuous;
the barrier at $\epsilon=1/2$ comes from the case of a prime divisor
$q>M^2$ of the collective gcd, excluded by the count $C(M)>n$ of reduced
fractions, which needs $M>\sqrt n$. The release makes no argument for those
large prime divisors and asserts no result about this problem; by the dates,
the product count with a character-nonresidue bound below, which addresses
them, is Korsky's.

Samuel Korsky's manuscript of 5 August 2026 is filed as a partial claim on
[[problems/discrete_geometry/E0769/_index|Problem 769]]
([[problems/discrete_geometry/E0769/claims/2026_08_05_korsky|its claim page]]).
The notes of his erdosproblems.com proof-claim post there apply the
manuscript's argument to this problem: for every $\varepsilon>0$ and all
sufficiently large $n$,

$$
P(n)\le h(n)\le\max\{P(n),n^{1/(4\sqrt e)+\varepsilon}\},
$$

and under the generalized Riemann hypothesis for Dirichlet $L$-functions, a
theorem
([[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|the
Lean proof of the Riemann hypothesis for every Dirichlet $L$-function]]),
$h(n)\le\max\{P(n),C(\log n)^2\}$. So the notes claim, on the unrefereed
argument of the manuscript as they apply it, that $P(n)>n^\epsilon$ implies
$h(n)=P(n)$ for all sufficiently large $n$, for every fixed
$\epsilon>1/(4\sqrt e)=0.1516\ldots$ by the first bound and for every fixed
$\epsilon>0$ by the second, a wider range than the $\epsilon>1/2$ of Zeng's
claim. The manuscript's theorems bound $c(n)$, not $h(n)$; the application is
stated only in the post's notes,
[[problems/integer_sequences/E0770/claims/2026_08_05_korsky|a partial claim page]]
records it, and its proof has not been reviewed here. It leaves the density
question and the question on $\liminf h(n)$ open.

Plasma AI's text of 12 October 2026, written for this page, pushed that day
to the corpus's repository, plasma-ai/erdos, and merged into its default
branch on 13 October
([[problems/integer_sequences/E0770/claims/2026_10_12_plasma_ai|its claim page]]),
states, assuming the zero-free half-plane $\operatorname{Re}s>7/8$ for
Dirichlet $L$-functions of
[[../library/primes/openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/theorem_1_1|Theorem
1.1 of OpenAI's manuscript of 30 September 2026]], that for some absolute
constant $C$ and all sufficiently large $n$

$$
P(n)\le h(n)\le\max\{P(n),\lceil C(\log n)^8\rceil\},
$$

and so the third question for every fixed $\epsilon>0$. Without that
assumption it states the third question for every fixed
$\epsilon>1/(4\sqrt e)$, through Pollack's bound for prime character
nonresidues, a range that the notes of Korsky's post state before it. Its
argument places the integers up to the right-hand side in the subgroup
$\{x:x^n=1\}$ of $\mathbf F_r^\times$ for a prime $r$ dividing the gcd up to
it, bounds $r$ by $n^2$ with products of distinct small primes whose count
it asserts, and takes a prime outside the subgroup below a constant times
$(\log r)^8$ from the half-plane by what it calls the standard
least-nonresidue argument, without writing that step out: an observation
with a sketch, not a written proof. The bound is weaker in form than
Korsky's and the note's: the exponent of $\log n$ is $8$, not $2$, and the
constant is some $C$, not every $A>4$. By the dates, the product count with
a character-nonresidue bound is Korsky's; the subgroup step is in Erdős's
1974 lemma and Zeng's claim of 24 July 2026. The zero-free theorem is
OpenAI's, and the use of the half-plane for this problem and the text are
Plasma AI's.

A note posted to Zenodo on 24 October 2026 under the name Dr Vengy
([[problems/integer_sequences/E0770/claims/2026_10_24_dr_vengy|its claim page]])
claims the same bound, with an absolute constant, assuming that neither
$\zeta$, apart from its pole, nor any nonprincipal Dirichlet $L$-function
vanishes in $\operatorname{Re}s>7/8$, and so the third question for every
fixed $\epsilon>0$. It writes out the escape of a prime below a constant
times $(\log r)^8$ from a proper subgroup by a smoothed explicit formula and
the count of products of distinct primes. It says that Plasma AI had noted
the implication before, citing Plasma AI's research notes of October 2026 on
erdosproblems.ai, and that it is an exposition rather than a claim of
novelty. Its proof was not checked here.

Dillon MacKenzie's preprint, posted to Zenodo on 21 November 2026
([[problems/integer_sequences/E0770/claims/2026_11_21_mackenzie|its claim page]]),
states the answer yes to the third question for every fixed $\epsilon>0$ by
another route. In its argument McGown, Treviño and Trudgian's bound for the
least prime primitive root under the generalized Riemann hypothesis for
Dirichlet $L$-functions, which it says Alpöge's proof supplies, excludes the
prime divisors $r\le n^2$ of the gcd up to $P(n)$, and a count of products
of small primes excludes the larger ones. It states no polylogarithmic bound
and credits Korsky's notes with the implication under that hypothesis. A
Lean file published with it on the same day states the arithmetic
reduction, with the primitive roots, the count of products, Fermat's
congruence and the bound on roots modulo a prime as hypotheses; it was not
built here, and the preprint's proof was not checked here.

The note results/0770 of Manan Gupta's
[[../library/number_theory/gupta_2026_erdos_problem_notes/_index|erdos-notes collection]],
first public on 23 November 2026
([[problems/integer_sequences/E0770/claims/2026_11_23_gupta|its claim page]]),
claims $P(n)\le h(n)\le\max\{P(n),\lfloor A(\log n)^2\rfloor\}$ for every
$A>4$ and all large $n$, under the Riemann hypothesis and the generalized
Riemann hypothesis for Dirichlet $L$-functions, which it uses only for
nonprincipal characters modulo primes $q\ge3000$; both are theorems, so it
claims the bound without hypothesis. It credits the deduction to Korsky
("The mathematical deduction here is his") and claims as its own the
discharge of the hypotheses, the explicit constant and a self-contained
count. The collection is AI-assisted and unrefereed, and the note's proof
was not checked here.

Steven Enamakel's repository erdos-770, public on GitHub from 24 November
2026
([[problems/integer_sequences/E0770/claims/2026_11_24_enamakel|its claim page]]),
states in Lean, with the formal-conjectures definition of $h$ and its body
of the third question, that $h(n)\le\max\{P(n),\lceil420(\log n)^2\rceil\}$
for every $n\ge2$, and the third question for every fixed $\epsilon>0$. It
states each with a Lean proof, not built here, in three forms: from a form
of Bach's subgroup bound that another of the author's repositories states,
with a Lean proof, under the generalized Riemann hypothesis; from the
nonvanishing of Dirichlet $L$-functions in $\operatorname{Re}s>1/2$ as a
hypothesis; and, in a file outside its default build, from the
riemann-hypothesis repository's Lean theorem, with eight `native_decide`
axioms from the author's other repository by its own report. From 25
November it adds the constant $200$. Its README says that the implication is
not its own, citing Korsky's notes and Dr Vengy's note, and claims as its own
the Lean proof and the explicit constant for every $n\ge2$. Nothing of it
was built here.

The native claim
[[theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/_index|L293]],
at tier 1, proves the note's statement, and so the answer yes to the third
question for every fixed $\epsilon>0$. Its proof takes a prime outside the
subgroup $\{x:x^n=1\}$ of $\mathbf F_q^\times$ from
[[../library/primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/theorem_1_1|Theorem
1.1 of Lamzouri, Li and Soundararajan]] (Math. Comp. 2015), proved under the
generalized Riemann hypothesis, a theorem
([[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|the
Lean proof of the Riemann hypothesis for every Dirichlet $L$-function]]),
and counts products of distinct small primes inside the subgroup as the note
does. It cites nothing from Korsky's manuscript, which was not consulted for
it, and has no claim page of its own, since the claims above came first. It
leaves the first two questions open.

The argument for the bound under the generalized Riemann hypothesis is
credited to Samuel Korsky for the subgroup and product-counting argument and
to Lamzouri, Li and Soundararajan's Theorem 1.1 for the analytic input. The
credit search recorded on the card of L293 found these statements, each as
its source prints it: the lemma on p. 199 of Erdős's 1974 paper, proved by
placing $1,\ldots,n+1$ among the roots of $x^n\equiv1$ modulo a prime that
divides the gcd up to $n+1$, a step of a bound on decompositions of the cube
that Erdős introduces as an improvement "due to BURGESS and myself";
Ankeny's bound $O((\log q)^2)$ of 1952 and Bach's $(1+o(1))(\log q)^2$ of
1990 for the least prime outside a proper subgroup of
$(\mathbb Z/q\mathbb Z)^*$ under the generalized Riemann hypothesis, as
Lamzouri, Li and Soundararajan's §1.1 records them; post 663 of the
erdosproblems.com forum thread, by StijnC on 21 September 2025, which
proposes excluding large $k$ by counting $n^\epsilon$-smooth numbers when
$2,\ldots,p$ are $k$-th powers modulo a prime dividing the gcd up to $p$;
Zeng's claim of 24 July 2026, which counts reduced fractions inside the
subgroup; and the note of 23 November 2026, with its constant $A>4$ and its
statement that the Lean theorems make the bound unconditional.

## Known results

The
[[../library/number_theory/erdos_1974_remarks_problems_number_theory/lemma_p199|collective-gcd lemma]]
proves finiteness. The complete
[[../library/number_theory/erdos_1974_remarks_problems_number_theory/remark_p199|prime-endpoint argument]]
then gives, for every $n\ge2$,

$$
h(n)\text{ is prime},\qquad P(n)\le h(n)\le n+1,
\qquad h(n)=n+1\Longleftrightarrow n+1\text{ is prime}.
$$

The source's printed lower bound by the prime *after* $P(n)$ is false
already at $n=2$; the linked proof gives the correct bound above.

The values of $h(n)$ on odd exponents are
[[../library/number_theory/erdos_1974_remarks_problems_number_theory/remark_p200|unbounded]].
More precisely, for each fixed $M$, infinitely many odd $n$ satisfy
$h(n)>M$. The proof uses primes in a fixed arithmetic progression and
quadratic reciprocity. This is an infinitely-often statement, not a
proof that $h(n)$ tends to infinity. The same page corrects the printed
example $h(15)=5$ to $h(15)=3$ by an exact integer identity.

The
[[../library/number_theory/erdos_1974_remarks_problems_number_theory/threshold_comparison|threshold comparison]]
with [[problems/integer_sequences/E0820/_index|Problem 820]] gives

$$
3\le h(n)\le H(n)\le H_1(n)\le2^n-1,
$$

and $h(n)=3$, $H(n)=3$, and $H_1(n)=3$ are all equivalent to
$\gcd(2^n-1,3^n-1)=1$. Thus the proposed infinitely-often value three
is exactly the first subquestion of #820.

Erdős also reports an unpublished proof of the existence of densities
for the values of $P(n)$, with total mass one. That reported result
concerns $P$, not $h$; the corpus has no copy of its proof.

The claims on the third question, each recorded on its claim page and none
accepted, in the order of their dates:

- 24 July 2026,
  [[problems/integer_sequences/E0770/claims/2026_07_24_zeng|Zeng's claim]]:
  $h(n)\le\max\{P(n),\lfloor\sqrt{4n}\rfloor+1\}$, so every fixed
  $\epsilon>1/2$ (Recent partial result, below).
- 5 August 2026,
  [[problems/integer_sequences/E0770/claims/2026_08_05_korsky|the notes of Korsky's proof-claim post]]:
  $h(n)\le\max\{P(n),n^{1/(4\sqrt e)+\varepsilon}\}$, so every fixed
  $\epsilon>1/(4\sqrt e)$, and, under the generalized Riemann hypothesis
  for Dirichlet $L$-functions, $h(n)\le\max\{P(n),C(\log n)^2\}$, so every
  fixed $\epsilon>0$.
- 12 October 2026,
  [[problems/integer_sequences/E0770/claims/2026_10_12_plasma_ai|Plasma AI's text]]:
  $h(n)\le\max\{P(n),\lceil C(\log n)^8\rceil\}$ assuming OpenAI's
  half-plane $\operatorname{Re}s>7/8$, so every fixed $\epsilon>0$, and
  every fixed $\epsilon>1/(4\sqrt e)$ without it, both sketched.
- 24 October 2026,
  [[problems/integer_sequences/E0770/claims/2026_10_24_dr_vengy|Dr Vengy's note]]:
  the same bound under the same half-plane, credited to Plasma AI.
- 21 November 2026,
  [[problems/integer_sequences/E0770/claims/2026_11_21_mackenzie|MacKenzie's preprint]]:
  every fixed $\epsilon>0$, through the least prime primitive root under
  the generalized Riemann hypothesis, with a Lean file of the arithmetic
  reduction.
- 23 November 2026,
  [[problems/integer_sequences/E0770/claims/2026_11_23_gupta|the note results/0770]]:
  $h(n)\le\max\{P(n),\lfloor A(\log n)^2\rfloor\}$ for every $A>4$ and all
  large $n$.
- 24 November 2026,
  [[problems/integer_sequences/E0770/claims/2026_11_24_enamakel|Enamakel's repository]]:
  in Lean, $h(n)\le\max\{P(n),\lceil420(\log n)^2\rceil\}$ for every
  $n\ge2$ and the third question, with the constant $200$ from 25 November.

The native claim
[[theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/_index|L293]],
at tier 1, proves the bound of the note results/0770.

## Recent partial result

Jeffrey Zeng's
[[../library/integer_sequences/zeng_2026_collective_coprimality_threshold/_index|24 July 2026 public submission]],
made, the listing says, using an OpenAI internal model, and recorded on the
claim page
[[problems/integer_sequences/E0770/claims/2026_07_24_zeng|Zeng 2026]], gives

$$
P(n)\le h(n)\le
\max\!\left(P(n),\left\lfloor\sqrt{4n}\right\rfloor+1\right).
$$

The proof places small integers in a finite field subgroup: reduced fractions
exclude large prime divisors of the collective gcd, while a signed pigeonhole
argument or a least-nonresidue bound excludes small ones. The source's compressed
counting and least-nonresidue estimates are proved explicitly in the linked
pages.

In particular, $P(n)>2\sqrt n$ implies $h(n)=P(n)$, and odd $n$ satisfy
$h(n)\le\lfloor\sqrt{4n}\rfloor+1$. The sharper criterion is

$$
p=P(n)>2,\qquad
C(p)=\#\{(a,b):1\le a,b\le p,\ \gcd(a,b)=1\}>n
\quad\Longrightarrow\quad h(n)=p.
$$

For every fixed $\epsilon>1/2$, we have $n^\epsilon>2\sqrt n$ eventually,
so this proves the third implication in that range.

## Formalization

The
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/c252a41054125b5fd9c8356e2137cd9b55337657/FormalConjectures/ErdosProblems/770.lean)
is linked at its revision of 16 July 2026. Its definition uses a collective
finite-set gcd and a minimum over $M>2$; this agrees with the convention
above for $n\ge2$, but gives a different value at $n=1$. The three
research questions, the infinitely-often value-three variant, and the
two textbook lemmas all retain `sorry` placeholders. This is a
formalized statement file, not a completed formal solution. Its
strong-law-of-large-numbers bibliography is unrelated to this problem;
the original 1974 source above supplies the mathematical reference.
No local Lean build is claimed.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/integer_sequences/ailon_2004_torsion_points_curves_common_divisors/_index|ailon_2004_torsion_points_curves_common_divisors]]
- [[../library/integer_sequences/ailon_2004_torsion_points_curves_common_divisors/conjecture_a|ailon_2004_torsion_points_curves_common_divisors / conjecture_a]]
- [[../library/integer_sequences/ailon_2004_torsion_points_curves_common_divisors/conjecture_b|ailon_2004_torsion_points_curves_common_divisors / conjecture_b]]
- [[../library/integer_sequences/ailon_2004_torsion_points_curves_common_divisors/cyclotomic_units|ailon_2004_torsion_points_curves_common_divisors / cyclotomic_units]]
- [[../library/integer_sequences/ailon_2004_torsion_points_curves_common_divisors/lang_torsion_theorem|ailon_2004_torsion_points_curves_common_divisors / lang_torsion_theorem]]
- [[../library/integer_sequences/ailon_2004_torsion_points_curves_common_divisors/local_matrix_bounds|ailon_2004_torsion_points_curves_common_divisors / local_matrix_bounds]]
- [[../library/integer_sequences/ailon_2004_torsion_points_curves_common_divisors/matrix_content|ailon_2004_torsion_points_curves_common_divisors / matrix_content]]
- [[../library/integer_sequences/ailon_2004_torsion_points_curves_common_divisors/proposition_4|ailon_2004_torsion_points_curves_common_divisors / proposition_4]]
- [[../library/integer_sequences/ailon_2004_torsion_points_curves_common_divisors/theorem_1|ailon_2004_torsion_points_curves_common_divisors / theorem_1]]
- [[../library/integer_sequences/ailon_2004_torsion_points_curves_common_divisors/theorem_2|ailon_2004_torsion_points_curves_common_divisors / theorem_2]]
- [[../library/integer_sequences/ailon_2004_torsion_points_curves_common_divisors/theorem_3|ailon_2004_torsion_points_curves_common_divisors / theorem_3]]
- [[../library/integer_sequences/bugeaud_corvaja_zannier_2003_gcd_upper_bound/_index|bugeaud_corvaja_zannier_2003_gcd_upper_bound]]
- [[../library/integer_sequences/bugeaud_corvaja_zannier_2003_gcd_upper_bound/lemma|bugeaud_corvaja_zannier_2003_gcd_upper_bound / lemma]]
- [[../library/integer_sequences/bugeaud_corvaja_zannier_2003_gcd_upper_bound/remark_1|bugeaud_corvaja_zannier_2003_gcd_upper_bound / remark_1]]
- [[../library/integer_sequences/bugeaud_corvaja_zannier_2003_gcd_upper_bound/remark_2|bugeaud_corvaja_zannier_2003_gcd_upper_bound / remark_2]]
- [[../library/integer_sequences/bugeaud_corvaja_zannier_2003_gcd_upper_bound/remark_p4|bugeaud_corvaja_zannier_2003_gcd_upper_bound / remark_p4]]
- [[../library/integer_sequences/bugeaud_corvaja_zannier_2003_gcd_upper_bound/theorem|bugeaud_corvaja_zannier_2003_gcd_upper_bound / theorem]]
- [[../library/integer_sequences/corvaja_zannier_2005_height_sunit_points/_index|corvaja_zannier_2005_height_sunit_points]]
- [[../library/integer_sequences/corvaja_zannier_2005_height_sunit_points/corollary_1|corvaja_zannier_2005_height_sunit_points / corollary_1]]
- [[../library/integer_sequences/corvaja_zannier_2005_height_sunit_points/main_theorem|corvaja_zannier_2005_height_sunit_points / main_theorem]]
- [[../library/integer_sequences/corvaja_zannier_2005_height_sunit_points/theorem_1|corvaja_zannier_2005_height_sunit_points / theorem_1]]
- [[../library/integer_sequences/price_2026_coprime_power_differences/_index|price_2026_coprime_power_differences]]
- [[../library/integer_sequences/zeng_2026_collective_coprimality_threshold/_index|zeng_2026_collective_coprimality_threshold]]
- [[../library/integer_sequences/zeng_2026_collective_coprimality_threshold/partial_threshold_theorem|zeng_2026_collective_coprimality_threshold / partial_threshold_theorem]]
- [[../library/integer_sequences/zeng_2026_collective_coprimality_threshold/prime_divisor_subgroup|zeng_2026_collective_coprimality_threshold / prime_divisor_subgroup]]
- [[../library/integer_sequences/zeng_2026_collective_coprimality_threshold/zeng_2026_collective_coprimality_threshold|zeng_2026_collective_coprimality_threshold / zeng_2026_collective_coprimality_threshold]]
- [[../library/number_theory/erdos_1974_remarks_problems_number_theory/_index|erdos_1974_remarks_problems_number_theory]]
- [[../library/number_theory/erdos_1974_remarks_problems_number_theory/lemma_p199|erdos_1974_remarks_problems_number_theory / lemma_p199]]
- [[../library/number_theory/erdos_1974_remarks_problems_number_theory/remark_p199|erdos_1974_remarks_problems_number_theory / remark_p199]]
- [[../library/number_theory/erdos_1974_remarks_problems_number_theory/remark_p200|erdos_1974_remarks_problems_number_theory / remark_p200]]
- [[../library/number_theory/erdos_1974_remarks_problems_number_theory/threshold_comparison|erdos_1974_remarks_problems_number_theory / threshold_comparison]]
- [[../library/number_theory/gupta_2026_erdos_problem_notes/_index|gupta_2026_erdos_problem_notes]]
- [[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions]]
- [[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions / l_function_eq_zero_re]]
- [[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_ne_zero_of_half_lt_re|alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions / l_function_ne_zero_of_half_lt_re]]
- [[../library/primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/_index|lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue]]
- [[../library/primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/theorem_1_1|lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue / theorem_1_1]]
- [[../library/primes/openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_11_12/_index|openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_11_12]]
- [[../library/primes/openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_11_12/theorem_1_1|openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_11_12 / theorem_1_1]]
- [[../library/primes/openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/_index|openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8]]
- [[../library/primes/openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/corollary_1_2|openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8 / corollary_1_2]]
- [[../library/primes/openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/theorem_1_1|openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8 / theorem_1_1]]
- [[../library/primes/openai_2026_uniform_exclusion_landau_siegel_zeros/_index|openai_2026_uniform_exclusion_landau_siegel_zeros]]

<!-- END problem library links -->
