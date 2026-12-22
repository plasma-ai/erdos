---
name: problems/arithmetic_functions/E0456/claims/2026_05_04_turturean
title: Turturean's positive-density equality set
desc: |
  With the reviewed correction to (5.37), Turturean's theorem gives
  positive lower density for equality of the two minima. This answers
  the first two questions no.
authors:
- David Turturean
status: accepted
claim: disproved
scope: partial
settles: [strict_inequality, ratio]
evidence:
- reviewed
published: 2026-05-04
submitted: null
links:
- url: https://www.overleaf.com/read/hqwctkrwwkgx
  kind: preprint
  date: 2026-05-04
- url: https://www.erdosproblems.com/forum/thread/456
  kind: discussion
  date: 2026-05-04
- url: https://github.com/davidturturean/erdos-456/tree/f819787ad14f199902aeef8d9c425d53cc9af32c
  kind: formalization
created: 2026-10-07T20:53:19Z
updated: 2026-12-22T07:29:40Z
---

***

**Claim.** With $p_n$ the least prime $\equiv1\pmod n$ and $m_n$ the least
integer with $n\mid\varphi(m_n)$ (so $m_n\le p_n$ always), David Turturean,
*A positive-density equality set in Erdős Problem 456, and a
Dickson-conditional family of uniqueness primes*, a 71-page manuscript posted
to the problem's thread on 4 May 2026 and digested on
[[../library/arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/_index|its card]],
proves in its Theorem 1.1 that $\#\{n\le x:m_n=p_n\}\ge cx$ for some $c>0$
and all large $x$. Its Corollary 1.2 deduces that the first two questions of
[[problems/arithmetic_functions/E0456/_index|Problem 456]] have the answer
no: $m_n<p_n$ fails on a positive proportion of $n$, and $p_n/m_n$, equal
to $1$ there, does not tend to infinity for almost all $n$.

**Covers.** The two negative answers settle the strict inequality
and ratio questions. Theorem 1.4 gives a uniqueness prime $8\ell+1$
whenever $\ell,2\ell+1,8\ell+1$ are all prime. Infinitude assumes
Dickson's conjecture for this triple. The separate
[[problems/arithmetic_functions/E0456/claims/2026_09_23_turturean|September submission]]
gives an unconditional third answer. The proof accepted for that
answer is Plasma AI's reconstruction from Turturean's public outline.

**Depends on.** Turturean's
[[../library/arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/theorem_1_1|Theorem 1.1]]
with the correction below, and its
[[../library/arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/corollary_1_2|Corollary 1.2]].
The proof uses the density theorem of Fan and Pomerance and the
maximal Bombieri–Vinogradov estimate in Vaughan at statement depth.
The review derives the uniform sieve bounds and weighted transfers.
It uses no prime-tuple conjecture for either answer.

**Acceptance.** On 22 December 2026 UTC an independent GPT-6 reviewer
returned **refutation-failed** for Theorem 1.1 and Corollary 1.2 with
an explicit correction in the
[[problems/arithmetic_functions/E0456/claims/evidence/verify/whole_claim/report|written review]].
A distinct GPT-6 grader in a separate fresh context independently
checked the replacement and gave the
[[problems/arithmetic_functions/E0456/claims/evidence/verify/whole_claim/grade|review a grade of PASS]].
The reviewed conclusions are those of the 71-page May manuscript.
The [[problems/arithmetic_functions/E0456/claims/evidence/verify/whole_claim/_index|reading record]]
also covers the per-triple assertion and conditional implication of
Theorem 1.4. It gives no unconditional third answer.

**Correction.** The printed (5.37) on p. 31 is **refuted-as-stated**.
For $X<e\le2X$, (5.31) counts $K<k\le(\log e)^\delta$ with $ke+1$
prime. Stopping the majorant at $(\log X)^\delta$ can make it empty.
Take $X=256$, $K=3$, $\delta=4/5$, $\alpha=9/10$, $A_1=6/5$ and
$s=e=S=307$. The primes $307$ and $4\cdot307+1=1229$ give a positive
term at $k=4$ since $\log256<4\sqrt2<\log307$. The review also shows
failure for arbitrarily large $X$.

The reviewer replaced the upper limit in the majorant by
$U_X=(\log(2X))^\delta$. Lemma 5.11 applies for large $X$ with any
fixed $\delta<\delta'<1$, since $U_X\le(\log X)^{\delta'}$.
The sum itself stops at $U_X$, preserving the exponent
$\delta(1-\alpha)$ in (5.38). The resulting estimate (5.40) is
summable over dyadic intervals uniformly in $S$. The correction
changes no conclusion. The review did not assess a revised manuscript.

**Argument.** Turturean counts triples $(b,s,P)$ with $P$ and
$p=bsP+1$ prime and $P^2>p$. For $n=sP$, the strict inequality
$m_n<p_n$ would force a competitor containing a prime $aP+1$.
The proof bounds the loss from such competitors, then uses a second
moment to count distinct integers. The author reports using an
automated audit-and-revise process with GPT-5.5-Pro and independently
checking the final proof.

**Formalization.** The repository linked above, at its head commit of
2 September 2026, formalizes this manuscript. By its README, the first two
answers (`erdos_456_questions_one_two`) rest on ten cited literature results
stated as axioms, and the third question is proved only under the
Dickson-triple hypothesis (`erdos_456_question_three_of_dickson`). No build,
axiom audit or statement audit of the repository was made in this corpus.
