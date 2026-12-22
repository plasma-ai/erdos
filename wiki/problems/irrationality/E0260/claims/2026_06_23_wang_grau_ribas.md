---
name: problems/irrationality/E0260/claims/2026_06_23_wang_grau_ribas
title: Positive dyadic density for rational weighted binary expansions
desc: |
  Han Wang's v3 proof establishes the density bound first stated with
  José María Grau Ribas. It gives irrationality for every strictly
  increasing sequence of positive integers with $a_n/n\to\infty$.
authors:
- Han Wang
- José María Grau Ribas
status: accepted
claim: proved
scope: full
evidence:
- reviewed
published: 2026-06-23
submitted: 2026-07-17
links:
- url: https://arxiv.org/abs/2606.24972v1
  kind: preprint
  date: 2026-06-23
- url: https://arxiv.org/abs/2606.24972v2
  kind: preprint
  date: 2026-07-15
- url: https://arxiv.org/abs/2606.24972v3
  kind: preprint
  date: 2026-07-17
- url: https://arxiv.org/abs/2606.24972v4
  kind: preprint
  date: 2026-08-24
- url: https://github.com/Hanziwww/erdos260/tree/e708b584c9a3b54857f050d6b7efbecb8a5ea27a
  kind: formalization
  date: 2026-08-23
- url: https://github.com/Hanziwww/erdos260/blob/1f2baf4547f2c2805cdd160611b0b983f43941aa/Erdos260/DeepMind.lean#L92-L132
  kind: formalization
  date: 2026-07-16
- url: https://www.erdosproblems.com/forum/thread/260/proof-claims#proof-claim-77
  kind: discussion
  date: 2026-07-17
- url: https://www.erdosproblems.com/forum/thread/260#post-7749
  kind: discussion
  date: 2026-07-16
- url: https://github.com/google-deepmind/formal-conjectures/blob/fdd4ea2ba50f2282c67638611ed68034aa54980c/FormalConjectures/ErdosProblems/260.lean
  kind: record
  date: 2026-09-21
created: 2026-10-07T10:57:48Z
updated: 2026-12-22T05:01:40Z
---

***

**Claim.** Let $S\subseteq\mathbb N$ be infinite and suppose
$\sum_{n\in S}n/2^n$ is rational with denominator $Q$. Then there is a constant
$c_Q>0$, depending only on $Q$, such that every sufficiently large dyadic block
$(X,2X]$ contains at least $c_QX$ elements of $S$. Consequently, for every
increasing sequence $a_1<a_2<\cdots$ of positive integers with $a_n/n\to\infty$
the series $\sum_n a_n/2^{a_n}$ is irrational, since such a sequence has
$o(X)$ terms in every block $(X,2X]$: the question of
[[problems/irrationality/E0260/_index|Problem 260]] has the answer yes.
Here $\mathbb N=\{1,2,\ldots\}$, the fraction $P/Q$ is in lowest
terms with $Q>0$, and $X=2^L$ for positive integers $L$. The constant
is independent of $P$ and $S$. The starting scale may depend on $S$.
The written proof is Han Wang's
[arXiv:2606.24972v3](https://arxiv.org/pdf/2606.24972v3), Theorem 1.1
and Corollary 1.2, pp. 2–3.

**Submission note.** Posted to erdosproblems.com as a proof claim by Han Wang
(account HanWang) on 17 July 2026, giving "using GPT-5.5 for auditing, language
editing, restructuring, and assistance with parts of the Lean development" as
the AI used:

> The paper proves that if the sum of n / 2^n over an infinite set S is
> rational, then S must contain a fixed positive proportion of the integers in
> every large interval from X to 2X. Erdős Problem 260 follows because the
> condition a_n / n -> infinity makes the set {a_n} too sparse for this to
> happen. The proof converts rationality into strong restrictions on the tails
> of the series. If one of these intervals were sparse, many repeated patterns
> would appear among the gaps in S. Those repetitions force the associated tail
> values into a rigid structure, making them too few to account for the amount
> of sparsity assumed. This contradiction gives the result.

Posted to the erdosproblems.com forum by Han Wang on 16 July 2026:

> An update to my earlier comment: the first version of our preprint contained
> errors, which have now been corrected. The revised manuscript has been
> substantially streamlined to 30 pages. The updated version is available on
> arXiv. We have also completed a full, unconditional Lean 4/mathlib
> formalization of the exact Erdős 260 statement. #print axioms reports only
> Lean’s three standard foundational axioms: propext, Classical.choice, and
> Quot.sound. The formalization is available at
> https://github.com/Hanziwww/erdos260

**Dating and authorship.** The date, filename and author list record
the first posting, *Positive dyadic density for rational weighted binary
expansions*, by Han Wang and José María Grau Ribas on 23 June 2026
(v1, Theorem 2.1 and Corollary 2.2). Wang alone is the author of v2
(15 July) and the reviewed v3 (17 July), and submitted the proof
claim. His v4 (24 August), *Sparse Polynomial-Weighted Expansions*,
treats other weights and bases. The
[[../library/irrationality/wang_2026_positive_dyadic_density_rational_weighted_binary/_index|source card]]
distinguishes the held v1 text from the v3 proof.

**Argument.** Rationality forces the scaled tails to be positive
integers. This bounds the gaps near $x$ by $\log_2 x+O_Q(1)$.
If a dyadic block is sparse, the sum of the excess spans of overlapping
gap windows, integrated over a threshold interval, must be large.
Repeated initial patterns put the associated carry states on lines.
Counting the continuations on these lines bounds the same integral
from above and contradicts sparsity.

For $S=\{a_1,a_2,\ldots\}$ put $A_S(x)=\#(S\cap[1,x])$. When
$n=A_S(x)>0$, strict increase gives $n/x\le n/a_n\to0$ as $x\to\infty$.
Thus the count in $(X,2X]$ is at most $A_S(2X)=o(X)$, impossible
under the theorem for any fixed denominator. No individual gap
condition is needed. The author notes in the thread (2026-07-18)
that the density theorem does not decide whether a rational sum can have
$\limsup(a_{n+1}-a_n)=\infty$, the question Erdős and Graham left open, and
that the author's gap bound and a conditional construction of Borwein and Loring
meet at the logarithmic scale.

**Acceptance.** Plasma AI accepted the written proof in v3 on
22 December 2026 UTC. The
[frozen subject](evidence/assets/whole_claim/subject.md) specifies
positive integers and dyadic scales. An independent mathematical
reviewer (GPT-6) found **refutation-failed** for the density theorem
and **refutation-failed** for its application, including the separate
block count, in the
[[problems/irrationality/E0260/claims/evidence/verify/whole_claim/report|review]].
A distinct grader (GPT-6) gave **PASS** for each in the
[[problems/irrationality/E0260/claims/evidence/verify/whole_claim/grade|grade]].
Both worked in separate fresh contexts.

The readers checked the written argument through §8 and the supporting
appendices. In Theorem 7.5 the count keeps the initial prefix as
part of the label even when two prefixes give the same geometric line.
Equation (4), Proposition 7.3 and Appendix C.5 use this convention.
The [reading record](evidence/verify/whole_claim/_index.md) gives the
scope. The verdict covers neither the v1 argument nor v4's generalization.
The Lean development is outside this written check.

**Earlier assessments.** The paper had no journal record on its
arXiv page, accessed 2026-10-07. The erdosproblems.com label was OPEN (page last
edited 2026-02-01), and the three thread comments on the claim discuss the
remaining limsup question rather than the proof. Wang submitted the claim to the
proof-claims thread on 2026-07-17 (the first `discussion` link), crediting
GPT-5.5 for auditing, language editing, restructuring and parts of the Lean
development. The formal-conjectures catalog tagged its statement `erdos_260` as
`research solved` with `answer(True)` on 2026-09-21 (the `record` link, pinned
to that commit), citing the paper and the Lean file below; the
formal-conjectures catalog links a formal proof and does not referee it. The
problem's discussion thread holds an audit of v1 that the user Tomodovodoo
posted on 2026-07-08, made with GPT-5.5 Pro. It found that Lemma B.6 (dyadic
excess-bin domination) supports narrower bin ranges than Theorems 6.1 and 6.4
use, so the route from Lemma B.6 through Definition 4.5 and Theorems 6.1 and 6.4
to Theorem 2.1 is not established. On 2026-07-11 Tomodovodoo reported that a
second attempt, with GPT-5.6 Sol Pro, did not complete the argument. On
2026-07-16 Wang wrote in the thread (the second `discussion` link) that the
first version contained errors, since corrected in the revised version (v2,
2026-07-15), and announced the Lean development described below.
The v3 proof bounds the integrated excess directly in Proposition 8.2
and uses no estimate from v1's Lemma B.6.

**Search scope.** The historical sources checked were the
erdosproblems.com page and remarks (4 September 2026), proof claims
(6 October) and discussion thread, the formal-conjectures file
(5 and 7 October) and the arXiv record (7 October). No wider
literature search was made.

**Formalization.** Wang's repository (the first `formalization` link,
pinned to its last commit of 2026-08-23) states that it is a complete Lean 4
and Mathlib development of the paper's dyadic argument at v2, pinned to Lean
and Mathlib v4.32.0, with all 38 labeled results proved, no `sorry`, `admit`,
mathematical `axiom` or `opaque` stand-in, a blueprint mapping the paper's 39
labels to declarations, and a public endpoint `Erdos260.erdos_260` whose type
is exactly the formal-conjectures statement's right-hand side (integer-valued
strictly increasing sequence, $a_n/n\to\infty$, a supplied `HasSum`, an
`Irrational` conclusion) without depending on the formal-conjectures package; it
credits GPT-5.6 for the formalization and also holds a separate
polynomial-window development following an unpublished generalization
manuscript. The second `formalization` link is the endpoint file at the commit
of 2026-07-16 that the formal-conjectures catalog cites. This corpus has not
built the development, printed its axioms or audited its definitions, so the
formalization is a link, not a warrant.

**Depends on.** Wang's
[[../library/irrationality/wang_2026_positive_dyadic_density_rational_weighted_binary/theorem_1_1|Theorem 1.1]]
gives the block bound used in
[[../library/irrationality/wang_2026_positive_dyadic_density_rational_weighted_binary/corollary_1_2|Corollary 1.2]].
Both are in v3. The earlier criteria cited in the introduction are
background. The proof needs no other literature result or computation.
