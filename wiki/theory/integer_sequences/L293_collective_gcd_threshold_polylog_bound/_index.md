---
name: theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound
title: A polylogarithmic bound for the collective gcd threshold
desc: |
  For every A > 4 and all large n, the least M with
  gcd(2^n - 1, 3^n - 1, ..., M^n - 1) = 1 is at most
  max{P(n), floor(A (log n)^2)}, where P(n) is the largest prime p with
  p - 1 dividing n; so P(n) > n^eps gives h(n) = P(n) for each fixed eps > 0.
tags: []
sources:
- problems/integer_sequences/E0770
id: L293
statement: |
  For an integer n >= 2 let h(n) be the least integer M >= 2 such that
  gcd(2^n - 1, 3^n - 1, ..., M^n - 1) = 1, the gcd taken over the whole list,
  and let P(n) be the largest prime p such that p - 1 divides n. Then
  P(n) <= h(n) for every n >= 2, and for every real A > 4 there is n_0(A)
  such that h(n) <= max{P(n), floor(A (log n)^2)} for every n >= n_0(A),
  with natural logarithms. Consequently, for every fixed eps > 0 there is
  n_1(eps) such that every n >= n_1(eps) with P(n) > n^eps has h(n) = P(n).
status: proved
tier: 1
depends_on: []
created: 2026-11-25T17:44:55Z
updated: 2026-11-26T22:04:14Z
---

# A polylogarithmic bound for the collective gcd threshold

[[theory/integer_sequences/_index|..]]

[[theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/_proof|_proof]]: A prime q dividing gcd(2^n - 1, ..., M^n - 1) with M = floor(A (log n)^2)
exceeds M and puts 1, ..., M in the subgroup {x : x^n = 1} of F_q^*; were
that subgroup proper, Lamzouri, Li and Soundararajan's Theorem 1.1(2) would
give log q > sqrt(M), and products of distinct primes up to M would give it
more than n elements once A > 4 and n is large.

[[theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/evidence/_index|evidence/]]: The whole-claim review record of L293, with the assignment and the frozen
extraction the review read; the proof involves no computation and has no
executable checker of its own.

***

## Statement

For an integer $n\ge2$ let

$$
h(n)=\min\{M\ge2:\gcd(2^n-1,3^n-1,\ldots,M^n-1)=1\},
\qquad
P(n)=\max\{p\text{ prime}:p-1\mid n\},
$$

the gcd taken over the whole list. Then $P(n)\le h(n)$ for every $n\ge2$,
and for every real $A>4$ there is $n_0(A)$ such that, with natural
logarithms,

$$
h(n)\le\max\{P(n),\lfloor A(\log n)^2\rfloor\}\qquad(n\ge n_0(A)).
$$

Consequently, for every fixed $\epsilon>0$ there is $n_1(\epsilon)$ such
that every $n\ge n_1(\epsilon)$ with $P(n)>n^\epsilon$ has $h(n)=P(n)$. This
is the answer yes to the third question of
[[problems/integer_sequences/E0770/_index|Problem 770]] as its Formulation
states it.

## Significance

The argument for the bound under the generalized Riemann hypothesis is
credited to Samuel Korsky for the subgroup and product-counting argument and
to Lamzouri, Li and Soundararajan's Theorem 1.1 for the analytic input. By
the dates, the product count with a character-nonresidue bound is Korsky's;
the subgroup step is in Erdős's 1974 lemma and Zeng's claim of 24 July 2026,
both listed below. Korsky's proof-claim post on Problem 769 of 5 August
2026, on his unrefereed manuscript, says that its upper bounds combine
character-nonresidue estimates with "a product amplification inside the
subgroup", and its notes state $h(n)\le\max\{P(n),C(\log n)^2\}$ under the
generalized Riemann hypothesis for Dirichlet $L$-functions and
$h(n)\le\max\{P(n),n^{1/(4\sqrt e)+\varepsilon}\}$ without it
([[problems/integer_sequences/E0770/claims/2026_08_05_korsky|a pending partial claim]]).
The note results/0770 of Manan Gupta's
[[../library/number_theory/gupta_2026_erdos_problem_notes/_index|erdos-notes collection]],
first public on 23 November 2026, claims the bound for every $A>4$, without
hypothesis once the Lean theorems are accepted
([[problems/integer_sequences/E0770/claims/2026_11_23_gupta|a pending partial claim]]).
It credits the deduction to Korsky's manuscript, its Proposition 2.3, and
claims as its own the discharge of the hypotheses, the list of the
$L$-functions used, the explicit constant and a self-contained count.

This claim is the corpus's own proof of the note's statement, from a refereed
theorem and two Lean theorems:
[[../library/primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/theorem_1_1|Lamzouri,
Li and Soundararajan's Theorem 1.1, part (2)]], proved under the
generalized Riemann hypothesis, which its proof uses for $\zeta$ and for
primitive Dirichlet $L$-functions, both theorems
([[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]],
[[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|the
Lean proof of the Riemann hypothesis for every Dirichlet $L$-function]]).

The credit search below found the following statements, each given as its
source prints it, with its date and place.

- Erdős's 1974 paper, p. 199, proves the lemma that the gcd up to $n+1$ is
  $1$ ([[../library/number_theory/erdos_1974_remarks_problems_number_theory/lemma_p199|its
  page]]) by placing $1,\ldots,n+1$ among the roots of $x^n\equiv1$ modulo a
  prime $p>n+1$ that divides every $k^n-1$, roots which number at most $n$.
  The lemma is a step in his proof of a bound on decompositions of the cube,
  which he introduces as an improvement "due to BURGESS and myself".
- Lamzouri, Li and Soundararajan's §1.1 records that Ankeny (Ann. of Math.
  55 (1952)) established, under the generalized Riemann hypothesis, that the
  least prime outside a proper subgroup of $(\mathbb Z/q\mathbb Z)^*$ is
  $O((\log q)^2)$, and that Bach (Math. Comp. 55 (1990)) gave explicit
  bounds and the asymptotic bound $(1+o(1))(\log q)^2$ for such a prime not
  dividing $q$. That asymptotic bound, with the count of this proof, already
  gives every $A>4$; part (2) of their Theorem 1.1, which the proof uses, is
  an explicit bound of the same strength, with constant $1$.
- Post 663 of the erdosproblems.com forum thread of Problem 770, by StijnC
  on 21 September 2025, observes that a prime $r>p$ dividing
  $2^n-1,\ldots,p^n-1$ makes $2,\ldots,p$ $k$-th powers modulo $r$, with
  $k=(r-1)/\gcd(r-1,n)$, and says that large $k$ can be excluded by
  counting the $n^\epsilon$-smooth numbers up to $n$.
- [[problems/integer_sequences/E0770/claims/2026_07_24_zeng|Zeng's proof claim]]
  of 24 July 2026 counts, inside the subgroup $\{x:x^n=1\}$ of
  $\mathbf F_q^\times$, the reduced fractions $a/b$ with $a,b\le M$,
  distinct when $q>M^2$, and with two further arguments for $q\le M^2$
  claims $h(n)\le\max\{P(n),\lfloor\sqrt{4n}\rfloor+1\}$.
- A note posted to Zenodo on 24 October 2026 under the name Dr Vengy
  ([[problems/integer_sequences/E0770/claims/2026_10_24_dr_vengy|its claim page]])
  states, assuming the zero-free half-plane $\operatorname{Re}s>7/8$ for
  Dirichlet $L$-functions, $h(n)\le\max\{P(n),\lceil C(\log n)^8\rceil\}$
  for some $C$ and all large $n$, and says that Plasma AI had noted the
  implication before, citing Plasma AI's research notes of October 2026 on
  erdosproblems.ai. Plasma AI's pending partial claim records that bound as
  stated by Plasma AI on 12 October 2026, with the half-plane as a
  hypothesis
  ([[problems/integer_sequences/E0770/claims/2026_10_12_plasma_ai|its claim page]]).
- Dillon MacKenzie's preprint, posted to Zenodo on 21 November 2026
  ([[problems/integer_sequences/E0770/claims/2026_11_21_mackenzie|its claim page]]),
  states the answer yes to the third question for every fixed $\epsilon>0$,
  from McGown, Treviño and Trudgian's bound for the least prime primitive
  root under the generalized Riemann hypothesis for Dirichlet
  $L$-functions, which it says Alpöge's proof supplies, and a count of
  products of small primes; it states no polylogarithmic bound and credits
  Korsky's notes with the implication under that hypothesis.
- The note of 23 November 2026 states the bound with every constant $A>4$,
  with a count of $\lfloor\sqrt M/\log M\rfloor$ distinct primes, credits
  the subgroup observation to Zeng's claim, the heuristic to StijnC's post
  and the classical bound to Ankeny and Bach, and says that the bound
  becomes unconditional if the Lean theorems are accepted.

The proof follows the note's write-up of the argument and cites nothing from
Korsky's manuscript, which was not consulted for it. What the claim adds is a
proof written here from a refereed theorem and the two Lean theorems, which a
review can check against its sources; the constant $A>4$ is first stated in
the note. Without the two Lean theorems the best bounds are pending claims:
Zeng's $\lfloor\sqrt{4n}\rfloor+1$, Korsky's $n^{1/(4\sqrt e)+\varepsilon}$ and
Plasma AI's $\lceil C(\log n)^8\rceil$, which rests on OpenAI's half-plane;
the best with a published proof is $h(n)\le n+1$, from the lemma of
Erdős's 1974 paper. The claim says nothing about the densities $\delta_p$
or about $\liminf h(n)$, the problem's first two questions.

A search of 2026-11-25 for earlier statements covered the corpus's own
library and the problem's sources (Erdős's 1974 paper, which poses the
problem; Zeng's listing; Bugeaud, Corvaja and Zannier; Corvaja and Zannier;
Ailon and Rudnick; Price's manuscript; and the library's sources on least
nonresidues and least primes in progressions, among them Lamzouri, Li and
Soundararajan, Pollack 2017 and the OpenAI half-plane manuscripts), the
cached erdosproblems.com pages, threads and proof claims of Problems 769, 770
and 820, arXiv, the formal-conjectures files, the community database,
public repositories of AI-assisted work, and GitHub's public repositories
and code on the problem with the Zenodo records they cite; it did not cover
MathSciNet, zbMATH, books or the survey literature outside the library. It
found the statements listed above. It found no statement of a
polylogarithmic bound for $h(n)$ before Korsky's post, and none of that
bound with an explicit constant, or with its hypotheses discharged by the
Lean theorems, before the note. This page makes no claim of priority.

## Proof outline

The [proof](_proof.md) by Plasma AI takes a prime $q$ dividing
$\gcd(2^n-1,\ldots,M^n-1)$ with $M=\lfloor A(\log n)^2\rfloor$. Then $q>M$,
and every integer up to $M$ lies in the subgroup $H=\{x:x^n=1\}$ of
$\mathbf F_q^\times$, of order at most $n$. If $H$ were proper, Theorem
1.1(2) of Lamzouri, Li and Soundararajan would give a prime outside $H$
below $(\log q)^2$; it exceeds $M$, so $\log q>\sqrt M$, and then the
products of $\lfloor\sqrt M/\log M\rfloor$ distinct primes up to $M$, which
are below $e^{\sqrt M}<q$, would be more than $n$ distinct elements of $H$
once $A>4$ and $n\ge n_0(A)$. So $H$ is the whole group, $q-1$ divides $n$
and $q\le P(n)$. With $M^*=\max\{P(n),M\}$, no prime divides
$\gcd(2^n-1,\ldots,(M^*)^n-1)$.

## How to verify

Read the [proof](_proof.md): the lower bound (Section 1), the prime divisors
of the gcd and their subgroup (Sections 2 and 3), the input and the
discharge of its hypotheses (Section 4), the count in the subgroup and the
four conditions that define $n_0(A)$ (Section 5), the bound (Section 6) and
the third question (Section 7). No computation is involved, and $n_0(A)$ is
not computed.

## Current standing

Tier 1: a whole-claim review of 2026-11-25 by a fresh-context reviewer charged
to refute it examined the card's statement and Statement section and the
[proof](_proof.md), as they stood at 2026-11-25T19:22:28Z, and reported
**refutation-failed**; a distinct fresh-context grader graded the report PASS
on 2026-11-25 ([grade](evidence/verify/whole_statement/grade.md);
[record](evidence/verify/whole_statement/_index.md)). Reviewer and grader are
each a fresh-context instance of Claude Opus 5.5, and the preparer of the
review's assignment is a third, distinct one. The reviewer disclosed two
exposures: a listing of the review folder that showed the name of the grading
task, which it did not open, and the front matter, opening paragraphs and
headings of `docs/anatomy.md`, seen while locating the two sections of that page
it was allowed to read; the grade rules both immaterial and upholds its
independence. The current statement and proof are the reviewed text. The
Statement section of the premise page of `LFunction_eq_zero_re`, which the
review read, differs from the reviewed text: it quotes only the header lines of
the theorem and of the definition its type names, with the sentence introducing
them reworded; its statement in mathematical words is the reviewed text. The
record's quotations of that definition and of two one-term proofs, Lean
published without a license, are not reproduced: the record gives each header
line, states the definition in ordinary mathematics and says that the full text
is to be read at the source; the record's index
lists these edits, and the grade does not cover the changed sentences. The
review found no defect in the statement or the proof, and four minor findings
that need no correction: the title read as a bound on $h(n)$ alone; the implicit "for
large $n$" in the last clause of the description; conditions (C2) to (C4) of the
proof's Section 5, undefined for $M\le1$, which is harmless; and the source
remarks of the proof's Section 4. The reviewer's sampled computation, for
$n\le20000$, bears on nothing asymptotic. The claim has no Lean proof.

The proof's one literature premise is Lamzouri, Li and Soundararajan's
Theorem 1.1, part (2), a refereed theorem, recorded on its library page as
claims checked; the review read it at arXiv versions 1 and 3, at proof
partially verified: the statement and the convention of §2 clause by clause,
and the deduction of part (2) in §3.2 from Lemmas 2.1 to 2.4 line by line,
with Lemmas 2.1 and 2.4 rederived by the grader and Lemmas 2.2 and 2.3 taken
as stated. The journal version and the corrigendum were not read, since the
publisher's pages refused the grader's requests. The theorem's hypotheses,
the generalized Riemann hypothesis and the Riemann hypothesis, are
discharged by the two Lean theorems linked above, which the library accepts
on public verification records under the named exception of
`docs/anatomy.md` "Tiers", without a rebuild or kernel replay here:
`LFunction_eq_zero_re` rests on the public verification page alone, and
`riemannHypothesis` also on the joint certification of the Lean FRO and the
Mathlib Initiative. The review checked their statements against the Lean
and Mathlib sources and did not read their proofs, so the claim is
unconditional exactly as far as the library's acceptance of those theorems.
The grade does not cover the proofs of the Lean theorems, of the Riemann
hypothesis or of the generalized Riemann hypothesis, the proofs of Lemmas
2.2 and 2.3 beyond their structure, any value of $n_0(A)$ or
$n_1(\epsilon)$, any sharpness of $A>4$, or this card's Significance, Proof
outline, How to verify and Current standing. The proof also uses classical
facts: Fermat's little theorem, the cyclicity of $\mathbf F_q^\times$,
unique factorization, the bound $\binom Nr\ge(N/r)^r$, the prime number
theorem, and the location of the nontrivial zeros of a primitive Dirichlet
$L$-function in $0<\operatorname{Re}s<1$. Nothing remains open inside the
statement; Problem 770 stays open.

Plasma AI's claim of the weaker bound
$\max\{P(n),\lceil C(\log n)^8\rceil\}$
([[problems/integer_sequences/E0770/claims/2026_10_12_plasma_ai|its claim page]]),
stated on 12 October 2026 with OpenAI's half-plane
$\operatorname{Re}s>7/8$ as a hypothesis, states the last sentence of the
statement, the third question, by another route. The text of 12 October is
no part of this claim's warrant.

**Dependency roles.** None: the claim declares no dependency, and its proof
cites no other native claim.
