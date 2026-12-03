---
name: problems/integer_sequences/E0635/claims/2026_08_17_zheng_zhang_avigad_tetali_welleck
title: An explicit-rate proof of the half-density bound
desc: |
  Theorem C.4.1 of Zheng, Zhang, Avigad, Tetali and Welleck's arXiv preprint of
  17 August 2026, a result of their AI pipeline that they reviewed, states the
  bound $N/2+3N/\sqrt{\log\log N}$ for such sets, which would answer the second
  question yes. The paper calls the result already known; it is unrefereed and
  pending.
authors:
- Zeyu Zheng
- Shengtong Zhang
- Jeremy Avigad
- Prasad Tetali
- Sean Welleck
status: claimed
claim: proved
scope: partial
settles:
- half_bound
published: 2026-08-17
submitted: null
links:
- url: https://arxiv.org/abs/2608.16977v1
  kind: preprint
  date: 2026-08-17
- url: https://github.com/Drag0ndddd1118/jsp-000516-formalization/tree/e38824378ba261fd718d2544fd1b24f1c7664047
  kind: formalization
  date: 2026-11-23
- url: https://github.com/TheJustinSunPrize/awards/pull/5634
  kind: discussion
  date: 2026-11-23
created: 2026-11-25T07:44:42Z
updated: 2026-11-25T09:29:52Z
---

***

**Claim.** For $t\ge1$ call $A\subseteq\{1,\ldots,n\}$ $t$-admissible when no
$a<b$ in $A$ has $b-a\ge t$ and $b-a\mid b$, and let $F(n;t)$ be the largest
size of such a set, the quantity of
[[problems/integer_sequences/E0635/_index|Problem 635]] with $N$ written $n$.
Theorem C.4.1 of Zeyu Zheng, Shengtong Zhang, Jeremy Avigad, Prasad Tetali and
Sean Welleck, *The Problem Is the Problem: Towards Scalable Mathematical
Discovery*, arXiv:2608.16977 (v1, 17 August 2026), Appendix C.4: for every
integer $t\ge1$ there is $n_0(t)$ such that

$$
\Bigl\lceil\frac n2\Bigr\rceil\le F(n;t)\le\frac n2+\frac{3n}{\sqrt{\log\log n}}
\qquad(n\ge n_0(t)),
$$

so, if the theorem holds, $F(n;t)=(1/2+o_t(1))n$ and the second question has the
answer yes. The odd numbers give the lower bound. For the upper bound let $P$ be
the odd primes in $(t,n^{1/3}]$ and $\kappa=\sum_{p\in P}1/p$. For $p\in P$ the
map $a\mapsto a-p$ sends the even multiples of $p$ in $A$ injectively to odd
multiples of $p$ outside $A$. Summing over $P$, then applying Cauchy–Schwarz
with a second-moment bound for the number of prime factors from $P$ on each
parity class (Lemma C.4.4), gives at most $n\sqrt{3/\kappa}$ more even elements
of $A$ than odd integers missing from it, and Mertens's theorem gives
$\kappa=\log\log n+O_t(1)$.

The theorem is an artifact of the paper's Find, Attempt, and Recommend
pipeline, whose attempt stage ran gpt-5.5, written up in Appendix C after the
authors' review. Section 5.1, "A Known Result Graded as New", says that the
authors found the mathematics correct but the result already known from Liam
Price's proof with ChatGPT-5.2 recorded on erdosproblems.com. Remark C.4.2 says
the proof was found independently of, and later than, that answer, which has
priority, and Remark C.4.3 cites Tao's remark that Elliott-type arguments give
the smaller error $O_t(n/\log\log n)$.

**Covers.** The second question, $\lvert A\rvert\le(1/2+o_t(1))N$, for every
$t\ge1$, with the explicit error $3N/\sqrt{\log\log N}$. The first question, the
maximum itself, is not settled: the bounds leave open the range between Erdős's
$N/2+c\log N$ for $t\ge2$ and $N/2+3N/\sqrt{\log\log N}$.

**Formalization.** Qin Zhao (account Drag0ndddd1118) states the theorem in Lean
and claims a proof in the repository jsp-000516-formalization, linked above at
its single commit of 23 November 2026, so the development is a link on this page
rather than a claim of its own. Its README credits the first answer to Liam
Price, claims no solver credit, and says the formalization was written with AI
assistance. With `maxAdmissibleCard N t` the largest size of a $t$-admissible
subset of $\{1,\ldots,N\}$, the theorem `JSP516.erdos_635_quantitative` states
Theorem C.4.1, and `JSP516.erdos_635_asymptotic` states that for every $t\ge1$
and $\varepsilon>0$ every $t$-admissible $A\subseteq\{1,\ldots,N\}$ has
$\lvert A\rvert\le(1/2+\varepsilon)N$ once $N$ is large. The file also states
the limit $F(N;t)/N\to1/2$, the value $\lceil N/2\rceil$ at $t=1$ and Erdős's
lower bound for $t\ge2$. The project is pinned to `leanprover/lean4:v4.34.0` and
Mathlib at the revision its `lake-manifest.json` pins. A search of its two Lean
files finds no `sorry`, `axiom` declaration or `native_decide`; the README
reports that the theorems depend only on `propext`, `Classical.choice` and
`Quot.sound`. The account submitted the formalization to the Justin Sun Prize in
pull request 5634 of TheJustinSunPrize/awards on 23 November 2026; on 25
November 2026 the pull request was open with no review.

**Depends on.** Nothing in this wiki. The proof uses Mertens's theorem; the
Lean development carries its own proof of the lower bound for
$\sum_{p\le z}1/p$ it needs rather than importing one.

**Standing.** Claimed. The paper is an unrefereed arXiv preprint, the review it
reports is its own authors', and no submission to erdosproblems.com or the
Palomar registry is known. A review or award by the prize would be the prize's
fact, not acceptance evidence. This corpus has not rebuilt or replayed the Lean
development or reviewed the argument. With
[[problems/integer_sequences/E0635/claims/2026_01_30_leeham|Leeham's claim]] it
is a second pending proof of the second question; no claim settles the first
question, so the problem stays open.
