---
name: problems/additive_bases/E0032/claims/2026_10_09_radomskii
title: "Radomskii: complements of the primes need log N log log N elements"
desc: |
  Radomskii's arXiv preprint claims that every set $A$ for which every large
  integer is $p+a$ has $\lvert A\cap\{1,\ldots,N\}\rvert\gg\log N\log\log N$,
  so the bound $O(\log N)$ cannot be achieved. If it stands, this answers the
  second question no; the preprint is unrefereed, and the claim is pending.
authors:
- Artyom Radomskii
status: claimed
claim: disproved
scope: partial
settles: [log]
published: 2026-10-09
submitted: 2026-12-09
links:
- url: https://arxiv.org/abs/2610.14127v1
  kind: preprint
  date: 2026-10-09
- url: https://arxiv.org/abs/2610.14127v2
  kind: preprint
  date: 2026-10-19
- url: https://arxiv.org/abs/2610.14127v3
  kind: preprint
  date: 2026-11-01
- url: https://github.com/lefttosolve2/open-math-agents/blob/f8bdecfd0389c8c274781f08cbf6b5fc3ba678cf/proofs/Erdos32.erdos_32.variants.log_bound.lean
  kind: formalization
  date: 2026-11-28
- url: https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/8bf800a0b1c037d2f42eb4e520d2fd48e4015666/lean/Conjectures/Cuts/Refuted7a1545e802587f6f53de3e5.lean
  kind: formalization
  date: 2026-12-03
- url: https://github.com/miraleung/formal-conjectures-proofs/tree/bddfca8a6dc44a2b75f85d2d911dd6216cab6ba2/erdos-32-log-bound
  kind: formalization
  date: 2026-12-08
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000062&version=1
  kind: record
  date: 2026-12-09
created: 2026-11-25T07:33:24Z
updated: 2026-12-05T02:20:28Z
---

***

**Claim.** Let $\mathcal B\subseteq\mathbb Z_{\ge0}$ be a set such that every
sufficiently large integer is $p+b$ with $p$ prime and $b\in\mathcal B$, and
write $B(X)=\#(\mathcal B\cap[0,X])$. Then

$$
B(X)\ge c\log X\log\log X\qquad(X\ge X_0(\mathcal B))
$$

with an absolute constant $c>0$. This is Theorem 1.2 of Artyom Radomskii,
*Additive complements to the primes and large gaps between Romanoff numbers*,
arXiv:2610.14127v3 (1 November 2026), and Corollary 1 of its first version, *A
lower bound for additive complements to the primes* (v1, 9 October 2026, the
claim's date). A set $A$ as in
[[problems/additive_bases/E0032/_index|Problem 32]] is such a set, and
$\lvert A\cap\{1,\ldots,N\}\rvert\ge B(N)-1$, so, if the theorem holds,
$\lvert A\cap\{1,\ldots,N\}\rvert/\log N\to\infty$: the bound $O(\log N)$ cannot
be achieved and the second question has the answer no. The paper says so itself,
and adds that its bound does not decide whether $o((\log N)^2)$ is possible.

The theorem follows from Theorem 1.1: there are absolute constants
$c_*,X_*>0$ such that for every $\mathcal B\subseteq\mathbb Z_{\ge0}$ and every
$X\ge X_*$, if $H=\lfloor c_*\log X\log\log X/(B(X)+1)\rfloor\ge1$, then some
$H$ consecutive integers in $[X/2,X]$ are not of the form $p+b$. The proof
(Section 4) takes $x=\frac13\log X$ and $Q=\prod_{p\le x}p$. Averaging over
the residues modulo $Q$ leaves, by Mertens' product formula, at most $\eta x$
of the shifts $j-b$ ($1\le j\le H$, $b\in\mathcal B\cap[0,X]$) with no prime
factor up to $x$. The large-shift lemma (Lemma 3.1) then finds one translate
that gives each remaining shift a prime factor in
$(x^6,\exp(x/(\log x)^5)]$. The block lies in the middle third of a long
subinterval of $[X/2,X]$ that contains no element of $\mathcal B$, so for
every $b\in\mathcal B$ the difference between an integer of the block and $b$
is either negative or larger than the prime that divides it, and so it is not
prime. Version 3 also deduces that for each fixed $a\ge2$ the integers
$p+a^n$ leave gaps $\gg_a\log\log X$ below $X$ (Theorem 1.3).

**Submission note.** Palomar registered Mira Leung's formalization of the
negative answer on 9 December 2026 (23:05 UTC), entry
PALOMAR-2026-12-09-000062, version 1. The submission date is Leung's. The
registry gives her abstract as follows.

> Formal Lean 4 disproof of the O(log N) bound for additive complements to the
> primes (`Erdos32.erdos_32.variants.log_bound` in
> google-deepmind/formal-conjectures). Formalizes Artyom Radomskii's elementary
> sieve and large-shift argument from scratch (Mertens estimates, squarefree
> divisor identities, CRT periodic character moments, Gram estimate,
> uncovered-coordinate sieve bound, and empty-gap pigeonhole), proving that no
> additive complement A to the primes satisfies |A ∩ {1, ..., N}| = O(log N).

**Covers.** The second question, the part `log`, answered no. The bound also
gives $\liminf\lvert A\cap\{1,\ldots,N\}\rvert/\log N=\infty$, a stronger yes
to the third question, the part `liminf`, which
[[problems/additive_bases/E0032/claims/1998_01_01_ruzsa|Ruzsa's accepted claim]]
settles; this page's claim is the negative answer, so it names only `log`.
Not covered: whether some $A$ has
$\lvert A\cap\{1,\ldots,N\}\rvert=o((\log N)^2)$, the part `existence`, which
a lower bound of order $\log N\log\log N$ does not decide. The paper notes
that its argument needs every large integer to be covered and does not reach
sets whose sumset only has density $1$ (Ruzsa's Conjecture 1).

**Depends on.** Version 3 argues its lemmas itself, with
the prime number theorem and Mertens' estimates as its outside inputs.
Versions 1 and 2 take the large-shift lemma from Lemma 3.1 of the author's
preprint *Large gaps between Romanoff numbers*, arXiv:2609.38408
(29 September 2026), which carries its proof. The Lean proofs of the
logarithmic consequence,
[[../library/additive_bases/ovolee37_2026_disproof_log_bound_additive_complements_primes/oma_disproof|ovolee37's OMA.disproof]]
and
[[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_32_log_bound|Leung's log_bound]],
each supply their own translation argument.

**Versions.** Version 1 (9 October 2026) and version 2 (19 October 2026, a
rewording of the same text) state Theorem 1.1 and the corollary and argue the
deduction from that lemma. Version 3, retitled and expanded to 32 pages, adds
a proof of the lemma in Section 3. It adapts the truncated divisor-sum weights
of OpenAI's preprint *Improved Long Gaps Between Primes*, recorded on
[[problems/primes/E0004/claims/2026_10_06_openai|Problem 4's claim page]],
to shifts of large absolute value, after discarding the auxiliary primes that
divide differences of shifts. The bound is the same in all three versions.

**Formalization.** In ovolee37's November file, `OMA.disproof` negates
the existential statement then used by formal-conjectures. On 11 December
its upstream type changed to the negation. The Goldbach Research adaptation
defines the existential statement locally and refutes the conjunction of
all three proposed answers through that conjunct. Leung's theorem explicitly
negates existence. She credits Gemini assistance and describes her review as
a self-assessment. Neither final declaration states the quantitative lower
bound.

**Dating.** The date is the first arXiv submission, 9 October 2026. The
dates of the three Lean postings above are commit dates. They do not
establish when the files became public. Palomar's entry for Leung is dated
9 December 2026.

**Standing.** Claimed. The preprint is unrefereed and prints no statement on
the use of AI. Its statements and the deduction in Sections 4 and 5 were read
here. The proof of the large-shift lemma in Section 3 was not checked.
Neither Lean development was built or replayed here.
