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
submitted: null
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

**Depends on.** Nothing in this wiki. Version 3 argues its lemmas itself, with
the prime number theorem and Mertens' estimates as its outside inputs.
Versions 1 and 2 take the large-shift lemma from Lemma 3.1 of the author's
preprint *Large gaps between Romanoff numbers*, arXiv:2609.38408
(29 September 2026), which carries its proof.

**Versions.** Version 1 (9 October 2026) and version 2 (19 October 2026, a
rewording of the same text) state Theorem 1.1 and the corollary and argue the
deduction from that lemma. Version 3, retitled and expanded to 32 pages, adds
a proof of the lemma in Section 3. It adapts the truncated divisor-sum weights
of OpenAI's preprint *Improved Long Gaps Between Primes*, recorded on
[[problems/primes/E0004/claims/2026_10_06_openai|Problem 4's claim page]],
to shifts of large absolute value, after discarding the auxiliary primes that
divide differences of shifts. The bound is the same in all three versions.

**Standing.** Claimed. The preprint is on arXiv (versions of 9 October,
19 October and 1 November 2026), is not refereed and has no Lean
formalization, and no outside review is known. Bloom's catalog labeled the
problem OPEN (page last edited 23 January 2026); the erdosproblems.com proof
claims closed on 6 October 2026, before version 1, and no erdosproblems.com
post about the preprint was found. The paper prints no statement on the use
of AI. Here the statements and the deduction of Sections 4 and 5 were read;
the proof of the large-shift lemma in Section 3 was not checked. That reading
is not a review and supplies no evidence.
